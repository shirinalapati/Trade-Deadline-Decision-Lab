"""Sensitivity analysis: which assumptions could reverse a verdict?

Each scenario changes one assumption, re-values every asset and re-scores every trade
side. The output records the context-adjusted net value for each side under each
scenario, so a reader can see whether a verdict survives plausible changes.
"""
from __future__ import annotations

import contextlib
from copy import deepcopy

import pandas as pd

from . import config as C
from . import evaluate as E
from . import valuation as V


@contextlib.contextmanager
def patched(**overrides):
    """Temporarily override config attributes (and the tier table scale)."""
    saved = {}
    for k, v in overrides.items():
        if k == "TIER_SCALE":
            continue
        saved[k] = deepcopy(getattr(C, k))
        setattr(C, k, v)
    scale = overrides.get("TIER_SCALE", 1.0)
    orig_load = V.load_tiers

    def scaled():
        t = orig_load()
        num = [c for c in t.columns if c.startswith(("hit_", "pit_"))]
        t[num] = t[num] * scale
        return t

    V.load_tiers = scaled
    E.load_tiers = scaled
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(C, k, v)
        V.load_tiers = orig_load
        E.load_tiers = orig_load


def scenarios() -> list[tuple[str, dict]]:
    dpw = C.DOLLARS_PER_WAR
    return [
        ("Base case", {}),
        ("Prospect values x0.5", {"TIER_SCALE": 0.5}),
        ("Prospect values x1.5", {"TIER_SCALE": 1.5}),
        ("$/WAR -20%", {"DOLLARS_PER_WAR": {k: v * 0.8 for k, v in dpw.items()}}),
        ("$/WAR +20%", {"DOLLARS_PER_WAR": {k: v * 1.2 for k, v in dpw.items()}}),
        ("Discount rate 0%", {"DISCOUNT_RATE": 0.0}),
        ("Discount rate 15%", {"DISCOUNT_RATE": 0.15}),
        ("Pitchers: ERA-based only", {"FIP_BLEND": 0.0}),
        ("Pitchers: FIP-based only", {"FIP_BLEND": 1.0}),
        ("Hitters: results only (no xwOBA)", {"XWOBA_BLEND": 0.0}),
        ("Hitters: xwOBA-based only", {"XWOBA_BLEND": 1.0}),
        ("Half regression to the mean", {"REGRESS_PA": C.REGRESS_PA / 2,
                                         "REGRESS_IP_SP": C.REGRESS_IP_SP / 2,
                                         "REGRESS_IP_RP": C.REGRESS_IP_RP / 2}),
        ("Double regression to the mean", {"REGRESS_PA": C.REGRESS_PA * 2,
                                           "REGRESS_IP_SP": C.REGRESS_IP_SP * 2,
                                           "REGRESS_IP_RP": C.REGRESS_IP_RP * 2}),
        ("Playoff berth worth $150M", {"PLAYOFF_BERTH_VALUE": {"low": 75.0, "central": 150.0,
                                                                "high": 300.0}}),
        ("Playoff berth worth $300M", {"PLAYOFF_BERTH_VALUE": {"low": 150.0, "central": 300.0,
                                                                "high": 600.0}}),
        ("Steeper aging after 30", {"AGING_OLD": 0.6}),
        ("No aging gains before 27", {"AGING_YOUNG": 0.0}),
    ]


def run(assets: pd.DataFrame, trades: pd.DataFrame, n_sim: int = 6000,
        asset_overrides: dict | None = None) -> pd.DataFrame:
    """Context-adjusted net value by trade side under each scenario (long format)."""
    rows = []
    for name, ov in scenarios():
        with patched(**ov):
            valued = E.value_assets(assets, trades)
            ev = E.evaluate_trades(assets, trades, valued, n_sim=n_sim,
                                   berth_values=C.PLAYOFF_BERTH_VALUE)
        for r in ev.itertuples():
            rows.append({"scenario": name, "trade_id": r.trade_id, "team": r.team,
                         "role": r.role, "market_net": r.market_net,
                         "context_net": r.context_net})
    return pd.DataFrame(rows)


def asset_specific(assets: pd.DataFrame, trades: pd.DataFrame, n_sim: int = 6000,
                   cases: list[tuple[str, str, dict]] | None = None) -> pd.DataFrame:
    """Scenarios that change one asset's inputs (e.g., injury timeline, salary)."""
    rows = []
    for name, player, changes in cases or []:
        a = assets.copy()
        m = a.player == player
        for col, val in changes.items():
            a.loc[m, col] = val
        valued = E.value_assets(a, trades)
        ev = E.evaluate_trades(a, trades, valued, n_sim=n_sim)
        for r in ev.itertuples():
            rows.append({"scenario": name, "trade_id": r.trade_id, "team": r.team,
                         "role": r.role, "market_net": r.market_net,
                         "context_net": r.context_net})
    return pd.DataFrame(rows)
