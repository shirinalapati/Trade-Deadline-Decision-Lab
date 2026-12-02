"""Turn projections, contracts and prospect rankings into comparable value estimates.

Three building blocks, all expressed in millions of dollars of *surplus value* (value of
expected production at the market price of a win, minus salary owed), discounted to the
trade season:

* MLB players - rest-of-season (ROS) and future-season value through the last season of
  team control, using the Marcel-style projection, known contract salaries, and simple
  arbitration estimates where salaries are not yet set.
* Prospects - tiered values keyed to contemporaneous rankings (MLB Pipeline / Baseball
  America), with low / central / high scenarios taken from published prospect-value
  research (see data/manual/prospect_tiers.csv for sources). We deliberately use tiers
  and ranges rather than player-specific dollar figures.
* Cash and players to be named later - small fixed values.

Contending context is handled separately (see evaluate.py): rest-of-season WAR is
translated into a change in playoff probability using playoff_sim.win_leverage.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import config as C
from .projection import Projection, future_war_path

SCENARIOS = ("low", "central", "high")


# --------------------------------------------------------------------------------------
# Prospect tiers
# --------------------------------------------------------------------------------------
def load_tiers() -> pd.DataFrame:
    return pd.read_csv(C.MANUAL / "prospect_tiers.csv").set_index("tier")


def prospect_tier(overall_rank: float | None, org_rank: float | None,
                  mlb_ready: bool = False) -> str:
    """Map contemporaneous rankings to a tier label.

    ``org_rank`` should be the rank in the *trading* organization when available (the
    market's view at the time); the receiving club's re-rank is used otherwise.
    """
    if overall_rank is not None and not pd.isna(overall_rank):
        r = float(overall_rank)
        if r <= 25:
            return "P1"
        if r <= 50:
            return "P2"
        if r <= 100:
            return "P3"
    if org_rank is not None and not pd.isna(org_rank):
        r = float(org_rank)
        if r <= 10:
            return "P4"
        if r <= 20:
            return "P5"
        if r <= 30:
            return "P6"
    return "P7"


def prospect_value(tier: str, is_pitcher: bool, season: int, scenario: str = "central",
                   tiers: pd.DataFrame | None = None) -> float:
    """Surplus value ($M, trade-season dollars) for a prospect in ``tier``."""
    tiers = load_tiers() if tiers is None else tiers
    col = f"{'pit' if is_pitcher else 'hit'}_{scenario}"
    base = float(tiers.loc[tier, col])           # 2026 dollars at $11.2M per WAR
    return base * C.DOLLARS_PER_WAR[season] / C.TIER_DPW_BASIS


# --------------------------------------------------------------------------------------
# MLB players
# --------------------------------------------------------------------------------------
@dataclass
class MLBValue:
    ros_war: float
    ros_salary: float
    ros_surplus: float
    future_war: float
    future_salary: float
    future_surplus: float
    by_year: dict = field(default_factory=dict)

    @property
    def total_surplus(self) -> float:
        return self.ros_surplus + self.future_surplus

    @property
    def total_war(self) -> float:
        return self.ros_war + self.future_war


def estimate_salary(yr: int, war: float, status: str, last_salary: float) -> float:
    """Salary estimate ($M) for a season without a contracted figure.

    status: "pre" (pre-arbitration), "arb1".."arb4", or "fa". Arbitration salaries rise
    in steps from the prior salary (see config.ARB_* for the rule and its rationale).
    """
    if status == "pre":
        return C.MIN_SALARY.get(yr, 0.8)
    if status.startswith("arb"):
        k = int(status[3:])
        raise_ = float(np.clip(C.ARB_PER_WAR * max(war, 0.0), C.ARB_MIN_RAISE, C.ARB_MAX_RAISE))
        if k == 1 and last_salary <= 1.0:
            return max(C.ARB_FIRST_BASE + C.ARB_PER_WAR * max(war, 0.0),
                       C.MIN_SALARY.get(yr, 0.8))
        return max(last_salary + raise_, C.MIN_SALARY.get(yr, 0.8))
    return max(war, 0) * C.DOLLARS_PER_WAR[yr]


def mlb_value(proj: Projection, season: int, games_remaining: int,
              control_through: int, salary_trade_season: float,
              future_salaries: dict[int, float] | None = None,
              future_status: dict[int, str] | None = None,
              games_missed_ros: int = 0, rate_mult: float = 1.0,
              dpw_mult: float = 1.0, discount: float | None = None) -> MLBValue:
    """Surplus value of an MLB player to the acquiring club.

    ``salary_trade_season`` is the full-season salary ($M); the acquiring club pays the
    prorated remainder (games_remaining / 162) unless cash offsets are modelled
    separately. ``future_salaries`` holds contracted amounts; missing seasons inside the
    control window are estimated with ``future_status`` ("pre", "arb2", ...).
    """
    future_salaries = future_salaries or {}
    future_status = future_status or {}
    discount = C.DISCOUNT_RATE if discount is None else discount
    frac = games_remaining / C.GAMES_PER_SEASON
    avail_games = max(games_remaining - games_missed_ros, 0)
    ros_war = proj.rate_full * rate_mult * min(proj.availability, 1.0) * \
        avail_games / C.GAMES_PER_SEASON
    ros_salary = salary_trade_season * frac
    dpw = C.DOLLARS_PER_WAR[season] * dpw_mult
    ros_surplus = ros_war * dpw - ros_salary
    by_year = {season: {"war": ros_war, "salary": ros_salary, "surplus": ros_surplus}}

    fut_war = fut_sal = fut_sur = 0.0
    path = future_war_path(proj, season, control_through)
    last_sal = salary_trade_season
    for yr, war in path.items():
        war *= rate_mult
        sal = future_salaries.get(yr)
        status = future_status.get(yr, "arb3")
        known = sal is not None and not pd.isna(sal)
        # Club options are known salaries the club may decline, so they are not guaranteed.
        guaranteed = known and status != "opt"
        if not known:
            sal = estimate_salary(yr, war, status, last_sal)
        last_sal = sal
        disc = (1 + discount) ** (yr - season)
        sur = (war * C.DOLLARS_PER_WAR[yr] * dpw_mult - sal) / disc
        if not guaranteed:
            # Pre-arbitration and arbitration seasons are effectively club options: a club
            # can non-tender or release a player rather than pay above his value.
            sur = max(sur, 0.0)
        fut_war += war
        fut_sal += sal
        fut_sur += sur
        by_year[yr] = {"war": war, "salary": sal, "surplus": sur}
    return MLBValue(ros_war=ros_war, ros_salary=ros_salary, ros_surplus=ros_surplus,
                    future_war=fut_war, future_salary=fut_sal, future_surplus=fut_sur,
                    by_year=by_year)
