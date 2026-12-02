"""Simplified, clearly labelled WAR projections built only from pre-trade information.

This is *not* ZiPS or Steamer. Archived contemporaneous projections are not publicly
available for most historical trade dates, so every MLB player in the study is projected
with the same transparent Marcel-style recipe:

1. Take Baseball-Reference WAR and playing time for the two seasons before the trade and
   the trade season *up to the trade* (stints with the trading club and earlier).
2. For pitchers, blend each season's runs-allowed-based WAR with a FIP-based version
   (``config.FIP_BLEND``) so that strikeouts, walks and home runs - the more stable
   components - carry weight alongside ERA.
3. Weight seasons (hitters 5/4/3, pitchers 3/2/1) and regress toward league-average
   rates with a fixed amount of weighted playing time.
4. Convert to a full-season WAR rate, estimate availability from recent playing time,
   and apply a simple aging adjustment for future seasons.

Outputs are rates and expected playing time; valuation.py turns them into rest-of-season
and future-season value.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

import numpy as np
import pandas as pd

from . import config as C
from . import fetch
from .war import pre_trade_rows

SEASON_START = {2014: "2014-03-22", 2015: "2015-04-05", 2016: "2016-04-03",
                2017: "2017-04-02", 2018: "2018-03-29", 2019: "2019-03-20",
                2021: "2021-04-01", 2022: "2022-04-07", 2023: "2023-03-30",
                2024: "2024-03-20", 2025: "2025-03-18", 2026: "2026-03-25"}


@dataclass
class Projection:
    mlbam_id: int
    name: str
    role: str                      # "H", "SP" or "RP"
    age: float                     # age during the trade season (Baseball-Reference)
    rate_full: float               # projected WAR per full season of playing time
    exp_pt_per_season: float       # expected PA (hitters) or IP (pitchers) per season
    full_pt: float                 # full-season playing-time unit for the role
    availability: float            # exp_pt_per_season / full_pt
    war_per_season: float          # rate_full * availability (before aging)
    detail: dict = field(default_factory=dict)


# --------------------------------------------------------------------------------------
# FIP helpers (pitchers)
# --------------------------------------------------------------------------------------
_FIP_CONST_CACHE: dict[int, float] = {}


def fip_constant(season: int) -> float:
    """League FIP constant from MLB Stats API team pitching totals for the season."""
    if season in _FIP_CONST_CACHE:
        return _FIP_CONST_CACHE[season]
    js = fetch.get_json(f"{fetch.STATSAPI}/teams/stats",
                        params={"season": season, "sportIds": 1, "group": "pitching",
                                "stats": "season"})
    tot = {"er": 0, "hr": 0, "bb": 0, "hbp": 0, "so": 0, "outs": 0}
    for split in js["stats"][0]["splits"]:
        st = split["stat"]
        tot["er"] += st.get("earnedRuns", 0)
        tot["hr"] += st.get("homeRuns", 0)
        tot["bb"] += st.get("baseOnBalls", 0)
        tot["hbp"] += st.get("hitByPitch", 0)
        tot["so"] += st.get("strikeOuts", 0)
        tot["outs"] += st.get("outs", 0)
    ip = tot["outs"] / 3
    lg_era = 9 * tot["er"] / ip
    c = lg_era - (13 * tot["hr"] + 3 * (tot["bb"] + tot["hbp"]) - 2 * tot["so"]) / ip
    _FIP_CONST_CACHE[season] = c
    return c


def _ip_from_str(ip: str | float) -> float:
    s = str(ip)
    if "." in s:
        whole, frac = s.split(".")
        return int(whole) + int(frac) / 3
    return float(s)


def pitching_components(stat: dict) -> dict:
    ip = _ip_from_str(stat.get("inningsPitched", "0"))
    return {"IP": ip, "ER": stat.get("earnedRuns", 0), "R": stat.get("runs", 0),
            "HR": stat.get("homeRuns", 0), "BB": stat.get("baseOnBalls", 0),
            "HBP": stat.get("hitByPitch", 0), "SO": stat.get("strikeOuts", 0),
            "BF": stat.get("battersFaced", 0), "GS": stat.get("gamesStarted", 0),
            "G": stat.get("gamesPlayed", 0)}


def fip(comp: dict, season: int) -> float | None:
    if comp["IP"] <= 0:
        return None
    return (13 * comp["HR"] + 3 * (comp["BB"] + comp["HBP"]) - 2 * comp["SO"]) / comp["IP"] \
        + fip_constant(season)


def pitcher_season_components(mlbam_id: int, season: int, trade_date: str | None = None
                              ) -> dict | None:
    """Pitching components for a full season, or for the trade season up to the day
    before the trade when ``trade_date`` is given."""
    if trade_date is not None:
        end = (pd.Timestamp(trade_date) - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        js = fetch.player_stats_range(mlbam_id, "pitching", SEASON_START.get(season,
                                      f"{season}-03-15"), end, season)
    else:
        js = fetch.player_year_by_year(mlbam_id, "pitching")
    splits = []
    for block in js.get("stats", []):
        for sp in block.get("splits", []):
            if trade_date is None and int(sp.get("season", 0)) != season:
                continue
            if sp.get("sport", {}).get("id", 1) != 1:
                continue
            splits.append(sp)
    if not splits:
        return None
    # both endpoints can return one split per club for traded players: sum them
    tot = None
    for sp in splits:
        comp = pitching_components(sp["stat"])
        if tot is None:
            tot = comp
        else:
            for k in tot:
                tot[k] += comp[k]
    return tot


# --------------------------------------------------------------------------------------
# Main projection
# --------------------------------------------------------------------------------------
def _team_games_before(season: int, trade_date: str) -> float:
    start = pd.Timestamp(SEASON_START.get(season, f"{season}-03-28"))
    end = pd.Timestamp(trade_date)
    frac = (end - start).days / 186.0           # ~186 days in a regular season
    return float(np.clip(frac, 0.05, 1.0) * C.GAMES_PER_SEASON)


def project_player(mlbam_id: int, season: int, trade_date: str, from_team: str,
                   catcher: bool = False, role_hint: str | None = None,
                   use_fip: bool = True, use_xwoba: bool = True) -> Projection | None:
    rows = pre_trade_rows(mlbam_id, season, from_team)
    rows = rows[rows.season >= season - 2]
    if rows.empty:
        return None
    by = rows.groupby("season").agg(PA=("PA", "sum"), IP=("IP", "sum"), WAR=("WAR", "sum"),
                                    WAR_bat=("WAR_bat", "sum"), WAR_pit=("WAR_pit", "sum"),
                                    IPs=("IPouts_start", "sum"), IPr=("IPouts_relief", "sum"),
                                    age=("age", "first"), name=("name", "first"))
    name = str(by["name"].iloc[-1])
    ip_total, pa_total = by.IP.sum(), by.PA.sum()
    is_pitcher = (role_hint in ("SP", "RP")) or (role_hint is None and ip_total * 3 > pa_total)
    if is_pitcher:
        start_share = by.IPs.sum() / max(by.IPs.sum() + by.IPr.sum(), 1)
        role = role_hint or ("SP" if start_share >= 0.5 else "RP")
    else:
        role = "H"
    age_now = float(by.loc[season, "age"]) if season in by.index else float(by["age"].iloc[-1]) + 1

    weights = C.PROJ_WEIGHTS_PIT if is_pitcher else C.PROJ_WEIGHTS_HIT
    team_games_cur = _team_games_before(season, trade_date)
    detail = {"seasons": {}}
    num = den = pt_num = pt_den = 0.0
    cur_pace = None
    for lag, w in enumerate(weights):
        yr = season - lag
        if yr not in by.index:
            continue
        r = by.loc[yr]
        games = team_games_cur if yr == season else C.GAMES_PER_SEASON
        if is_pitcher:
            pt = float(r.IP)
            war = float(r.WAR_pit)
            war_fip = None
            if use_fip and pt > 0:
                comp = pitcher_season_components(mlbam_id, yr,
                                                 trade_date if yr == season else None)
                if comp and comp["IP"] > 0:
                    f = fip(comp, yr)
                    ra9 = 9 * comp["R"] / comp["IP"]
                    # FIP is on the ERA scale; runs allowed run ~8% higher than ER.
                    gap_runs = (ra9 - 1.08 * f) * comp["IP"] / 9.0
                    war_fip = war + gap_runs / C.RUNS_PER_WIN
                    detail["seasons"][yr] = {"IP": round(comp["IP"], 1),
                                             "ERA": round(9 * comp["ER"] / comp["IP"], 2),
                                             "FIP": round(f, 2),
                                             "K%": round(comp["SO"] / max(comp["BF"], 1), 3),
                                             "BB%": round(comp["BB"] / max(comp["BF"], 1), 3)}
            war_used = war if war_fip is None else (1 - C.FIP_BLEND) * war + C.FIP_BLEND * war_fip
            detail["seasons"].setdefault(yr, {})
            detail["seasons"][yr].update({"bWAR": round(war, 2),
                                          "WAR_used": round(war_used, 2)})
        else:
            pt = float(r.PA)
            war_bat = float(r.WAR_bat)
            war_used = war_bat
            detail["seasons"][yr] = {"PA": int(pt), "bWAR": round(war_bat, 2)}
            if use_xwoba and yr >= 2015 and pt >= 30:
                try:
                    from .statcast import season_xwoba
                    sc = season_xwoba(mlbam_id, yr, trade_date if yr == season else None)
                except Exception:          # network or parsing problems: skip the blend
                    sc = None
                if sc and sc.get("PA", 0) >= 30 and sc.get("xwOBA") == sc.get("xwOBA"):
                    adj_runs = (sc["xwOBA"] - sc["wOBA"]) * pt / C.WOBA_SCALE
                    war_x = war_bat + adj_runs / C.RUNS_PER_WIN
                    war_used = (1 - C.XWOBA_BLEND) * war_bat + C.XWOBA_BLEND * war_x
                    detail["seasons"][yr].update({"wOBA": sc["wOBA"], "xwOBA": sc["xwOBA"],
                                                  "WAR_used": round(war_used, 2)})
        num += w * war_used
        den += w * pt
        # Availability: ignore partial seasons that reflect minor-league time rather than
        # injury (young players with < 25% of a full season), unless it is the only season.
        full_unit = (C.FULL_SEASON_IP_SP if role == "SP" else C.FULL_SEASON_IP_RP) \
            if is_pitcher else (C.FULL_SEASON_PA_C if catcher else C.FULL_SEASON_PA)
        pace = pt * C.GAMES_PER_SEASON / games
        if yr == season:
            cur_pace = pace
        partial_minors = (float(r.age) < 27) and (pace < 0.25 * full_unit) and yr != season
        detail["seasons"][yr]["pace_per_162"] = round(pace, 1)
        if not partial_minors:
            pt_num += w * pace
            pt_den += w

    if role == "H":
        full_pt = C.FULL_SEASON_PA_C if catcher else C.FULL_SEASON_PA
        prior_rate, reg, unit = C.PRIOR_RATE_HIT / 600, C.REGRESS_PA, 600
    elif role == "SP":
        full_pt, prior_rate, reg, unit = C.FULL_SEASON_IP_SP, C.PRIOR_RATE_SP / 180, C.REGRESS_IP_SP, 180
    else:
        full_pt, prior_rate, reg, unit = C.FULL_SEASON_IP_RP, C.PRIOR_RATE_RP / 65, C.REGRESS_IP_RP, 65
    rate_per_pt = (num + reg * prior_rate) / (den + reg)
    exp_pt = pt_num / pt_den if pt_den else 0.0
    # Young players whose earlier seasons were partly spent in the minors: use the
    # current-season pace (the role they hold at the trade) if it is higher.
    if age_now <= 27 and cur_pace is not None:
        exp_pt = max(exp_pt, cur_pace)
    exp_pt = float(np.clip(exp_pt, 0, full_pt * 1.15))
    availability = exp_pt / full_pt if full_pt else 0
    rate_full = rate_per_pt * full_pt
    detail.update({"rate_per_unit": round(rate_per_pt * unit, 2), "unit": unit,
                   "weighted_pt": round(den, 1), "regression_pt": reg})
    return Projection(mlbam_id=int(mlbam_id), name=name, role=role, age=age_now,
                      rate_full=float(rate_full), exp_pt_per_season=exp_pt, full_pt=full_pt,
                      availability=float(availability),
                      war_per_season=float(rate_full * availability), detail=detail)


def aging_delta(age_in_season: float, role: str = "H") -> float:
    """Change in full-season WAR when moving from age a to a+1 (scaled for relievers)."""
    lo, hi = C.AGE_PRIME
    scale = C.AGING_RP_SCALE if role == "RP" else 1.0
    if age_in_season < lo:
        return C.AGING_YOUNG * scale
    if age_in_season >= hi:
        return -C.AGING_OLD * scale
    return 0.0


def future_war_path(proj: Projection, season: int, through: int) -> dict[int, float]:
    """Expected WAR for each future season (season+1 .. through), with aging."""
    out = {}
    war = proj.war_per_season
    age = proj.age
    for yr in range(season + 1, through + 1):
        war = war + aging_delta(age, proj.role) * proj.availability
        age += 1
        out[yr] = max(war, -0.5)
    return out
