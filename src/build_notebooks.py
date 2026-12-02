"""Generate and execute the three research notebooks from pipeline outputs.

Usage (after src/run_pipeline.py):  .venv/bin/python src/build_notebooks.py
The notebooks read results/tables/*.csv so they stay light and reproducible.
"""
from __future__ import annotations

from pathlib import Path

import nbformat as nbf
from nbconvert.preprocessors import ExecutePreprocessor

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / "notebooks"
NB.mkdir(exist_ok=True)

SETUP = """import sys, json
from pathlib import Path
ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
sys.path.insert(0, str(ROOT / "src"))
import pandas as pd
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30)
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")
T = ROOT / "results" / "tables"
"""


def md(s):
    return nbf.v4.new_markdown_cell(s)


def code(s):
    return nbf.v4.new_code_cell(s)


def nb_overview():
    cells = [
        md("# 01 - The 2026 deadline: context, underlying indicators, and first-pass values\n\n"
           "Everything in this notebook uses information available on the trade date unless a "
           "cell is explicitly labelled **retrospective**. Sources and cutoff rules: "
           "`data/README.md`."),
        code(SETUP),
        md("## 1. The 26 trades and verification against MLB's transaction records"),
        code("trades = pd.read_csv(ROOT/'data/manual/trades_2026.csv')\n"
             "ver = pd.read_csv(T/'verification.csv')\n"
             "print(ver.groupby(['set','status']).size())\n"
             "trades[['trade_id','date_announced','acquirer','provider','headline_asset','trade_type']]"),
        md("## 2. Contending context on the trade date\n\n"
           "Simulated from standings and run differential entering each trade date "
           "(`src/tdl/playoff_sim.py`). `dP_per_win` is the playoff probability one extra "
           "win of rest-of-season talent would add - the marginal value of a win. ZiPS "
           "(FanGraphs, Aug 4 2026) is shown for comparison where available."),
        code("ev = pd.read_csv(T/'trade_sides_2026.csv')\n"
             "zips = pd.read_csv(ROOT/'data/manual/zips_deadline_2026.csv').set_index('team')\n"
             "ctx = ev.drop_duplicates('team')[['team','W','L','p_playoffs','p_division','dP_per_win']].copy()\n"
             "ctx['zips_playoff_before'] = ctx.team.map(zips.playoff_before / 100)\n"
             "ctx.sort_values('p_playoffs', ascending=False)"),
        md("Note the large gaps for Washington, Baltimore and the White Sox: a standings-only "
           "model cannot see roster projections. For the two featured clubs (Detroit, Boston) the "
           "two sources agree within about five points. The sensitivity analysis re-runs the "
           "context with leverage calibrated to ZiPS."),
        md("## 3. Underlying indicators before the trade (Statcast, pitches before the trade date)"),
        code("from tdl.statcast import indicators\n"
             "rows = []\n"
             "for name, pid, kind, d in [('Foster Griffin',656492,'pitcher','2026-08-03'),\n"
             "    ('Connelly Early',813349,'pitcher','2026-07-26'),('Tarik Skubal',669373,'pitcher','2026-08-02'),\n"
             "    ('Luis Castillo',622491,'pitcher','2026-08-01'),('Freddy Peralta',642547,'pitcher','2026-08-02'),\n"
             "    ('Clay Holmes',605280,'pitcher','2026-08-03'),('Adley Rutschman',668939,'batter','2026-08-03'),\n"
             "    ('Luis Garcia Jr.',671277,'batter','2026-08-02'),('Curtis Mead',678554,'batter','2026-07-26'),\n"
             "    ('Liam Hicks',689414,'batter','2026-08-03'),('Carlos Narvaez',665966,'batter','2026-08-03')]:\n"
             "    r = indicators(pid, kind, 2026, d); r.update(player=name, type=kind); rows.append(r)\n"
             "pd.DataFrame(rows).set_index('player')[['type','PA','wOBA','xwOBA','K%','BB%','Barrel%','HardHit%','GB%']]"),
        md("For pitchers these are *allowed* figures. Griffin's and Early's ERAs ran well ahead of "
           "their FIP (4.09 and 4.60); Peralta's 4.99 ERA hid a .303 xwOBA allowed; Hicks's .360 wOBA "
           "rested on a .309 xwOBA; Rutschman's bat was supported (.340 wOBA vs .348 xwOBA)."),
        md("## 4. Asset values (central case) and trade-side verdicts"),
        code("va = pd.read_csv(T/'assets_valued_2026.csv')\n"
             "va[['trade_id','player','to_team','tier','low','central','high','ros_war','total_war']].round(2)"),
        code("ev[['trade_id','team','role','p_playoffs','ros_war_in','ros_war_out','market_net','market_fav',"
             "'market_unfav','context_net','context_fav','context_unfav','breakeven_berth_value','verdict']].round(2)"),
        md("## 5. Retrospective only (post-deadline information)\n\nNot used in any decision "
           "evaluation above."),
        code("ra = pd.read_csv(T/'assets_realized_2026_retrospective.csv')\n"
             "ra[['trade_id','player','to_team','real_war','real_surplus']].round(2)"),
    ]
    return cells


def nb_backtest():
    cells = [
        md("# 02 - Historical deadline trades (2014-2023): ex ante vs ex post\n\n"
           "25 trades chosen to span trade types (rentals, controllable stars, sign-and-flip "
           "starters, catcher deals, rebuild sell-offs). The sample is small and "
           "hand-picked, so this is a structured retrospective, not a validated forecasting model."),
        code(SETUP),
        code("h = pd.read_csv(T/'trade_sides_hist_exante_vs_expost.csv')\n"
             "b = h[h.role=='buyer'].copy()\n"
             "b[['trade_id','team','headline','p_playoffs','market_net','context_net','real_net','made_playoffs']].round(1)"),
        md("## 1. Does the ex ante value rank trades the way they turned out?"),
        code("bt = json.loads((T/'backtest_summary.json').read_text())\nbt"),
        code("pd.read_csv(T/'backtest_loo_spearman.csv').describe()"),
        md("Rank agreement is weak, and leaving out any single trade does not change that. Two "
           "reasons: realized prospect value is extremely right-skewed (a Josh Hader or Tyler "
           "Glasnow dominates a decade of outcomes), and the sample over-represents famous "
           "lopsided trades. The framework is useful for weighing a decision's expected value "
           "and its risks, not for predicting which trades will look best in hindsight."),
        md("## 2. Prospect tiers: assumed vs realized"),
        code("pd.read_csv(T/'prospect_tier_calibration.csv').round(2)"),
        code("pr = pd.read_csv(T/'prospects_hist_assumed_vs_realized.csv')\n"
             "pr.sort_values('real_surplus', ascending=False)[['trade_id','player','tier','assumed_central','real_war','real_surplus']].head(15).round(1)"),
        md("Means sit far above medians in every tier: most prospects return little, a few return "
           "a great deal. That is why the report presents prospect value as a range and judges "
           "decisions by expected value *and* by how badly they can go wrong."),
    ]
    return cells


def nb_case_studies():
    cells = [
        md("# 03 - Case studies: Detroit sells Skubal; Boston buys Rutschman\n\n"
           "Analogs, contemporaneous projections, sensitivity, and a separated retrospective."),
        code(SETUP),
        md("## 1. Trade-side values"),
        code("ev = pd.read_csv(T/'trade_sides_2026.csv')\n"
             "fin = ev[((ev.trade_id=='T01')&(ev.team=='DET'))|((ev.trade_id=='T02')&(ev.team=='BOS'))]\n"
             "fin.T"),
        md("## 2. Contemporaneous ZiPS projections (FanGraphs, Aug 4 2026)"),
        code("pd.read_csv(ROOT/'data/manual/zips_deadline_2026.csv').set_index('team').loc[['DET','BOS','LAD','BAL']]"),
        md("## 3. October value for near-certain playoff clubs (simple series model)"),
        code("from tdl.postseason import scenario_grid, everyday_title_delta\n"
             "pd.DataFrame(scenario_grid())"),
        code("pd.DataFrame([dict(edge=e, **everyday_title_delta(0.52, e*0.85)) for e in (0.8,1.4,2.0)])"),
        md("## 4. Historical analogs (nearest by decision-relevant features)"),
        code("an = pd.read_csv(T/'analogs_top5.csv')\n"
             "an[an.target.isin(['T01','T02'])][['target','analog','analog_headline','distance','share_in_top_k',"
             "'largest_gap','analog_buyer_exante','analog_buyer_expost','analog_buyer_made_playoffs']].round(2)"),
        md("## 5. Sensitivity: does any single assumption flip the verdict?"),
        code("s = pd.read_csv(T/'sensitivity_2026.csv')\n"
             "piv = s[((s.trade_id=='T01')&(s.team=='DET'))|((s.trade_id=='T02')&(s.team=='BOS'))]\n"
             "piv.pivot_table(index='scenario', columns='team', values='context_net').round(1)"),
        md("## 6. Retrospective only (not used in the evaluation)"),
        code("r = pd.read_csv(T/'trade_sides_2026_retrospective.csv')\n"
             "r[r.trade_id.isin(['T01','T02'])][['trade_id','team','real_war_in','real_war_out','made_playoffs','games_margin']]"),
    ]
    return cells


def build(name, cells):
    nb = nbf.v4.new_notebook()
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3",
                                    "language": "python"}
    ep = ExecutePreprocessor(timeout=900, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": str(NB)}})
    nbf.write(nb, NB / name)
    print("wrote", NB / name)


if __name__ == "__main__":
    build("01_deadline_2026_overview.ipynb", nb_overview())
    build("02_historical_backtest.ipynb", nb_backtest())
    build("03_case_studies_analogs_sensitivity.ipynb", nb_case_studies())
