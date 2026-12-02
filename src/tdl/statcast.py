"""Underlying (Statcast) indicators computed from Baseball Savant pitch-level data.

Only pitches thrown *before* the trade date are used, so the indicators are exactly
what a front office could have seen on deadline day (Savant's expected-stat model has
been revised over time; values may differ slightly from those displayed in 2026).
"""
from __future__ import annotations

import io

import numpy as np
import pandas as pd

from . import fetch
from .projection import SEASON_START

PA_EVENTS_NO_AB = {"walk", "intent_walk", "hit_by_pitch", "sac_fly", "sac_bunt",
                   "catcher_interf", "sac_fly_double_play", "sac_bunt_double_play"}


def load_pitches(player_id: int, player_type: str, season: int, trade_date: str
                 ) -> pd.DataFrame:
    end = (pd.Timestamp(trade_date) - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
    path = fetch.savant_statcast(player_id, player_type, season,
                                 SEASON_START.get(season, f"{season}-03-15"), end)
    raw = path.read_bytes()
    if not raw.strip():
        return pd.DataFrame()
    df = pd.read_csv(io.BytesIO(raw), low_memory=False)
    return df


def indicators(player_id: int, player_type: str, season: int, trade_date: str) -> dict:
    """wOBA, xwOBA, barrel/hard-hit/ground-ball/whiff/K/BB rates before the trade.

    For pitchers the figures are *allowed* (lower is better).
    """
    df = load_pitches(player_id, player_type, season, trade_date)
    if df.empty or "events" not in df:
        return {}
    pa = df[df["events"].notna() & (df["events"] != "")].copy()
    pa = pa[pa["woba_denom"].fillna(0) > 0] if "woba_denom" in pa else pa
    denom = pa["woba_denom"].fillna(0).sum()
    woba = pa["woba_value"].fillna(0).sum() / denom if denom else np.nan
    # xwOBA: batted balls use the speed/angle estimate; BB/HBP/K keep actual wOBA value
    est = pa["estimated_woba_using_speedangle"]
    is_bip = pa["type"].eq("X") if "type" in pa else est.notna()
    xw_num = np.where(is_bip & est.notna(), est, pa["woba_value"].fillna(0)).sum()
    xwoba = xw_num / denom if denom else np.nan
    bip = df[df["type"] == "X"]
    n_bip = len(bip)
    barrels = (bip.get("launch_speed_angle") == 6).sum() if "launch_speed_angle" in bip else np.nan
    hard = (bip["launch_speed"] >= 95).sum() if "launch_speed" in bip else np.nan
    gb = (bip["bb_type"] == "ground_ball").sum() if "bb_type" in bip else np.nan
    swings = df["description"].isin(["swinging_strike", "swinging_strike_blocked", "foul",
                                     "foul_tip", "hit_into_play", "foul_bunt",
                                     "missed_bunt"]).sum()
    whiffs = df["description"].isin(["swinging_strike", "swinging_strike_blocked",
                                     "foul_tip", "missed_bunt"]).sum()
    n_pa = len(pa)
    k = pa["events"].isin(["strikeout", "strikeout_double_play"]).sum()
    bb = pa["events"].isin(["walk", "intent_walk"]).sum()
    out = {"PA": int(n_pa), "wOBA": round(float(woba), 3), "xwOBA": round(float(xwoba), 3),
           "K%": round(k / n_pa, 3) if n_pa else np.nan,
           "BB%": round(bb / n_pa, 3) if n_pa else np.nan,
           "Barrel%": round(barrels / n_bip, 3) if n_bip else np.nan,
           "HardHit%": round(hard / n_bip, 3) if n_bip else np.nan,
           "GB%": round(gb / n_bip, 3) if n_bip else np.nan,
           "Whiff%": round(whiffs / swings, 3) if swings else np.nan,
           "pitches": int(len(df))}
    if player_type == "pitcher" and "release_speed" in df:
        ff = df[df["pitch_type"].isin(["FF", "SI"])]
        out["FB_velo"] = round(float(ff["release_speed"].mean()), 1) if len(ff) else np.nan
    return out


SEASON_END = {yr: f"{yr}-10-06" for yr in range(2015, 2027)}


def season_xwoba(player_id: int, season: int, trade_date: str | None = None) -> dict:
    """Batter wOBA / xwOBA for a full season, or up to the day before ``trade_date``."""
    if trade_date is None:
        end = SEASON_END.get(season, f"{season}-10-06")
        path = fetch.savant_statcast(player_id, "batter", season,
                                     SEASON_START.get(season, f"{season}-03-15"), end)
        raw = path.read_bytes()
        df = pd.read_csv(io.BytesIO(raw), low_memory=False) if raw.strip() else pd.DataFrame()
    else:
        df = load_pitches(player_id, "batter", season, trade_date)
    if df.empty or "events" not in df:
        return {}
    pa = df[df["events"].notna() & (df["woba_denom"].fillna(0) > 0)]
    denom = pa["woba_denom"].sum()
    if not denom:
        return {}
    est = pa["estimated_woba_using_speedangle"]
    is_bip = pa["type"].eq("X")
    xw = np.where(is_bip & est.notna(), est, pa["woba_value"].fillna(0)).sum() / denom
    return {"PA": int(len(pa)), "wOBA": float(pa["woba_value"].fillna(0).sum() / denom),
            "xwOBA": float(xw)}
