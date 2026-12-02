"""Historical analog matching for 2026 trades.

Each trade is described from the acquiring club's point of view by a small set of
decision-relevant features, all measured with information available at the trade date:

  control_yrs   seasons of control after the trade season for the headline player
  proj_war      headline player's projected full-season WAR (Marcel-style)
  age           headline player's age
  buyer_p       buyer's simulated playoff probability on the trade date
  seller_p      seller's simulated playoff probability on the trade date
  pkg_war       value of everything the buyer gave up, in WAR-equivalents
                (central surplus $M / that season's $ per WAR), log-scaled
  injured       headline player on the injured list at the trade (0/1)
  pos           position group (SP, RP, C, IF, OF) - categorical

Numeric features are standardized across the combined historical + 2026 pool and
compared with a weighted Euclidean distance; position mismatches add a fixed penalty.
Weights are judgment calls, documented here and varied in the sensitivity analysis.
Matches are a starting point - the report reviews each one qualitatively and notes where
the comparison breaks down.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C

FEATURE_WEIGHTS = {"control_yrs": 1.5, "proj_war": 1.0, "age": 0.5, "buyer_p": 1.0,
                   "seller_p": 0.5, "pkg_war": 1.0, "injured": 0.5}
POS_PENALTY = {("SP", "RP"): 0.6, ("C", "IF"): 0.6, ("C", "OF"): 0.8, ("IF", "OF"): 0.4}
PITCHER_HITTER_PENALTY = 1.5


def pos_penalty(a: str, b: str) -> float:
    if a == b:
        return 0.0
    pair = tuple(sorted((a, b)))
    if pair in POS_PENALTY:
        return POS_PENALTY[pair]
    if (a in ("SP", "RP")) != (b in ("SP", "RP")):
        return PITCHER_HITTER_PENALTY
    return 0.8


def build_features(trades: pd.DataFrame, assets: pd.DataFrame, valued: pd.DataFrame,
                   evals: pd.DataFrame) -> pd.DataFrame:
    """One row per trade (acquirer's perspective)."""
    rows = []
    for tid, t in trades.iterrows():
        season = int(str(t["date_announced"])[:4])
        a = assets[assets.trade_id == tid]
        v = valued[valued.trade_id == tid]
        head = a[a.player == t["headline_asset"]]
        if head.empty:
            continue
        h = head.iloc[0]
        hv = v[v.player == h["player"]].iloc[0]
        give = v[v.from_team == t["acquirer"]]
        pkg = float(give.central.clip(lower=0).sum()) / C.DOLLARS_PER_WAR[season]
        e = evals[evals.trade_id == tid]
        bp = e[e.team == t["acquirer"]].p_playoffs
        sp = e[e.team == t["provider"]].p_playoffs
        rows.append({
            "trade_id": tid, "season": season, "headline": t["headline_asset"],
            "acquirer": t["acquirer"], "provider": t["provider"],
            "pos": h["pos_group"], "control_yrs": int(h["control_through"]) - season,
            "proj_war": float(hv.get("proj_war_season", np.nan)),
            "age": float(hv.get("age", np.nan)),
            "buyer_p": float(bp.iloc[0]) if len(bp) else np.nan,
            "seller_p": float(sp.iloc[0]) if len(sp) else np.nan,
            "pkg_war": np.log1p(max(pkg, 0.0)),
            "pkg_war_raw": pkg,
            "injured": int(h.get("il_at_trade", 0) or 0),
        })
    return pd.DataFrame(rows).set_index("trade_id")


def distances(target: pd.DataFrame, pool: pd.DataFrame,
              weights: dict | None = None) -> pd.DataFrame:
    """Distance from every target trade to every pool trade (long format)."""
    w = weights or FEATURE_WEIGHTS
    allf = pd.concat([target, pool])
    num = list(w)
    mu, sd = allf[num].mean(), allf[num].std(ddof=0).replace(0, 1)
    zt = (target[num] - mu) / sd
    zp = (pool[num] - mu) / sd
    out = []
    for ti, tr in zt.iterrows():
        for pi, pr in zp.iterrows():
            diff = (tr - pr).fillna(0.0)
            d2 = sum(w[k] * diff[k] ** 2 for k in num)
            d2 += pos_penalty(target.loc[ti, "pos"], pool.loc[pi, "pos"]) ** 2
            contrib = {k: w[k] * diff[k] ** 2 for k in num}
            out.append({"target": ti, "analog": pi, "distance": float(np.sqrt(d2)),
                        "pos_target": target.loc[ti, "pos"], "pos_analog": pool.loc[pi, "pos"],
                        "largest_gap": max(contrib, key=contrib.get)})
    return pd.DataFrame(out).sort_values(["target", "distance"])


def top_analogs(target: pd.DataFrame, pool: pd.DataFrame, k: int = 5,
                weights: dict | None = None) -> pd.DataFrame:
    d = distances(target, pool, weights)
    return d.groupby("target").head(k).reset_index(drop=True)


def analog_stability(target: pd.DataFrame, pool: pd.DataFrame, k: int = 5,
                     n_draws: int = 200, seed: int = 7) -> pd.DataFrame:
    """How often each analog stays in the top-k when feature weights are perturbed
    (each weight multiplied by a random factor in [0.5, 1.5])."""
    rng = np.random.default_rng(seed)
    counts: dict = {}
    for _ in range(n_draws):
        w = {kk: vv * rng.uniform(0.5, 1.5) for kk, vv in FEATURE_WEIGHTS.items()}
        top = top_analogs(target, pool, k, w)
        for r in top.itertuples():
            counts[(r.target, r.analog)] = counts.get((r.target, r.analog), 0) + 1
    rows = [{"target": t, "analog": a, "share_in_top_k": c / n_draws}
            for (t, a), c in counts.items()]
    return pd.DataFrame(rows).sort_values(["target", "share_in_top_k"], ascending=[True, False])
