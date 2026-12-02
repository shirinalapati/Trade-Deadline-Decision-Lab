"""Baseball-Reference WAR helpers.

The WAR files contain one row per player-season-team stint, which lets us separate a
traded player's production *before* the trade (stint with the old club) from his
production *after* it (stint with the new club). Pre-trade stints are legitimately
"ex ante" information; post-trade stints are only used in retrospective sections.

Caveat: the files reflect Baseball-Reference's *current* WAR methodology. Historical
WAR values may differ slightly from what was published at the time of a trade, but the
underlying performance they summarize was observable then.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np
import pandas as pd

from .config import RAW
from .fetch import bref_war_files

# MLB Stats API team id -> Baseball-Reference team code
TEAM_ID_TO_BREF = {
    108: "LAA", 109: "ARI", 110: "BAL", 111: "BOS", 112: "CHC", 113: "CIN", 114: "CLE",
    115: "COL", 116: "DET", 117: "HOU", 118: "KCR", 119: "LAD", 120: "WSN", 121: "NYM",
    133: "OAK", 134: "PIT", 135: "SDP", 136: "SEA", 137: "SFG", 138: "STL", 139: "TBR",
    140: "TEX", 141: "TOR", 142: "MIN", 143: "PHI", 144: "ATL", 145: "CHW", 146: "MIA",
    147: "NYY", 158: "MIL",
}
# Common abbreviations used in the manual tables -> Baseball-Reference code
ABBR_TO_BREF = {
    "LAA": "LAA", "ARI": "ARI", "AZ": "ARI", "BAL": "BAL", "BOS": "BOS", "CHC": "CHC",
    "CIN": "CIN", "CLE": "CLE", "COL": "COL", "DET": "DET", "HOU": "HOU", "KC": "KCR",
    "KCR": "KCR", "LAD": "LAD", "WSH": "WSN", "WSN": "WSN", "NYM": "NYM", "OAK": "OAK",
    "ATH": "ATH", "PIT": "PIT", "SD": "SDP", "SDP": "SDP", "SEA": "SEA", "SF": "SFG",
    "SFG": "SFG", "STL": "STL", "TB": "TBR", "TBR": "TBR", "TEX": "TEX", "TOR": "TOR",
    "MIN": "MIN", "PHI": "PHI", "ATL": "ATL", "CWS": "CHW", "CHW": "CHW", "MIA": "MIA",
    "NYY": "NYY", "MIL": "MIL",
}


def bref_code(abbr: str, season: int) -> str:
    code = ABBR_TO_BREF[abbr]
    if code in ("OAK", "ATH"):
        return "ATH" if season >= 2025 else "OAK"
    return code


@lru_cache(maxsize=1)
def load_war() -> pd.DataFrame:
    """Combined batting + pitching WAR by player-season-stint."""
    files = bref_war_files()
    bat = pd.read_csv(files["war_daily_bat.txt"], low_memory=False,
                      na_values=["NULL"])
    pit = pd.read_csv(files["war_daily_pitch.txt"], low_memory=False,
                      na_values=["NULL"])
    key = ["mlb_ID", "player_ID", "year_ID", "team_ID", "stint_ID"]
    bat = bat[bat.year_ID >= 2008]
    pit = pit[pit.year_ID >= 2008]
    b = bat.groupby(key, dropna=False).agg(
        name=("name_common", "first"), age=("age", "first"), lg=("lg_ID", "first"),
        PA=("PA", "sum"), G_bat=("G", "sum"), WAR_bat=("WAR", "sum"),
        salary_bat=("salary", "max"), OPS_plus=("OPS_plus", "first"),
        is_pitcher_row=("pitcher", "first")).reset_index()
    p = pit.groupby(key, dropna=False).agg(
        name_p=("name_common", "first"), age_p=("age", "first"), lg_p=("lg_ID", "first"),
        G_pit=("G", "sum"), GS=("GS", "sum"), IPouts=("IPouts", "sum"),
        IPouts_start=("IPouts_start", "sum"), IPouts_relief=("IPouts_relief", "sum"),
        WAR_pit=("WAR", "sum"), salary_pit=("salary", "max"),
        ERA_plus=("ERA_plus", "first")).reset_index()
    df = b.merge(p, on=key, how="outer")
    df["name"] = df["name"].fillna(df["name_p"])
    df["age"] = df["age"].fillna(df["age_p"])
    df["lg"] = df["lg"].fillna(df["lg_p"])
    for c in ("PA", "G_bat", "WAR_bat", "G_pit", "GS", "IPouts", "IPouts_start",
              "IPouts_relief", "WAR_pit"):
        df[c] = df[c].fillna(0.0)
    df["salary"] = df[["salary_bat", "salary_pit"]].max(axis=1)
    df["IP"] = df["IPouts"] / 3.0
    df["WAR"] = df["WAR_bat"] + df["WAR_pit"]
    # Classify the row as a pitcher season if most of the value/usage is pitching.
    df["role"] = np.where(df["IPouts"] >= 3 * 10, "P", "H")
    df["G"] = df[["G_bat", "G_pit"]].max(axis=1)
    df = df.drop(columns=["name_p", "age_p", "lg_p", "salary_bat", "salary_pit"])
    df = df.rename(columns={"mlb_ID": "mlbam_id", "player_ID": "bref_id",
                            "year_ID": "season", "team_ID": "team", "stint_ID": "stint"})
    df["mlbam_id"] = df["mlbam_id"].astype("Int64")
    return df.sort_values(["mlbam_id", "season", "stint"]).reset_index(drop=True)


def player_rows(mlbam_id: int) -> pd.DataFrame:
    df = load_war()
    return df[df.mlbam_id == int(mlbam_id)].copy()


def season_totals(mlbam_id: int) -> pd.DataFrame:
    rows = player_rows(mlbam_id)
    if rows.empty:
        return rows
    agg = rows.groupby("season").agg(
        name=("name", "first"), age=("age", "first"), PA=("PA", "sum"), IP=("IP", "sum"),
        GS=("GS", "sum"), G=("G", "sum"), WAR=("WAR", "sum"), salary=("salary", "max"),
        IPouts_start=("IPouts_start", "sum"), IPouts_relief=("IPouts_relief", "sum"),
    ).reset_index()
    return agg


def pre_trade_rows(mlbam_id: int, season: int, from_team: str) -> pd.DataFrame:
    """All seasons before the trade season, plus trade-season stints up to and including
    the stint with the trading team (stints are chronological within a season)."""
    rows = player_rows(mlbam_id)
    if rows.empty:
        return rows
    code = bref_code(from_team, season)
    prior = rows[rows.season < season]
    cur = rows[rows.season == season].sort_values("stint")
    if not cur.empty and code in set(cur.team):
        last = cur[cur.team == code].stint.max()
        cur = cur[cur.stint <= last]
    else:
        cur = cur.iloc[0:0]
    return pd.concat([prior, cur])


def post_trade_value(mlbam_id: int, season: int, to_team: str, through: int,
                     dollars_per_war: dict, min_salary: dict,
                     frac_remaining: float = 0.35) -> dict:
    """Realized WAR and salary for ``to_team`` from the trade through ``through``.

    Trade season: only stints with ``to_team`` after the pre-trade stint. Later seasons:
    all rows with ``to_team``. Salaries come from Baseball-Reference's salary column; the
    trade-season salary is prorated by ``frac_remaining`` (share of the season's games
    left on the trade date).
    """
    rows = player_rows(mlbam_id)
    out = {"WAR": 0.0, "salary": 0.0, "value": 0.0, "seasons": 0, "by_season": {},
           "first_season_salary": 0.0}
    if rows.empty:
        return out
    for yr in range(season, through + 1):
        code = bref_code(to_team, yr)
        r = rows[(rows.season == yr) & (rows.team == code)]
        if yr == season:
            # only stints after the player joined (stint numbers increase over time)
            other = rows[(rows.season == yr) & (rows.team != code)]
            if not other.empty and not r.empty:
                r = r[r.stint > other.stint.min()]
        if r.empty:
            continue
        war = float(r.WAR.sum())
        sal = r.salary.max()
        if pd.isna(sal):
            sal = min_salary.get(yr, 0.75) * 1e6
        sal = float(sal) / 1e6
        if yr == season:
            sal *= frac_remaining      # share of the trade season left after the deal
            out["first_season_salary"] = sal
        out["WAR"] += war
        out["salary"] += sal
        out["value"] += war * dollars_per_war.get(yr, 9.0) - sal
        out["seasons"] += 1
        out["by_season"][yr] = round(war, 2)
    return out


def career_war_after(mlbam_id: int, season: int, through: int) -> float:
    """WAR for any team from the trade season through ``through`` (talent transferred)."""
    rows = player_rows(mlbam_id)
    if rows.empty:
        return 0.0
    return float(rows[(rows.season >= season) & (rows.season <= through)].WAR.sum())
