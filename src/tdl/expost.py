"""Realized (ex post) value of each side of a trade.

Used for the historical backtest and for the clearly separated 2026 retrospective.
Nothing in this module feeds the ex ante evaluation.

Definitions
-----------
* Realized WAR for the receiving club: the player's WAR *with that club* from the trade
  until the end of team control (MLB players: ``control_through``; prospects: through
  ``horizon_end``). Trade-season WAR counts only the post-trade stint.
* Realized surplus ($M): realized WAR x $/WAR(season) - salary paid by the club
  (Baseball-Reference salaries; league-minimum when missing; trade-season salary
  prorated by the share of the season remaining).
* Talent transferred: the player's WAR for *any* club from the trade season through
  ``horizon_end`` - a proxy for how good the player became, regardless of who benefited.
* Side net = realized surplus of assets received - realized surplus the traded-away
  assets produced for the other club (the usual "who won the trade" proxy; the true
  counterfactual - what those assets would have produced had they stayed - is unknown).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C
from . import playoff_sim
from .war import career_war_after, post_trade_value

LAST_SEASON = 2026


def season_frac_remaining(date: str) -> float:
    season = int(date[:4])
    g = playoff_sim.season_games(season)
    n_total = len(g)
    n_rem = int((g.date >= date).sum())
    return n_rem / n_total if n_total else 0.35


def realized_asset(row: pd.Series, date: str, horizon_end: int = LAST_SEASON) -> dict:
    season = int(date[:4])
    out = {"player": row["player"], "to_team": row["to_team"], "from_team": row["from_team"],
           "kind": row["valuation"], "real_war": 0.0, "real_salary": 0.0,
           "real_surplus": 0.0, "talent_war": 0.0, "seasons_with_club": 0}
    if row["valuation"] in ("fixed", "cash") or pd.isna(row.get("mlbam_id")):
        v = float(row.get("fixed_value_M") or 0.0) if row["valuation"] == "cash" else 0.0
        out["real_surplus"] = v
        return out
    pid = int(row["mlbam_id"])
    if row["valuation"] == "mlb" and not pd.isna(row.get("control_through")):
        through = min(int(row["control_through"]), horizon_end)
    else:
        through = horizon_end
    frac = season_frac_remaining(date)
    pv = post_trade_value(pid, season, row["to_team"], through, C.DOLLARS_PER_WAR,
                          C.MIN_SALARY, frac_remaining=frac)
    share = row.get("salary_share")
    share = 1.0 if (share is None or pd.isna(share)) else float(share)
    out.update({"real_war": pv["WAR"], "real_salary": pv["salary"],
                "real_surplus": pv["value"] + (1 - share) * pv["first_season_salary"],
                "seasons_with_club": pv["seasons"], "by_season": pv["by_season"],
                "talent_war": career_war_after(pid, season, horizon_end)})
    return out


def realized_trades(assets: pd.DataFrame, trades: pd.DataFrame,
                    horizon_end: int = LAST_SEASON) -> tuple[pd.DataFrame, pd.DataFrame]:
    rows = []
    for _, a in assets.iterrows():
        t = trades.loc[a["trade_id"]]
        r = realized_asset(a, str(t["date_announced"]), horizon_end)
        r["trade_id"] = a["trade_id"]
        rows.append(r)
    ra = pd.DataFrame(rows)
    sides = []
    for tid, t in trades.iterrows():
        v = ra[ra.trade_id == tid]
        for team in sorted(set(v.to_team) | set(v.from_team)):
            recv, give = v[v.to_team == team], v[v.from_team == team]
            role = (t["acquirer_role"] if team == t["acquirer"] else
                    t["provider_role"] if team == t["provider"] else "other")
            sides.append({"trade_id": tid, "team": team, "role": role,
                          "real_war_in": recv.real_war.sum(),
                          "real_war_out": give.real_war.sum(),
                          "real_surplus_in": recv.real_surplus.sum(),
                          "real_surplus_out": give.real_surplus.sum(),
                          "real_net": recv.real_surplus.sum() - give.real_surplus.sum(),
                          "talent_in": recv.talent_war.sum(),
                          "talent_out": give.talent_war.sum(),
                          "horizon_years": horizon_end - int(str(t["date_announced"])[:4])})
    return ra, pd.DataFrame(sides)


def playoff_margin(season: int, team_abbr: str) -> dict:
    """Final-standings outcome: made playoffs? games above/below the last playoff spot."""
    from .evaluate import TEAM_IDS
    st = playoff_sim.standings_on(season, f"{season}-12-31")
    n_div, n_wc = playoff_spots = playoff_sim.playoff_spots(season)
    tid = TEAM_IDS[team_abbr]
    lg = st.loc[tid, "league_id"]
    L = st[st.league_id == lg].copy()
    L["pct"] = L.W / (L.W + L.L)
    div_winners = L.loc[L.groupby("division_id")["pct"].idxmax()]
    rest = L.drop(div_winners.index).sort_values("pct", ascending=False)
    in_ids = set(div_winners.index) | set(rest.index[:n_wc])
    cutoff_in = rest.iloc[n_wc - 1] if len(rest) >= n_wc else None
    first_out = rest.iloc[n_wc] if len(rest) > n_wc else None
    made = tid in in_ids
    team = L.loc[tid]
    if made:
        ref = first_out
        margin = ((team.W - ref.W) + (ref.L - team.L)) / 2 if ref is not None else np.nan
    else:
        ref = cutoff_in
        margin = -((ref.W - team.W) + (team.L - ref.L)) / 2 if ref is not None else np.nan
    return {"made_playoffs": bool(made), "games_margin": float(margin),
            "final_W": int(team.W), "final_L": int(team.L)}
