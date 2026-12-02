"""Project paths, key dates and modelling assumptions.

Every number that drives a valuation lives here or in ``data/manual`` so that the
assumptions are visible in one place and can be varied in sensitivity analysis.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW = DATA / "raw"
MANUAL = DATA / "manual"
PROCESSED = DATA / "processed"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
TABLES = RESULTS / "tables"

for _p in (RAW, MANUAL, PROCESSED, RESULTS, FIGURES, TABLES):
    _p.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------------------------------------------
# Key dates
# --------------------------------------------------------------------------------------
DEADLINE_2026 = "2026-08-03"          # 6 p.m. ET
# Information cutoff for "ex ante" fields: anything published after this timestamp is
# treated as post-deadline information and kept out of the decision evaluation.
EX_ANTE_CUTOFF_2026 = "2026-08-05T04:00:00Z"   # end of Aug 4 ET: same-day/next-day
# coverage and projections that use only pre-deadline information

# Regular-season games in a full season, used to prorate rest-of-season value.
GAMES_PER_SEASON = 162

# --------------------------------------------------------------------------------------
# Market price of a win ($ per WAR), in millions of current dollars.
# Central values follow the commonly used FanGraphs-style free-agent estimates
# (see data/manual/assumptions.csv for sources and the low/high range).
# --------------------------------------------------------------------------------------
DOLLARS_PER_WAR = {  # $M per WAR (central). Smoothed ~3%/yr between sourced anchors:
    # 2014 $7.7M (Swartz, FanGraphs 2017 retrospective) and 2026 $11.2M (Clemens, FanGraphs,
    # "What Are Teams Paying For A Win In Free Agency? 2026 Edition", Feb 24 2026). Year-by-
    # year published estimates are noisy (e.g., 2021 $5.9M pandemic market), so a smooth
    # series is used for consistency; see data/manual/valuation_sources.md.
    2014: 7.7, 2015: 7.9, 2016: 8.2, 2017: 8.5, 2018: 8.7, 2019: 9.0, 2020: 9.3,
    2021: 9.6, 2022: 9.9, 2023: 10.2, 2024: 10.5, 2025: 10.9, 2026: 11.2, 2027: 11.5,
    2028: 11.9, 2029: 12.2, 2030: 12.6, 2031: 13.0, 2032: 13.4, 2033: 13.8,
}
DOLLARS_PER_WAR_RANGE = (0.8, 1.2)    # multiplicative low/high bounds for sensitivity
# The prospect tier dollars (data/manual/prospect_tiers.csv) were derived at FanGraphs'
# 2026 price of $11.2M per WAR; they scale with any change to the $/WAR table.
TIER_DPW_BASIS = 11.2

# Annual nominal discount rate applied to future seasons. With ~3% annual growth in the
# price of a win this nets to ~7%, matching FanGraphs' 2026 prospect-valuation model.
DISCOUNT_RATE = 0.10

# League-minimum style salary used for pre-arbitration players ($M).
MIN_SALARY = {2014: 0.5, 2015: 0.507, 2016: 0.507, 2017: 0.535, 2018: 0.545,
              2019: 0.555, 2020: 0.563, 2021: 0.570, 2022: 0.700, 2023: 0.720,
              2024: 0.740, 2025: 0.760, 2026: 0.780, 2027: 0.800, 2028: 0.820,
              2029: 0.840, 2030: 0.860, 2031: 0.880, 2032: 0.900, 2033: 0.920}

# Arbitration salary progression (simple, transparent rule; $M). First arbitration year:
# ARB_FIRST_BASE + ARB_PER_WAR * projected WAR. Later years: previous salary +
# ARB_PER_WAR * projected WAR, with raises clipped to [ARB_MIN_RAISE, ARB_MAX_RAISE].
# Arbitration awards are anchored on prior salary and counting stats, so they rise in
# steps rather than jumping to a share of open-market value.
ARB_FIRST_BASE = 1.5
ARB_PER_WAR = 2.0
ARB_MIN_RAISE = 0.5
ARB_MAX_RAISE = 8.0

# --------------------------------------------------------------------------------------
# Projection settings (Marcel-style, see projection.py)
# --------------------------------------------------------------------------------------
# Marcel-style weights for (current season pre-trade, last season, two seasons ago).
PROJ_WEIGHTS_HIT = (5, 4, 3)
PROJ_WEIGHTS_PIT = (3, 2, 1)
# Regression toward league-average rates, expressed in *weighted* playing time units
# (Marcel adds 1200 weighted PA for hitters). Pitcher WAR at Baseball-Reference is
# runs-allowed based and noisier, so pitchers are regressed harder.
REGRESS_PA = 1200
REGRESS_IP_SP = 300
REGRESS_IP_RP = 150
# League-average rates (Baseball-Reference sets ~1,000 WAR per season: roughly 1.8 WAR
# per 600 PA for hitters and per 180 IP for starters; relievers ~0.4 per 65 IP).
PRIOR_RATE_HIT = 1.8            # WAR per 600 PA
PRIOR_RATE_SP = 1.8             # WAR per 180 IP
PRIOR_RATE_RP = 0.4             # WAR per 65 IP
# Weight on the FIP-based estimate when blending a pitcher-season's WAR (0 = pure RA9).
FIP_BLEND = 0.5
RUNS_PER_WIN = 9.8
# Aging: change in projected full-season WAR per year of age.
AGING_YOUNG = 0.20              # per year younger than 27 (full-time hitter/SP scale)
AGING_OLD = 0.40                # per year older than 30 (full-time hitter/SP scale)
AGE_PRIME = (27, 30)
# Relievers' WAR scale is smaller; aging steps are scaled by innings (65 / 180).
AGING_RP_SCALE = 65 / 180
# Weight on the xwOBA-based estimate when blending a hitter-season's batting value
# (Statcast seasons 2015+ only); 0 = actual results only.
XWOBA_BLEND = 0.5
WOBA_SCALE = 1.2                # runs per unit of wOBA per PA (approximately 1.15-1.25)

# --------------------------------------------------------------------------------------
# Contending context
# --------------------------------------------------------------------------------------
# Value of a postseason berth ($M) used to translate rest-of-season wins into value for
# a specific club (value of a ROS win = d P(playoffs)/d win x value of a berth). The
# break-even value implied by each trade is reported so readers can apply their own.
# Anchors: Gennaro (SABR BRJ 2009): a postseason appearance worth ~$30-40M NPV for a
# mid-market club and >$50M for top-quartile markets (2009 dollars); Krautmann & Ciecka
# (J. Sports Econ. 2009): ~$11M expected postseason gate. Scaled to 2026 revenues.
PLAYOFF_BERTH_VALUE = {"low": 30.0, "central": 60.0, "high": 120.0}

# Expected playing time per future season for a healthy regular.
FULL_SEASON_PA = 600
FULL_SEASON_PA_C = 480          # catchers play less
FULL_SEASON_IP_SP = 170
FULL_SEASON_IP_RP = 60

# --------------------------------------------------------------------------------------
# Playoff simulation
# --------------------------------------------------------------------------------------
SIM_N = 20000
SIM_SEED = 20260803
HOME_EDGE = 0.04               # home-field win-probability edge (about a .540 home W%)
REGRESS_GAMES = 55             # games of .500 added to a team's run-differential W%
PYTHAG_EXP = 1.83
