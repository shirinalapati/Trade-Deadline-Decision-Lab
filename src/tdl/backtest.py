"""Backtest: does the ex ante framework line up with what later happened?

The historical sample (25 deadline trades, 2014-2023) is small and hand-picked to cover
different trade types, so this is a structured retrospective, not a validated forecasting
model. We report:

* Rank agreement (Spearman) between ex ante and ex post net value for acquiring clubs.
* Sign agreement: share of trades where the ex ante favourite also came out ahead.
* Bias: mean (ex post - ex ante) for buyers vs sellers, and for prospect-heavy returns.
* Calibration of prospect tiers: realized surplus per prospect vs tier assumptions, with
  leave-one-trade-out estimates to show how unstable such a calibration is.
* Sensitivity: how the 2026 verdicts change when key assumptions move.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def rank_agreement(ex_ante: pd.Series, ex_post: pd.Series) -> dict:
    df = pd.concat([ex_ante.rename("a"), ex_post.rename("p")], axis=1).dropna()
    rho, p = stats.spearmanr(df.a, df.p)
    sign = float((np.sign(df.a) == np.sign(df.p)).mean())
    # bootstrap CI for Spearman rho
    rng = np.random.default_rng(11)
    boots = []
    for _ in range(2000):
        s = df.sample(len(df), replace=True, random_state=int(rng.integers(1e9)))
        if s.a.nunique() > 1 and s.p.nunique() > 1:
            boots.append(stats.spearmanr(s.a, s.p)[0])
    lo, hi = np.percentile(boots, [5, 95]) if boots else (np.nan, np.nan)
    return {"n": int(len(df)), "spearman": float(rho), "p_value": float(p),
            "rho_90ci_low": float(lo), "rho_90ci_high": float(hi), "sign_agreement": sign}


def loo_rank_agreement(ex_ante: pd.Series, ex_post: pd.Series) -> pd.DataFrame:
    """Spearman rho recomputed leaving out one trade at a time (influence check)."""
    df = pd.concat([ex_ante.rename("a"), ex_post.rename("p")], axis=1).dropna()
    rows = []
    for idx in df.index:
        d = df.drop(idx)
        rows.append({"left_out": idx, "spearman": stats.spearmanr(d.a, d.p)[0]})
    return pd.DataFrame(rows)


def tier_calibration(prospects: pd.DataFrame) -> pd.DataFrame:
    """Realized surplus by tier vs assumed central value, with leave-one-trade-out ratios.

    ``prospects`` needs columns: trade_id, tier, assumed_central, real_surplus,
    horizon_years (seasons observed after the trade).
    """
    rows = []
    for tier, g in prospects.groupby("tier"):
        ratio = g.real_surplus.sum() / max(g.assumed_central.sum(), 1e-9)
        loo = []
        for tid in g.trade_id.unique():
            h = g[g.trade_id != tid]
            if len(h):
                loo.append(h.real_surplus.sum() / max(h.assumed_central.sum(), 1e-9))
        rows.append({"tier": tier, "n_prospects": int(len(g)),
                     "n_trades": int(g.trade_id.nunique()),
                     "mean_assumed": float(g.assumed_central.mean()),
                     "mean_realized": float(g.real_surplus.mean()),
                     "median_realized": float(g.real_surplus.median()),
                     "share_positive": float((g.real_surplus > 1).mean()),
                     "realized_to_assumed": float(ratio),
                     "loo_ratio_min": float(min(loo)) if loo else np.nan,
                     "loo_ratio_max": float(max(loo)) if loo else np.nan,
                     "mean_horizon_yrs": float(g.horizon_years.mean())})
    return pd.DataFrame(rows)
