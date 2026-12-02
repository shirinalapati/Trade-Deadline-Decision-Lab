"""Reproduce every table and figure in results/.

Usage (from the repository root):
    .venv/bin/python src/run_pipeline.py            # full run (uses cached downloads)
    .venv/bin/python src/run_pipeline.py --fast     # skip the sensitivity re-runs
    .venv/bin/python src/run_pipeline.py --refresh  # re-download WAR files

Stages
  1. verify   - every traded player is matched to MLB's official transaction record
  2. ex ante  - value assets and score every trade side (26 trades from 2026 + 25 historical)
  3. ex post  - realized value of historical trades (and a separate 2026 retrospective)
  4. backtest - rank/sign agreement, bias checks, prospect-tier calibration (LOO)
  5. analogs  - nearest historical deadline trades for each 2026 trade (+ stability)
  6. sensitivity - which assumptions could reverse the 2026 verdicts
  7. figures
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tdl import analogs as AN  # noqa: E402
from tdl import backtest as BT  # noqa: E402
from tdl import config as C  # noqa: E402
from tdl import expost as XP  # noqa: E402
from tdl import fetch  # noqa: E402
from tdl import figures as FG  # noqa: E402
from tdl import sensitivity as SN  # noqa: E402
from tdl.evaluate import TEAM_IDS, evaluate_trades, value_assets  # noqa: E402

T = C.TABLES


def log(msg: str):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def _norm(s: str) -> str:
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()


# --------------------------------------------------------------------------------------
def load():
    tr26 = pd.read_csv(C.MANUAL / "trades_2026.csv").set_index("trade_id")
    as26 = pd.read_csv(C.MANUAL / "assets_2026.csv")
    trh = pd.read_csv(C.MANUAL / "trades_hist.csv").set_index("trade_id")
    ash = pd.read_csv(C.MANUAL / "assets_hist.csv")
    return tr26, as26, trh, ash


def verify(trades: pd.DataFrame, assets: pd.DataFrame, label: str) -> pd.DataFrame:
    """Match each asset with an MLBAM id to a 'TR' transaction within +/-4 days (or a
    later PTBNL completion within 45 days) moving the player between the listed clubs."""
    rows = []
    for tid, t in trades.iterrows():
        d0 = pd.Timestamp(str(t["date_official"]))
        tx = fetch.transactions((d0 - pd.Timedelta(days=4)).strftime("%Y-%m-%d"),
                                (d0 + pd.Timedelta(days=45)).strftime("%Y-%m-%d"))
        trs = [x for x in tx if x.get("typeCode") == "TR" and "person" in x]
        for _, a in assets[assets.trade_id == tid].iterrows():
            if pd.isna(a.get("mlbam_id")):
                rows.append({"set": label, "trade_id": tid, "player": a.player,
                             "status": "not applicable (cash/PTBNL)", "txn_date": "",
                             "description": ""})
                continue
            pid = int(a.mlbam_id)
            hit = [x for x in trs if x["person"]["id"] == pid
                   and TEAM_IDS.get(a.to_team) == (x.get("toTeam") or {}).get("id")]
            if hit:
                h = sorted(hit, key=lambda x: x["date"])[0]
                rows.append({"set": label, "trade_id": tid, "player": a.player,
                             "status": "verified", "txn_date": h["date"],
                             "description": h.get("description", "")[:240]})
            else:
                rows.append({"set": label, "trade_id": tid, "player": a.player,
                             "status": "NOT FOUND", "txn_date": "", "description": ""})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------------------
def headline_tables(ev: pd.DataFrame, valued: pd.DataFrame, trades: pd.DataFrame) -> pd.DataFrame:
    """Compact trade-side table for the report."""
    keep = ["trade_id", "team", "role", "headline", "W", "L", "p_playoffs", "p_division",
            "dP_per_win", "ros_war_in", "ros_war_out", "dP_playoffs", "surplus_in",
            "surplus_out", "qo_forgone", "market_net", "market_fav", "market_unfav",
            "context_net", "context_fav", "context_unfav", "breakeven_berth_value",
            "assets_in", "assets_out"]
    out = ev[keep].copy()
    num = out.select_dtypes("number").columns
    out[num] = out[num].round(6)          # keep leverage precise (web parity depends on it)
    return out


def verdict(row) -> str:
    """Robust = the sign survives both the favourable and unfavourable case AND the central
    effect is material (more than $5M); small effects are 'roughly neutral' either way."""
    if row.context_unfav > 0 and row.context_net > 5:
        return "robustly favorable"
    if row.context_fav < 0 and row.context_net < -5:
        return "robustly unfavorable"
    if row.context_net > 5:
        return "favorable (assumption-sensitive)"
    if row.context_net < -5:
        return "unfavorable (assumption-sensitive)"
    return "roughly neutral"


def main(fast: bool = False, refresh: bool = False):
    t0 = time.time()
    if refresh:
        fetch.bref_war_files(force=True)
    tr26, as26, trh, ash = load()

    log("1/7 verifying assets against MLB transaction records")
    ver = pd.concat([verify(tr26, as26, "2026"), verify(trh, ash, "historical")])
    ver.to_csv(T / "verification.csv", index=False)
    n_bad = int((ver.status == "NOT FOUND").sum())
    log(f"    verified {int((ver.status == 'verified').sum())} assets; not found: {n_bad}")

    log("2/7 ex ante valuation (2026 trades)")
    v26 = value_assets(as26, tr26)
    e26 = evaluate_trades(as26, tr26, v26, n_sim=C.SIM_N)
    e26["verdict"] = e26.apply(verdict, axis=1)
    v26.to_csv(T / "assets_valued_2026.csv", index=False)
    headline_tables(e26, v26, tr26).assign(verdict=e26.verdict).to_csv(
        T / "trade_sides_2026.csv", index=False)

    log("   ex ante valuation (historical sample)")
    vh = value_assets(ash, trh)
    eh = evaluate_trades(ash, trh, vh, n_sim=C.SIM_N)
    eh["verdict"] = eh.apply(verdict, axis=1)
    vh.to_csv(T / "assets_valued_hist.csv", index=False)
    headline_tables(eh, vh, trh).assign(verdict=eh.verdict).to_csv(
        T / "trade_sides_hist_exante.csv", index=False)

    log("3/7 ex post (realized) values")
    rah, sh = XP.realized_trades(ash, trh)
    ra26, s26 = XP.realized_trades(as26, tr26)
    rah.drop(columns=["by_season"], errors="ignore").to_csv(T / "assets_realized_hist.csv",
                                                             index=False)
    ra26.drop(columns=["by_season"], errors="ignore").to_csv(
        T / "assets_realized_2026_retrospective.csv", index=False)
    outcomes = []
    for tid, t in trh.iterrows():
        season = int(str(t.date_announced)[:4])
        for team in (t.acquirer, t.provider):
            m = XP.playoff_margin(season, team)
            outcomes.append({"trade_id": tid, "team": team, **m})
    for tid, t in tr26.iterrows():
        for team in (t.acquirer, t.provider):
            m = XP.playoff_margin(2026, team)
            outcomes.append({"trade_id": tid, "team": team, **m})
    outcomes = pd.DataFrame(outcomes).drop_duplicates(["trade_id", "team"])
    hist = eh.merge(sh, on=["trade_id", "team", "role"], how="left").merge(
        outcomes, on=["trade_id", "team"], how="left")
    hist.to_csv(T / "trade_sides_hist_exante_vs_expost.csv", index=False)
    retro = e26.merge(s26, on=["trade_id", "team", "role"], how="left").merge(
        outcomes, on=["trade_id", "team"], how="left")
    retro.to_csv(T / "trade_sides_2026_retrospective.csv", index=False)

    log("4/7 backtest")
    buyers = hist[hist.role == "buyer"].set_index("trade_id")
    sellers = hist[hist.role == "seller"].set_index("trade_id")
    bt = {
        "buyers_market": BT.rank_agreement(buyers.market_net, buyers.real_net),
        "buyers_context": BT.rank_agreement(buyers.context_net, buyers.real_net),
        "sellers_market": BT.rank_agreement(sellers.market_net, sellers.real_net),
        "naive_sign_agreement_buyers_always_lose": float((buyers.real_net < 0).mean()),
        "mean_exante_buyers": float(buyers.market_net.mean()),
        "mean_expost_buyers": float(buyers.real_net.mean()),
        "mean_exante_sellers": float(sellers.market_net.mean()),
        "mean_expost_sellers": float(sellers.real_net.mean()),
    }
    loo = BT.loo_rank_agreement(buyers.market_net, buyers.real_net)
    loo.to_csv(T / "backtest_loo_spearman.csv", index=False)
    bt["loo_spearman_min"] = float(loo.spearman.min())
    bt["loo_spearman_max"] = float(loo.spearman.max())
    # prospect tier calibration
    pr = vh[vh.kind == "prospect"][["trade_id", "player", "tier", "central", "to_team"]].merge(
        rah[["trade_id", "player", "real_surplus", "real_war", "talent_war"]],
        on=["trade_id", "player"], how="left")
    pr["horizon_years"] = pr.trade_id.map(lambda x: 2026 - int(str(trh.loc[x, "date_announced"])[:4]))
    pr = pr.rename(columns={"central": "assumed_central"})
    pr.to_csv(T / "prospects_hist_assumed_vs_realized.csv", index=False)
    cal = BT.tier_calibration(pr)
    cal.to_csv(T / "prospect_tier_calibration.csv", index=False)
    (T / "backtest_summary.json").write_text(json.dumps(bt, indent=2))
    log(f"    buyers Spearman (market) = {bt['buyers_market']['spearman']:.2f}; "
        f"sign agreement = {bt['buyers_market']['sign_agreement']:.2f}")

    log("5/7 analog matching")
    f26 = AN.build_features(tr26, as26, v26, e26)
    fh = AN.build_features(trh, ash, vh, eh)
    f26.to_csv(T / "analog_features_2026.csv")
    fh.to_csv(T / "analog_features_hist.csv")
    top = AN.top_analogs(f26, fh, k=5)
    stab = AN.analog_stability(f26, fh, k=5, n_draws=200)
    top = top.merge(stab, on=["target", "analog"], how="left")
    hb = hist[hist.role == "buyer"].set_index("trade_id")
    hs = hist[hist.role == "seller"].set_index("trade_id")
    top["analog_headline"] = top.analog.map(trh.headline_asset)
    top["analog_buyer"] = top.analog.map(trh.acquirer)
    top["analog_seller"] = top.analog.map(trh.provider)
    top["analog_buyer_exante"] = top.analog.map(hb.market_net)
    top["analog_buyer_expost"] = top.analog.map(hb.real_net)
    top["analog_seller_expost"] = top.analog.map(hs.real_net)
    top["analog_buyer_made_playoffs"] = top.analog.map(hb.made_playoffs)
    top.to_csv(T / "analogs_top5.csv", index=False)

    if not fast:
        log("6/7 sensitivity analysis (re-values everything per scenario)")
        sens = SN.run(as26, tr26, n_sim=6000)
        cases = [
            ("Rutschman misses 0 more games", "Adley Rutschman", {"games_missed_ros": 0}),
            ("Rutschman misses 30 more games", "Adley Rutschman", {"games_missed_ros": 30}),
            ("Rutschman 2027 salary $14M", "Adley Rutschman", {"future_salaries": "2027:14.0"}),
            ("Narváez valued at zero", "Carlos Narváez", {"valuation": "fixed", "fixed_value_M": 0.0}),
            ("Skubal: Detroit QO pick worth $15M", None, {}),
        ]
        asp = SN.asset_specific(as26, tr26, n_sim=6000, cases=[c for c in cases if c[1]])
        # Detroit QO alternative stress test (trade-level change)
        tr_q = tr26.copy()
        tr_q.loc["T01", ["qo_alt_low", "qo_alt_central", "qo_alt_high"]] = [10, 15, 20]
        eq = evaluate_trades(as26, tr_q, v26, n_sim=6000)
        asp = pd.concat([asp, eq.assign(scenario="Detroit QO pick worth $15M")[
            ["scenario", "trade_id", "team", "role", "market_net", "context_net"]]])
        # Context from contemporaneous ZiPS playoff odds (FanGraphs, Aug 4 2026): shift each
        # listed club's strength so simulated odds match ZiPS "before", then re-measure leverage.
        from tdl import playoff_sim as PS
        zips = pd.read_csv(C.MANUAL / "zips_deadline_2026.csv").set_index("team")
        lev_rows, overrides = [], {}
        for team, z in zips.iterrows():
            d = tr26[(tr26.acquirer == team) | (tr26.provider == team)].date_announced
            if d.empty:
                continue
            lev = PS.calibrated_win_leverage(2026, str(d.iloc[0]), TEAM_IDS[team],
                                             z.playoff_before / 100.0)
            overrides[team] = lev
            lev_rows.append({"team": team, "zips_playoff_before": z.playoff_before,
                             "calibrated_p": lev["p_playoffs"], "dP_per_win": lev["dP_per_win"],
                             "strength_shift": lev["shift"]})
        pd.DataFrame(lev_rows).to_csv(T / "leverage_calibrated_to_zips.csv", index=False)
        ez = evaluate_trades(as26, tr26, v26, n_sim=6000, lev_override=overrides)
        sens = pd.concat([sens, asp, ez.assign(scenario="Playoff odds calibrated to ZiPS")[
            ["scenario", "trade_id", "team", "role", "market_net", "context_net"]]])
        sens.to_csv(T / "sensitivity_2026.csv", index=False)
    else:
        sens = pd.read_csv(T / "sensitivity_2026.csv") if (T / "sensitivity_2026.csv").exists() else None

    log("7/7 figures")
    b = e26[e26.role.isin(["buyer", "swap"])].copy()
    b = b[b.team == b.trade_id.map(tr26.acquirer)]
    b["d_ros_war"] = b.ros_war_in - b.ros_war_out
    b["long_term_cost"] = -b.nonros_net
    price = b[b.d_ros_war > 0.1][["trade_id", "team", "headline", "d_ros_war", "long_term_cost"]].copy()
    price["per_ros_win"] = price.long_term_cost / price.d_ros_war
    price.sort_values("per_ros_win", ascending=False).round(3).to_csv(
        T / "fig1_buyers_price_per_ros_win.csv", index=False)
    short = {"Luis García Jr.": "García Jr.", "Connelly Early": "Early"}
    b["label"] = b.team + " - " + b.headline.map(lambda h: short.get(h, h.split()[-1]))
    FG.short_vs_long(b[["trade_id", "label", "d_ros_war", "long_term_cost"]],
                     {"T02": "accent", "T01": "accent2"},
                     label_ids={"T08", "T07", "T05", "T14", "T03", "T10"})
    if sens is not None:
        FG.sensitivity_panels(sens, [("T01", "DET", "Detroit sells Skubal (seller view)"),
                                     ("T02", "BOS", "Boston buys Rutschman (buyer view)")])
    db = hist[hist.role == "buyer"][["trade_id", "market_net", "real_net"]].copy()
    db["label"] = db.trade_id.map(lambda x: f"{trh.loc[x, 'date_announced'][:4]} "
                                            f"{trh.loc[x, 'acquirer']} - {trh.loc[x, 'headline_asset']}")
    db = db.rename(columns={"market_net": "ex_ante", "real_net": "ex_post"})
    fin_analogs = set(top[top.target.isin(["T01", "T02"])].analog)
    FG.dumbbell(db, fin_analogs)
    FG.playoff_context(e26, {"BOS", "DET", "LAD", "BAL", "CWS"})
    log(f"done in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast", action="store_true")
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()
    main(fast=a.fast, refresh=a.refresh)
