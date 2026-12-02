"""Export everything the web app needs as JSON (web/src/data/*.json).

The app recomputes trade values in the browser from the same ingredients the Python
pipeline uses (projection paths, contracts, prospect tiers, playoff leverage), so this
exporter writes components, not just final numbers. It also writes the Python results so
a parity test (web/scripts/parity.mjs) can confirm the TypeScript port reproduces them.

Run after src/run_pipeline.py:   .venv/bin/python src/export_web.py
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tdl import config as C  # noqa: E402
from tdl import fetch, playoff_sim  # noqa: E402
from tdl.evaluate import TEAM_IDS, _parse_map, remaining_games  # noqa: E402
from tdl.expost import playoff_margin  # noqa: E402
from tdl.projection import SEASON_START, future_war_path, project_player  # noqa: E402
from tdl.statcast import indicators  # noqa: E402
from tdl.valuation import load_tiers, prospect_tier  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "src" / "data"
OUT.mkdir(parents=True, exist_ok=True)
T = C.TABLES
M = C.MANUAL

TEAM_NAMES = {
    "ARI": "Diamondbacks", "ATL": "Braves", "BAL": "Orioles", "BOS": "Red Sox", "CHC": "Cubs",
    "CWS": "White Sox", "CIN": "Reds", "CLE": "Guardians", "COL": "Rockies", "DET": "Tigers",
    "HOU": "Astros", "KC": "Royals", "LAA": "Angels", "LAD": "Dodgers", "MIA": "Marlins",
    "MIL": "Brewers", "MIN": "Twins", "NYM": "Mets", "NYY": "Yankees", "OAK": "Athletics",
    "ATH": "Athletics", "PHI": "Phillies", "PIT": "Pirates", "SD": "Padres", "SF": "Giants",
    "SEA": "Mariners", "STL": "Cardinals", "TB": "Rays", "TEX": "Rangers", "TOR": "Blue Jays",
    "WSH": "Nationals",
}


def clean(o):
    """Make values JSON-safe (NaN -> None, numpy -> python)."""
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating, float)):
        f = float(o)
        return None if (math.isnan(f) or math.isinf(f)) else round(f, 4)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if o is pd.NaT:
        return None
    return o


def dump(name: str, obj):
    (OUT / f"{name}.json").write_text(json.dumps(clean(obj), ensure_ascii=False, indent=1))
    print(f"  wrote {name}.json")


def article_meta(url: str) -> dict:
    try:
        m = fetch.mlb_article(url)
        return {"url": url, "title": m["title"], "published": m["published"], "author": m["author"]}
    except Exception as exc:  # pragma: no cover - network failure path
        return {"url": url, "title": url, "published": None, "error": str(exc)[:80]}


def hitting_line(pid: int, season: int, date: str) -> dict:
    end = (pd.Timestamp(date) - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
    js = fetch.player_stats_range(pid, "hitting", SEASON_START.get(season, f"{season}-03-15"),
                                  end, season)
    keys = ("gamesPlayed", "plateAppearances", "atBats", "hits", "doubles", "triples",
            "homeRuns", "baseOnBalls", "hitByPitch", "sacFlies", "strikeOuts")
    tot = {k: 0 for k in keys}
    n = 0
    for block in js.get("stats", []):
        for sp in block.get("splits", []):         # one split per club for traded players
            if sp.get("sport", {}).get("id", 1) != 1:
                continue
            for k in keys:
                tot[k] += int(sp["stat"].get(k, 0) or 0)
            n += 1
    if not n or not tot["plateAppearances"]:
        return {}
    ab, h, bb, hbp, sf = tot["atBats"], tot["hits"], tot["baseOnBalls"], tot["hitByPitch"], tot["sacFlies"]
    tb = h + tot["doubles"] + 2 * tot["triples"] + 3 * tot["homeRuns"]
    f = lambda x: f"{x:.3f}".lstrip("0") if x < 1 else f"{x:.3f}"
    obp = (h + bb + hbp) / max(ab + bb + hbp + sf, 1)
    return {"G": tot["gamesPlayed"], "PA": tot["plateAppearances"], "AVG": f(h / max(ab, 1)),
            "OBP": f(obp), "SLG": f(tb / max(ab, 1)), "HR": tot["homeRuns"], "BB": bb,
            "SO": tot["strikeOuts"]}


def pitching_line(pid: int, season: int, date: str) -> dict:
    from tdl.projection import fip, pitcher_season_components
    comp = pitcher_season_components(pid, season, date)
    if not comp or not comp["IP"]:
        return {}
    return {"G": comp["G"], "GS": comp["GS"], "IP": round(comp["IP"], 1),
            "ERA": round(9 * comp["ER"] / comp["IP"], 2), "FIP": round(fip(comp, season), 2),
            "K%": round(comp["SO"] / max(comp["BF"], 1), 3),
            "BB%": round(comp["BB"] / max(comp["BF"], 1), 3), "HR": comp["HR"]}


def export_meta():
    tiers = load_tiers()
    dump("meta", {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "deadline": C.DEADLINE_2026,
        "exAnteCutoff": C.EX_ANTE_CUTOFF_2026,
        "dollarsPerWar": C.DOLLARS_PER_WAR,
        "tierDpwBasis": C.TIER_DPW_BASIS,
        "minSalary": C.MIN_SALARY,
        "arb": {"firstBase": C.ARB_FIRST_BASE, "perWar": C.ARB_PER_WAR,
                "minRaise": C.ARB_MIN_RAISE, "maxRaise": C.ARB_MAX_RAISE},
        "discountRate": C.DISCOUNT_RATE,
        "berthValue": C.PLAYOFF_BERTH_VALUE,
        "rateBand": 0.30,
        "gamesPerSeason": C.GAMES_PER_SEASON,
        "tiers": [{"tier": t, **{k: (v if not isinstance(v, float) else round(v, 3))
                                 for k, v in r.items()}} for t, r in tiers.iterrows()],
    })


def export_2026():
    tr = pd.read_csv(M / "trades_2026.csv")
    assets = pd.read_csv(M / "assets_2026.csv")
    valued = pd.read_csv(T / "assets_valued_2026.csv")
    realized = pd.read_csv(T / "assets_realized_2026_retrospective.csv")
    sides = pd.read_csv(T / "trade_sides_2026.csv")
    retro = pd.read_csv(T / "trade_sides_2026_retrospective.csv")
    zips = pd.read_csv(M / "zips_deadline_2026.csv").set_index("team")
    fg = pd.read_csv(M / "fangraphs_odds_2026.csv").set_index("team")
    calib = pd.read_csv(T / "leverage_calibrated_to_zips.csv").set_index("team") \
        if (T / "leverage_calibrated_to_zips.csv").exists() else pd.DataFrame()

    trades_out = []
    for _, t in tr.iterrows():
        urls = [u.strip() for u in str(t.source_urls).split(";") if u.strip()]
        trades_out.append({
            "id": t.trade_id, "date": t.date_announced, "dateOfficial": t.date_official,
            "acquirer": t.acquirer, "provider": t.provider, "headline": t.headline_asset,
            "type": t.trade_type, "acquirerRole": t.acquirer_role, "providerRole": t.provider_role,
            "notes": t.notes, "qo": {"low": t.qo_alt_low, "central": t.qo_alt_central,
                                     "high": t.qo_alt_high, "note": t.get("qo_note")},
            "sources": [article_meta(u) for u in urls],
        })
    dump("trades", trades_out)

    assets_out = []
    for _, a in assets.iterrows():
        tid = a.trade_id
        t = tr.set_index("trade_id").loc[tid]
        season, date = int(str(t.date_announced)[:4]), str(t.date_announced)
        v = valued[(valued.trade_id == tid) & (valued.player == a.player)].iloc[0]
        rec = {
            "trade": tid, "player": a.player, "id": None if pd.isna(a.mlbam_id) else int(a.mlbam_id),
            "from": a.from_team, "to": a.to_team, "kind": a.valuation, "pos": a.pos_group,
            "isPitcher": bool(int(a.is_pitcher)) if not pd.isna(a.is_pitcher) else False,
            "value": {"low": v.low, "central": v.central, "high": v.high},
            "notes": a.get("notes"), "injury": a.get("injury_note"),
            "ilAtTrade": bool(int(a.il_at_trade)) if not pd.isna(a.il_at_trade) else False,
        }
        if a.valuation == "prospect":
            org = a.org_rank_old if not pd.isna(a.org_rank_old) else a.org_rank_new
            rec.update({"tier": prospect_tier(a.top100_rank, org), "top100": a.top100_rank,
                        "orgRankOld": a.org_rank_old, "orgRankNew": a.org_rank_new,
                        "rankSource": a.get("rank_source")})
        elif a.valuation in ("fixed", "cash"):
            rec.update({"fixed": a.fixed_value_M})
        else:
            pos = str(a.pos_group)
            proj = project_player(int(a.mlbam_id), season, date, a.from_team,
                                  catcher=bool(int(a.catcher or 0)),
                                  role_hint=pos if pos in ("SP", "RP") else None)
            path = future_war_path(proj, season, int(a.control_through)) if proj else {}
            games_left = remaining_games(season, date, a.to_team)
            share = 1.0 if pd.isna(a.salary_share) else float(a.salary_share)
            line = pitching_line(int(a.mlbam_id), season, date) if proj and proj.role in ("SP", "RP") \
                else hitting_line(int(a.mlbam_id), season, date)
            try:
                sc = indicators(int(a.mlbam_id), "pitcher" if proj and proj.role in ("SP", "RP")
                                else "batter", season, date)
            except Exception:
                sc = {}
            rec.update({
                "proj": None if proj is None else {
                    "role": proj.role, "age": proj.age, "rateFull": proj.rate_full,
                    "availability": proj.availability, "warPerSeason": proj.war_per_season,
                    "seasons": proj.detail.get("seasons", {}),
                },
                "path": {str(k): w for k, w in path.items()},
                "gamesLeft": games_left, "gamesMissed": int(a.games_missed_ros or 0),
                "salary": float(a.salary_2026_M), "salaryShare": share,
                "controlThrough": int(a.control_through),
                "futureSalaries": {str(k): float(x) for k, x in _parse_map(a.future_salaries).items()},
                "futureStatus": {str(k): str(x) for k, x in _parse_map(a.future_status).items()},
                "contractSource": a.get("contract_source"),
                "preTradeLine": line, "statcast": sc,
                "rosWar": v.ros_war, "totalWar": v.total_war,
            })
        r = realized[(realized.trade_id == tid) & (realized.player == a.player)]
        if len(r):
            rr = r.iloc[0]
            rec["retro"] = {"war": rr.real_war, "surplus": rr.real_surplus}
        assets_out.append(rec)
    dump("assets", assets_out)

    # club context per trade date
    ctx = []
    for _, s in sides.iterrows():
        team = s.team
        lev_cal = calib.loc[team].to_dict() if (len(calib) and team in calib.index) else None
        out = retro[(retro.trade_id == s.trade_id) & (retro.team == team)]
        o = out.iloc[0] if len(out) else None
        ctx.append({
            "trade": s.trade_id, "team": team, "role": s.role, "W": s.W, "L": s.L,
            "pPlayoffs": s.p_playoffs, "pDivision": s.p_division, "leverage": s.dP_per_win,
            "leverageZips": None if lev_cal is None else lev_cal.get("dP_per_win"),
            "zips": None if team not in zips.index else zips.loc[team].to_dict(),
            "fangraphs": None if team not in fg.index else fg.loc[team].to_dict(),
            # Aug 1 run for trades announced before Aug 3 (the Aug 2 run already reflects the
            # Skubal deal); Aug 2 run for deadline-day (Aug 3) trades.
            "fangraphsUsed": None if team not in fg.index else (
                {"date": "Aug 1", "playoff": float(fg.loc[team, "playoff_pct_aug1"])}
                if str(s.trade_id) in set(tr[tr.date_announced < "2026-08-03"].trade_id)
                else {"date": "Aug 2", "playoff": float(fg.loc[team, "playoff_pct_aug2"])}),
            "outcome": None if o is None else {"madePlayoffs": bool(o.made_playoffs),
                                               "margin": o.games_margin,
                                               "finalW": o.final_W, "finalL": o.final_L},
        })
    dump("contexts", ctx)

    keep = ["trade_id", "team", "role", "market_net", "market_fav", "market_unfav",
            "context_net", "context_fav", "context_unfav", "breakeven_berth_value",
            "dP_playoffs", "ros_war_in", "ros_war_out", "surplus_in", "surplus_out",
            "qo_forgone", "verdict"]
    dump("sides", sides[keep].to_dict(orient="records"))

    sens = pd.read_csv(T / "sensitivity_2026.csv")
    dump("sensitivity", sens.to_dict(orient="records"))

    an = pd.read_csv(T / "analogs_top5.csv")
    dump("analogs", an.to_dict(orient="records"))

    # club ledgers: every club's net across evaluated trades
    led = []
    for team, g in sides.groupby("team"):
        led.append({"team": team, "name": TEAM_NAMES.get(team, team), "trades": list(g.trade_id),
                    "roles": list(g.role), "contextNet": g.context_net.sum(),
                    "marketNet": g.market_net.sum(),
                    "rosWarChange": (g.ros_war_in - g.ros_war_out).sum(),
                    "zips": None if team not in zips.index else zips.loc[team].to_dict(),
                    "fangraphs": None if team not in fg.index else fg.loc[team].to_dict()})
    dump("clubs", led)


def export_history():
    trh = pd.read_csv(M / "trades_hist.csv")
    ash = pd.read_csv(M / "assets_hist.csv")
    hist = pd.read_csv(T / "trade_sides_hist_exante_vs_expost.csv")
    va = pd.read_csv(T / "assets_valued_hist.csv")
    ra = pd.read_csv(T / "assets_realized_hist.csv")
    out = []
    for _, t in trh.iterrows():
        sides = hist[hist.trade_id == t.trade_id]
        a = ash[ash.trade_id == t.trade_id].merge(
            va[["trade_id", "player", "tier", "central", "proj_war_season"]],
            on=["trade_id", "player"], how="left").merge(
            ra[["trade_id", "player", "real_war", "real_surplus", "talent_war"]],
            on=["trade_id", "player"], how="left")
        out.append({
            "id": t.trade_id, "date": t.date_announced, "acquirer": t.acquirer,
            "provider": t.provider, "headline": t.headline_asset, "type": t.trade_type,
            "categories": t.categories, "notes": t.get("notes"),
            "sides": [{k: s[k] for k in ("team", "role", "p_playoffs", "market_net",
                                         "context_net", "real_net", "real_war_in",
                                         "real_war_out", "made_playoffs")} for _, s in sides.iterrows()],
            "assets": [{"player": r.player, "from": r.from_team, "to": r.to_team,
                        "kind": r.valuation, "tier": r.tier, "top100": r.top100_rank,
                        "orgRank": r.org_rank_old, "assumed": r.central,
                        "realWar": r.real_war, "realSurplus": r.real_surplus,
                        "talentWar": r.talent_war} for _, r in a.iterrows()],
        })
    dump("history", out)
    dump("backtest", {
        "summary": json.loads((T / "backtest_summary.json").read_text()),
        "loo": pd.read_csv(T / "backtest_loo_spearman.csv").to_dict(orient="records"),
        "calibration": pd.read_csv(T / "prospect_tier_calibration.csv").to_dict(orient="records"),
    })


if __name__ == "__main__":
    print("exporting web data ->", OUT)
    export_meta()
    export_2026()
    export_history()
