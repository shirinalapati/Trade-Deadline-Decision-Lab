"""Render the report's tables as Markdown from results/tables (no hand transcription).

Usage: .venv/bin/python src/report_tables.py   -> writes results/report_tables.md
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "results" / "tables"
M = ROOT / "data" / "manual"


def fmt_money(x):
    return "" if pd.isna(x) else f"{x:+,.0f}"


def pct(x):
    return "" if pd.isna(x) else f"{100 * x:.0f}%"


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(out)


def trades_table() -> str:
    ev = pd.read_csv(T / "trade_sides_2026.csv")
    tr = pd.read_csv(M / "trades_2026.csv").set_index("trade_id")
    zips = pd.read_csv(M / "zips_deadline_2026.csv").set_index("team")
    rows = []
    for tid, t in tr.iterrows():
        for team in (t.acquirer, t.provider):
            r = ev[(ev.trade_id == tid) & (ev.team == team)].iloc[0]
            rows.append({
                "Trade": f"{tid} {t.headline_asset}",
                "Club (role)": f"{team} ({r.role})",
                "Record": f"{int(r.W)}-{int(r.L)}",
                "Sim. playoff odds": pct(r.p_playoffs),
                "ZiPS odds (before)": "" if team not in zips.index else f"{zips.loc[team, 'playoff_before']:.0f}%",
                "ROS WAR in/out": f"{r.ros_war_in:.1f} / {r.ros_war_out:.1f}",
                "Market net $M (unfav, central, fav)": f"{fmt_money(r.market_unfav)}, {fmt_money(r.market_net)}, {fmt_money(r.market_fav)}",
                "Context net $M": fmt_money(r.context_net),
                "Verdict": r.verdict,
            })
    return md_table(pd.DataFrame(rows))


def hist_table() -> str:
    h = pd.read_csv(T / "trade_sides_hist_exante_vs_expost.csv")
    tr = pd.read_csv(M / "trades_hist.csv").set_index("trade_id")
    rows = []
    for tid, t in tr.iterrows():
        b = h[(h.trade_id == tid) & (h.team == t.acquirer)].iloc[0]
        s = h[(h.trade_id == tid) & (h.team == t.provider)].iloc[0]
        rows.append({
            "Trade": f"{tid} {t.date_announced[:4]} {t.headline_asset} ({t.provider}→{t.acquirer})",
            "Buyer odds": pct(b.p_playoffs),
            "Ex ante buyer net $M": fmt_money(b.market_net),
            "Ex post buyer net $M": fmt_money(b.real_net),
            "Buyer WAR received / given": f"{b.real_war_in:.1f} / {b.real_war_out:.1f}",
            "Buyer made playoffs": "yes" if b.made_playoffs else "no",
            "Illustrates": t.categories,
        })
    return md_table(pd.DataFrame(rows))


def analog_table(targets=("T01", "T02")) -> str:
    an = pd.read_csv(T / "analogs_top5.csv")
    tr = pd.read_csv(M / "trades_hist.csv").set_index("trade_id")
    rows = []
    for _, r in an[an.target.isin(targets)].iterrows():
        rows.append({
            "2026 trade": r.target,
            "Analog": f"{r.analog} {tr.loc[r.analog, 'date_announced'][:4]} {r.analog_headline} ({r.analog_seller}→{r.analog_buyer})",
            "Distance": f"{r.distance:.2f}",
            "Stability": f"{100 * r.share_in_top_k:.0f}%",
            "Largest difference": r.largest_gap,
            "Buyer net ex ante $M": fmt_money(r.analog_buyer_exante),
            "Buyer net ex post $M": fmt_money(r.analog_buyer_expost),
            "Seller net ex post $M": fmt_money(r.analog_seller_expost),
        })
    return md_table(pd.DataFrame(rows))


def all_analogs() -> str:
    an = pd.read_csv(T / "analogs_top5.csv")
    tr = pd.read_csv(M / "trades_hist.csv").set_index("trade_id")
    t26 = pd.read_csv(M / "trades_2026.csv").set_index("trade_id")
    rows = []
    for tid, g in an.groupby("target"):
        names = [f"{a} ({tr.loc[a, 'headline_asset'].split()[-1]} {tr.loc[a, 'date_announced'][:4]})"
                 for a in g.analog]
        rows.append({"2026 trade": f"{tid} {t26.loc[tid, 'headline_asset']}",
                     "Five nearest historical analogs (closest first)": "; ".join(names),
                     "Median distance": f"{g.distance.median():.2f}"})
    return md_table(pd.DataFrame(rows))


def sensitivity_table() -> str:
    s = pd.read_csv(T / "sensitivity_2026.csv")
    keep = [("T01", "DET"), ("T02", "BOS"), ("T07", "CHC"), ("T08", "CWS"), ("T14", "TB"),
            ("T22", "MIL"), ("T24", "MIN")]
    s = s[s.apply(lambda r: (r.trade_id, r.team) in keep, axis=1)]
    s["side"] = s.trade_id + " " + s.team
    order = list(dict.fromkeys(s.scenario))
    piv = s.pivot_table(index="scenario", columns="side", values="context_net", aggfunc="first").reindex(order)
    piv = piv.map(lambda x: f"{x:+.0f}")
    piv.insert(0, "Scenario", piv.index)
    return md_table(piv.reset_index(drop=True))


def calibration_table() -> str:
    c = pd.read_csv(T / "prospect_tier_calibration.csv")
    c = c.rename(columns={"tier": "Tier", "n_prospects": "Prospects", "mean_assumed": "Mean assumed $M",
                          "mean_realized": "Mean realized $M", "median_realized": "Median realized $M",
                          "share_positive": "Share > $1M", "realized_to_assumed": "Realized / assumed",
                          "loo_ratio_min": "LOO min", "loo_ratio_max": "LOO max"})
    for col in ("Mean assumed $M", "Mean realized $M", "Median realized $M"):
        c[col] = c[col].map(lambda x: f"{x:.1f}")
    c["Share > $1M"] = c["Share > $1M"].map(lambda x: f"{100 * x:.0f}%")
    for col in ("Realized / assumed", "LOO min", "LOO max"):
        c[col] = c[col].map(lambda x: f"{x:.2f}")
    return md_table(c[["Tier", "Prospects", "Mean assumed $M", "Mean realized $M", "Median realized $M",
                       "Share > $1M", "Realized / assumed", "LOO min", "LOO max"]])


def retrospective_table() -> str:
    ra = pd.read_csv(T / "assets_realized_2026_retrospective.csv")
    r = ra[ra.trade_id.isin(["T01", "T02", "T07", "T08", "T14", "T22", "T24"]) & (ra.kind == "mlb")]
    r = r[["trade_id", "player", "to_team", "real_war", "real_surplus"]].copy()
    r["real_war"] = r.real_war.map(lambda x: f"{x:.2f}")
    r["real_surplus"] = r.real_surplus.map(lambda x: f"{x:+.1f}")
    return md_table(r.rename(columns={"trade_id": "Trade", "player": "Player", "to_team": "New club",
                                      "real_war": "bWAR after trade (2026)",
                                      "real_surplus": "Realized surplus $M"}))


if __name__ == "__main__":
    bt = json.loads((T / "backtest_summary.json").read_text())
    parts = ["## All 26 trades (both sides)\n", trades_table(), "\n\n## Historical sample\n", hist_table(),
             "\n\n## Featured-trade analogs\n", analog_table(), "\n\n## All analogs\n", all_analogs(),
             "\n\n## Sensitivity\n", sensitivity_table(), "\n\n## Tier calibration\n",
             calibration_table(), "\n\n## Retrospective\n", retrospective_table(),
             "\n\n## Backtest summary\n```\n" + json.dumps(bt, indent=1) + "\n```\n"]
    out = ROOT / "results" / "report_tables.md"
    out.write_text("\n".join(parts))
    print("wrote", out)
