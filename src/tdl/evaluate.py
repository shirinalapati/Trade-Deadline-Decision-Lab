"""Ex ante evaluation of each side of a trade, using information available at the time.

For every trade side we report three things, deliberately kept separate:

1. Market surplus - expected surplus value ($M) of assets received minus assets given,
   with favourable / central / unfavourable scenarios for that side.
2. Contending context - the club's simulated playoff probability on the trade date, the
   leverage of a win (change in playoff probability per win), and the expected change in
   playoff probability from the rest-of-season WAR moved by the trade.
3. Break-even value of a playoff berth - the dollar value a club would need to place on a
   postseason berth for the trade to break even, i.e. -net surplus / delta playoff prob.
   Comparing this with plausible values is more honest than asserting one number for
   "what a playoff spot is worth".
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from . import config as C
from . import playoff_sim
from .projection import project_player
from .valuation import (MLBValue, load_tiers, mlb_value, prospect_tier, prospect_value)

TEAM_IDS = {"LAA": 108, "ARI": 109, "AZ": 109, "BAL": 110, "BOS": 111, "CHC": 112,
            "CIN": 113, "CLE": 114, "COL": 115, "DET": 116, "HOU": 117, "KC": 118,
            "LAD": 119, "WSH": 120, "NYM": 121, "OAK": 133, "ATH": 133, "PIT": 134,
            "SD": 135, "SEA": 136, "SF": 137, "STL": 138, "TB": 139, "TEX": 140,
            "TOR": 141, "MIN": 142, "PHI": 143, "ATL": 144, "CWS": 145, "MIA": 146,
            "NYY": 147, "MIL": 158}

RATE_BAND = 0.30          # +/- share applied to MLB projections in side scenarios


def _parse_map(s) -> dict:
    out = {}
    if s is None or (isinstance(s, float) and np.isnan(s)) or str(s).strip() == "":
        return out
    for part in str(s).split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            try:
                out[int(k)] = float(v)
            except ValueError:
                out[int(k)] = v.strip()
    return out


def remaining_games(season: int, date: str, team: str) -> int:
    g = playoff_sim.season_games(season)
    tid = TEAM_IDS[team]
    rem = g[(g.date >= date) & ((g.home_id == tid) | (g.away_id == tid))]
    return int(len(rem))


# --------------------------------------------------------------------------------------
# Asset valuation
# --------------------------------------------------------------------------------------
def value_asset(row: pd.Series, season: int, date: str, tiers: pd.DataFrame,
                rate_band: float = RATE_BAND, dpw_mult: float = 1.0) -> dict:
    """Value components of one asset to its *receiving* club.

    For every asset: ``low``/``central``/``high`` total surplus ($M). For MLB players the
    rest-of-season (ROS) and future components are kept separately (``ros_war``,
    ``ros_salary``, ``fut_low``/``fut_central``/``fut_high``) so contending context can
    be applied to ROS wins only. For prospects, cash and fixed items the ``fut_*`` fields
    equal the totals and ROS fields are zero.
    """
    kind = row["valuation"]
    out = {"player": row["player"], "kind": kind, "to_team": row["to_team"],
           "from_team": row["from_team"], "ros_war": 0.0, "ros_salary": 0.0,
           "ros_war_low": 0.0, "ros_war_high": 0.0}
    if kind == "prospect":
        is_p = bool(int(row["is_pitcher"]))
        org = row.get("org_rank_old")
        if pd.isna(org):
            org = row.get("org_rank_new")
        tier = prospect_tier(row.get("top100_rank"), org)
        for sc in ("low", "central", "high"):
            out[sc] = prospect_value(tier, is_p, season, sc, tiers) * dpw_mult
            out[f"fut_{sc}"] = out[sc]
        out.update({"tier": tier, "total_war": np.nan})
        return out
    if kind in ("fixed", "cash"):
        v = float(row.get("fixed_value_M") or 0.0)
        lo, hi = (0.0, 2 * v) if kind == "fixed" else (v, v)
        out.update({"low": lo, "central": v, "high": hi, "fut_low": lo, "fut_central": v,
                    "fut_high": hi, "tier": kind, "total_war": np.nan})
        return out
    # MLB player
    pos = str(row.get("pos_group", ""))
    proj = project_player(int(row["mlbam_id"]), season, date, row["from_team"],
                          catcher=bool(int(row.get("catcher", 0) or 0)),
                          role_hint=pos if pos in ("SP", "RP") else None)
    if proj is None:
        out.update({"low": 0.0, "central": 0.0, "high": 0.0, "fut_low": 0.0,
                    "fut_central": 0.0, "fut_high": 0.0, "tier": "mlb-noproj",
                    "total_war": 0.0})
        return out
    games_left = remaining_games(season, date, row["to_team"])
    share = row.get("salary_share")
    share = 1.0 if pd.isna(share) else float(share)
    sal_col = "salary_2026_M" if "salary_2026_M" in row.index else "salary_M"
    sal = float(row.get(sal_col))
    vals = {}
    for sc, mult in (("low", 1 - rate_band), ("central", 1.0), ("high", 1 + rate_band)):
        vals[sc] = mlb_value(
            proj, season, games_left, int(row["control_through"]), sal * share,
            future_salaries=_parse_map(row.get("future_salaries")),
            future_status={k: str(v) for k, v in _parse_map(row.get("future_status")).items()},
            games_missed_ros=int(row.get("games_missed_ros") or 0), rate_mult=mult,
            dpw_mult=dpw_mult)
    c = vals["central"]
    out.update({"low": vals["low"].total_surplus, "central": c.total_surplus,
                "high": vals["high"].total_surplus,
                "fut_low": vals["low"].future_surplus, "fut_central": c.future_surplus,
                "fut_high": vals["high"].future_surplus,
                "tier": f"mlb-{proj.role}", "ros_war": c.ros_war,
                "ros_war_low": vals["low"].ros_war, "ros_war_high": vals["high"].ros_war,
                "ros_salary": c.ros_salary, "ros_surplus": c.ros_surplus,
                "total_war": c.total_war, "future_war": c.future_war,
                "proj_rate_full": proj.rate_full, "proj_war_season": proj.war_per_season,
                "availability": proj.availability, "age": proj.age,
                "games_left": games_left})
    return out


def value_assets(assets: pd.DataFrame, trades: pd.DataFrame, **kw) -> pd.DataFrame:
    tiers = load_tiers()
    rows = []
    for _, a in assets.iterrows():
        t = trades.loc[a["trade_id"]]
        season = int(str(t["date_announced"])[:4])
        v = value_asset(a, season, str(t["date_announced"]), tiers, **kw)
        v["trade_id"] = a["trade_id"]
        rows.append(v)
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------------------
# Trade sides
# --------------------------------------------------------------------------------------
def _side_components(recv: pd.DataFrame, give: pd.DataFrame, sc_in: str, sc_out: str):
    """Return (A, ros_delta): context value = A + ros_delta * leverage * V."""
    ros_col = {"low": "ros_war_low", "central": "ros_war", "high": "ros_war_high"}
    a_in = (recv[f"fut_{sc_in}"] - recv["ros_salary"]).sum()
    a_out = (give[f"fut_{sc_out}"] - give["ros_salary"]).sum()
    ros_in = recv[ros_col[sc_in]].sum()
    ros_out = give[ros_col[sc_out]].sum()
    return float(a_in - a_out), float(ros_in - ros_out)


def evaluate_trades(assets: pd.DataFrame, trades: pd.DataFrame,
                    valued: pd.DataFrame | None = None, n_sim: int = 10000,
                    berth_values: dict | None = None,
                    lev_override: dict | None = None) -> pd.DataFrame:
    """One row per club per trade with market and context-adjusted net values ($M)."""
    valued = value_assets(assets, trades) if valued is None else valued
    berth = berth_values or C.PLAYOFF_BERTH_VALUE
    out = []
    lev_cache: dict = {}
    for tid, t in trades.iterrows():
        season = int(str(t["date_announced"])[:4])
        date = str(t["date_announced"])
        v = valued[valued.trade_id == tid]
        teams = sorted(set(v.to_team) | set(v.from_team))
        for team in teams:
            recv = v[v.to_team == team]
            give = v[v.from_team == team]
            key = (season, date, team)
            if lev_override and team in lev_override:
                lev_cache[key] = lev_override[team]
            if key not in lev_cache:
                lev_cache[key] = playoff_sim.win_leverage(season, date, TEAM_IDS[team],
                                                          wins=1.0, n=n_sim)
            lev = lev_cache[key]
            L = lev["dP_per_win"]
            role = (t["acquirer_role"] if team == t["acquirer"] else
                    t["provider_role"] if team == t["provider"] else "other")
            # forgone qualifying-offer compensation for the club trading away a rental
            qo = {sc: 0.0 for sc in ("low", "central", "high")}
            if team == t["provider"]:
                for sc in qo:
                    val = t.get(f"qo_alt_{sc}", 0.0)
                    qo[sc] = 0.0 if pd.isna(val) else float(val)
            # market view: every win valued at the market price
            mkt = {"central": recv.central.sum() - give.central.sum() - qo["central"],
                   "favorable": recv.high.sum() - give.low.sum() - qo["low"],
                   "unfavorable": recv.low.sum() - give.high.sum() - qo["high"]}
            # context view: ROS wins valued by this club's playoff leverage
            A_c, d_ros = _side_components(recv, give, "central", "central")
            A_f, d_ros_f = _side_components(recv, give, "high", "low")
            A_u, d_ros_u = _side_components(recv, give, "low", "high")
            A_c -= qo["central"]; A_f -= qo["low"]; A_u -= qo["high"]
            V_fav = berth["high"] if d_ros_f * L > 0 else berth["low"]
            V_unf = berth["low"] if d_ros_u * L > 0 else berth["high"]
            ctx = {"central": A_c + d_ros * L * berth["central"],
                   "favorable": A_f + d_ros_f * L * V_fav,
                   "unfavorable": A_u + d_ros_u * L * V_unf}
            dP = d_ros * L
            be = -A_c / dP if abs(dP) > 1e-4 else np.nan
            out.append({"trade_id": tid, "team": team, "role": role,
                        "headline": t["headline_asset"], "date": date,
                        "W": lev["W"], "L": lev["L"], "p_playoffs": lev["p_playoffs"],
                        "p_division": lev["p_division"], "dP_per_win": L,
                        "ros_war_in": float(recv.ros_war.sum()),
                        "ros_war_out": float(give.ros_war.sum()),
                        "dP_playoffs": dP,
                        "surplus_in": float(recv.central.sum()),
                        "surplus_out": float(give.central.sum()),
                        "qo_forgone": qo["central"],
                        "market_net": mkt["central"], "market_fav": mkt["favorable"],
                        "market_unfav": mkt["unfavorable"],
                        "context_net": ctx["central"], "context_fav": ctx["favorable"],
                        "context_unfav": ctx["unfavorable"],
                        "nonros_net": A_c,
                        "breakeven_berth_value": be,
                        "assets_in": "; ".join(recv.player),
                        "assets_out": "; ".join(give.player)})
    return pd.DataFrame(out)
