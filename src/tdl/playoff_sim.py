"""Monte Carlo playoff odds on any date, using only information available that day.

Archived FanGraphs/BP playoff odds are not freely downloadable for every historical
trade date, so this module rebuilds a simple, transparent version:

* Team strength = Pythagorean win% from runs scored/allowed to date, regressed toward
  .500 by ``config.REGRESS_GAMES`` games (run differential is more predictive of future
  results than W-L record).
* Remaining games are the club's actual remaining regular-season schedule (opponents and
  home/away were fixed before the season; postponement dates are the only look-ahead).
* Each game is simulated with log5 plus a home-field edge.
* Playoff format by season: 2012-2019 and 2021 - three division winners + two wild cards
  per league; 2022 onward - three division winners + three wild cards per league.
  Ties for the last spot are broken at random (no game 163 modelling).

``win_leverage`` reports how much a team's playoff probability rises per additional win
of true talent over the remaining schedule - the "marginal value of a win" used to put
contending context on rest-of-season WAR.

This is a labelled simplification: it has no preseason priors, no roster/injury
information, and no projection system behind team strength.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
import pandas as pd

from . import config as C
from . import fetch


@lru_cache(maxsize=None)
def season_games(season: int) -> pd.DataFrame:
    """One row per regular-season game actually played (final), with scores."""
    js = fetch.schedule(season, "R")
    rows = []
    for d in js.get("dates", []):
        for g in d.get("games", []):
            if g.get("gameType") != "R":
                continue
            state = g.get("status", {}).get("abstractGameState")
            detailed = g.get("status", {}).get("detailedState", "")
            if state != "Final" or "Postponed" in detailed or "Cancelled" in detailed:
                continue
            a, h = g["teams"]["away"], g["teams"]["home"]
            if "score" not in a or "score" not in h:
                continue
            rows.append({
                "game_pk": g["gamePk"], "date": g.get("officialDate", d["date"]),
                "away_id": a["team"]["id"], "home_id": h["team"]["id"],
                "away": a["team"].get("abbreviation", str(a["team"]["id"])),
                "home": h["team"].get("abbreviation", str(h["team"]["id"])),
                "away_score": a["score"], "home_score": h["score"],
                "double_header": g.get("doubleHeader", "N"),
                "game_number": g.get("gameNumber", 1),
            })
    df = pd.DataFrame(rows).drop_duplicates("game_pk")
    return df.sort_values(["date", "game_pk"]).reset_index(drop=True)


@lru_cache(maxsize=None)
def team_meta(season: int) -> pd.DataFrame:
    js = fetch.teams(season)
    rows = []
    for t in js["teams"]:
        if t.get("sport", {}).get("id") != 1:
            continue
        rows.append({"team_id": t["id"], "abbr": t.get("abbreviation"),
                     "league_id": t["league"]["id"], "division_id": t["division"]["id"],
                     "name": t.get("teamName")})
    return pd.DataFrame(rows).set_index("team_id")


def playoff_spots(season: int) -> tuple[int, int]:
    """(division winners, wild cards) per league."""
    if season >= 2022:
        return 3, 3
    if season >= 2012:
        return 3, 2
    return 3, 1


def standings_on(season: int, date: str) -> pd.DataFrame:
    """Standings using games completed *before* ``date`` (i.e., entering that day)."""
    g = season_games(season)
    done = g[g.date < date]
    meta = team_meta(season)
    rec = {tid: {"W": 0, "L": 0, "RS": 0, "RA": 0} for tid in meta.index}
    for r in done.itertuples(index=False):
        h, a = r.home_id, r.away_id
        if h not in rec or a not in rec:
            continue
        rec[h]["RS"] += r.home_score; rec[h]["RA"] += r.away_score
        rec[a]["RS"] += r.away_score; rec[a]["RA"] += r.home_score
        if r.home_score > r.away_score:
            rec[h]["W"] += 1; rec[a]["L"] += 1
        else:
            rec[a]["W"] += 1; rec[h]["L"] += 1
    df = pd.DataFrame.from_dict(rec, orient="index")
    df = df.join(meta)
    df["G"] = df.W + df.L
    return df


def strength(df: pd.DataFrame) -> pd.Series:
    rs, ra = df.RS.clip(lower=1), df.RA.clip(lower=1)
    pyth = rs ** C.PYTHAG_EXP / (rs ** C.PYTHAG_EXP + ra ** C.PYTHAG_EXP)
    return (pyth * df.G + 0.5 * C.REGRESS_GAMES) / (df.G + C.REGRESS_GAMES)


@dataclass
class SimResult:
    date: str
    table: pd.DataFrame       # per team: W, L, RS, RA, strength, p_playoffs, p_division


def simulate(season: int, date: str, n: int = C.SIM_N, seed: int = C.SIM_SEED,
             boost: dict[int, float] | None = None,
             shift: dict[int, float] | None = None) -> SimResult:
    """Simulate the rest of the season from ``date``.

    ``boost`` maps team_id -> extra true-talent wins spread evenly across that team's
    remaining games (used for leverage calculations).
    """
    rng = np.random.default_rng(seed)
    st = standings_on(season, date)
    s = strength(st)
    g = season_games(season)
    rem = g[g.date >= date]
    ids = list(st.index)
    pos = {tid: i for i, tid in enumerate(ids)}
    p = s.reindex(ids).to_numpy().copy()
    if shift:                       # change a club's true-talent win% (calibration)
        for tid, d in shift.items():
            p[pos[tid]] += d
    if boost:
        rem_counts = pd.concat([rem.home_id, rem.away_id]).value_counts()
        for tid, wins in boost.items():
            ng = rem_counts.get(tid, 0)
            if ng:
                p[pos[tid]] += wins / ng
    hi = rem.home_id.map(pos).to_numpy()
    ai = rem.away_id.map(pos).to_numpy()
    ph, pa_ = p[hi], p[ai]
    log5 = (ph - ph * pa_) / (ph + pa_ - 2 * ph * pa_)
    prob_home = np.clip(log5 + C.HOME_EDGE, 0.02, 0.98)
    draws = rng.random((n, len(rem))) < prob_home          # True = home win
    wins = np.tile(st.W.reindex(ids).to_numpy(), (n, 1)).astype(float)
    for j in range(len(rem)):
        wins[draws[:, j], hi[j]] += 1
        wins[~draws[:, j], ai[j]] += 1
    wins += rng.random(wins.shape) * 1e-3                  # random tie-breaks

    n_div, n_wc = playoff_spots(season)
    league = st.league_id.reindex(ids).to_numpy()
    division = st.division_id.reindex(ids).to_numpy()
    made = np.zeros_like(wins, dtype=bool)
    divwin = np.zeros_like(wins, dtype=bool)
    for lg in np.unique(league):
        lg_idx = np.where(league == lg)[0]
        winners = []
        for dv in np.unique(division[lg_idx]):
            d_idx = lg_idx[division[lg_idx] == dv]
            best = d_idx[np.argmax(wins[:, d_idx], axis=1)]
            divwin[np.arange(n), best] = True
            winners.append(best)
        rest = wins[:, lg_idx].copy()
        is_div = divwin[:, lg_idx]
        rest[is_div] = -np.inf
        order = np.argsort(-rest, axis=1)[:, :n_wc]
        for k in range(n_wc):
            made[np.arange(n), lg_idx[order[:, k]]] = True
        made |= divwin
    tab = st.copy()
    tab["strength"] = s
    tab["p_playoffs"] = pd.Series(made.mean(axis=0), index=ids)
    tab["p_division"] = pd.Series(divwin.mean(axis=0), index=ids)
    tab["exp_final_W"] = pd.Series(np.floor(wins).mean(axis=0), index=ids)
    return SimResult(date=date, table=tab)


@lru_cache(maxsize=None)
def win_leverage(season: int, date: str, team_id: int, wins: float = 1.0,
                 n: int = C.SIM_N) -> dict:
    """Playoff probability with and without +``wins`` of rest-of-season talent."""
    base = simulate(season, date, n=n).table.loc[team_id]
    up = simulate(season, date, n=n, boost={team_id: wins}).table.loc[team_id]
    return {"p_playoffs": float(base.p_playoffs), "p_division": float(base.p_division),
            "dP_per_win": float((up.p_playoffs - base.p_playoffs) / wins),
            "W": int(base.W), "L": int(base.L), "RS": int(base.RS), "RA": int(base.RA),
            "strength": float(base.strength)}


def calibrated_win_leverage(season: int, date: str, team_id: int, target_p: float,
                            n: int = 6000, iters: int = 14) -> dict:
    """Leverage after shifting the club's true-talent win% so that its simulated playoff
    probability matches an external estimate (e.g., ZiPS on the trade date)."""
    lo, hi = -0.20, 0.20
    best = 0.0
    for _ in range(iters):
        mid = (lo + hi) / 2
        p = float(simulate(season, date, n=n, shift={team_id: mid}).table.loc[team_id, "p_playoffs"])
        best = mid
        if p < target_p:
            lo = mid
        else:
            hi = mid
    base = simulate(season, date, n=n, shift={team_id: best}).table.loc[team_id]
    up = simulate(season, date, n=n, shift={team_id: best}, boost={team_id: 1.0}).table.loc[team_id]
    return {"p_playoffs": float(base.p_playoffs), "p_division": float(base.p_division),
            "dP_per_win": float(up.p_playoffs - base.p_playoffs), "shift": best,
            "W": int(base.W), "L": int(base.L), "RS": int(base.RS), "RA": int(base.RA),
            "strength": float(base.strength) + best}
