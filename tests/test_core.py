"""Core checks: data integrity, look-ahead guards, and model invariants.

Run from the repository root:  .venv/bin/python -m pytest -q
Network is only needed the first time (downloads are cached under data/raw/).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tdl import config as C  # noqa: E402
from tdl import fetch, playoff_sim  # noqa: E402
from tdl.valuation import estimate_salary, prospect_tier  # noqa: E402
from tdl.war import pre_trade_rows  # noqa: E402


# --------------------------------------------------------------------------------------
# Data integrity
# --------------------------------------------------------------------------------------
def test_simulator_standings_match_official_standings():
    """Standings rebuilt from game results equal MLB's official standings entering Aug 3."""
    st = playoff_sim.standings_on(2026, "2026-08-03")
    api = fetch.standings(2026, "2026-08-02")
    official = {tr["team"]["id"]: (tr["wins"], tr["losses"]) for rec in api["records"]
                for tr in rec["teamRecords"]}
    rebuilt = {tid: (int(r.W), int(r.L)) for tid, r in st.iterrows()}
    assert rebuilt == official


def test_every_traded_player_is_in_official_transactions():
    path = C.TABLES / "verification.csv"
    if not path.exists():
        pytest.skip("run src/run_pipeline.py first")
    ver = pd.read_csv(path)
    assert (ver.status != "NOT FOUND").all(), ver[ver.status == "NOT FOUND"]


def test_manual_tables_have_required_fields():
    for name in ("assets_2026.csv", "assets_hist.csv"):
        a = pd.read_csv(C.MANUAL / name)
        mlb = a[a.valuation == "mlb"]
        assert mlb.control_through.notna().all(), f"{name}: MLB player without control year"
        sal = "salary_2026_M" if "salary_2026_M" in a else "salary_M"
        assert mlb[sal].notna().all(), f"{name}: MLB player without salary"
        assert set(a.valuation) <= {"mlb", "prospect", "fixed", "cash"}


# --------------------------------------------------------------------------------------
# Look-ahead guards
# --------------------------------------------------------------------------------------
def test_pre_trade_rows_exclude_post_trade_stints():
    rows = pre_trade_rows(669373, 2026, "DET")        # Tarik Skubal
    cur = rows[rows.season == 2026]
    assert set(cur.team) == {"DET"}, "post-trade (LAD) stint leaked into ex ante data"


def test_2026_sources_published_by_deadline_night():
    """Every MLB.com article cited for the 2026 trades was published by the cutoff."""
    t = pd.read_csv(C.MANUAL / "trades_2026.csv")
    cutoff = pd.Timestamp(C.EX_ANTE_CUTOFF_2026)
    for urls in t.source_urls:
        for url in str(urls).split(";"):
            meta = fetch.mlb_article(url.strip())
            pub = pd.Timestamp(meta["published"])
            assert pub <= cutoff, f"{url} published {pub} after cutoff"


def test_statcast_window_ends_before_trade():
    from tdl.statcast import load_pitches
    df = load_pitches(656492, "pitcher", 2026, "2026-08-03")   # Foster Griffin
    assert pd.to_datetime(df.game_date).max() < pd.Timestamp("2026-08-03")


# --------------------------------------------------------------------------------------
# Model invariants
# --------------------------------------------------------------------------------------
def test_playoff_formats():
    assert playoff_sim.playoff_spots(2016) == (3, 2)
    assert playoff_sim.playoff_spots(2023) == (3, 3)


def test_prospect_tiers():
    assert prospect_tier(25, 5) == "P1"
    assert prospect_tier(49, 2) == "P2"
    assert prospect_tier(63, 2) == "P3"
    assert prospect_tier(None, 4) == "P4"
    assert prospect_tier(None, 14) == "P5"
    assert prospect_tier(None, 29) == "P6"
    assert prospect_tier(None, None) == "P7"


def test_arbitration_salaries_rise_in_steps():
    s1 = estimate_salary(2027, 2.0, "arb1", 0.8)
    s2 = estimate_salary(2028, 2.0, "arb2", s1)
    s3 = estimate_salary(2029, 2.0, "arb3", s2)
    assert C.MIN_SALARY[2027] < s1 < s2 < s3
    assert estimate_salary(2027, 3.0, "pre", 0.8) == C.MIN_SALARY[2027]


def test_non_tender_floor():
    """A non-guaranteed season never carries negative surplus (club can non-tender)."""
    from tdl.projection import Projection
    from tdl.valuation import mlb_value
    weak = Projection(1, "x", "RP", 31, rate_full=0.1, exp_pt_per_season=40, full_pt=60,
                      availability=0.6, war_per_season=0.06)
    v = mlb_value(weak, 2026, 50, 2029, 3.0, future_status={2027: "arb2", 2028: "arb3",
                                                            2029: "arb3"})
    assert all(v.by_year[y]["surplus"] >= 0 for y in (2027, 2028, 2029))
