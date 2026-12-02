"""Static figures for the report (matplotlib, PNG + SVG).

Design rules follow a validated reference palette: thin marks, hairline solid grids,
emphasis (one accent hue, everything else gray) when one or two items are the point,
text in text inks (never the series color), selective direct labels, and a table twin
for every chart (the CSVs in results/tables).
"""
from __future__ import annotations

import logging

import matplotlib

matplotlib.use("Agg")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from . import config as C  # noqa: E402

# Reference palette (light mode) - validated with the six-checks validator
SURFACE = "#ffffff"
INK = "#191919"
INK_2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
ACCENT = "#257de0"       # categorical slot 1 (blue)
ACCENT_2 = "#f47230"     # categorical slot 2 (orange)
MUTED = "#b5b5b5"        # de-emphasis gray

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 10, "axes.edgecolor": AXIS, "axes.linewidth": 1.0,
    "axes.labelcolor": INK_2, "axes.titlecolor": INK, "axes.titlesize": 12,
    "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "xtick.color": INK_2, "ytick.color": INK_2, "xtick.labelsize": 9,
    "ytick.labelsize": 9, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "grid.linestyle": "-", "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "legend.frameon": False, "legend.fontsize": 9,
})


def _save(fig, name: str):
    for ext in ("png", "svg"):
        fig.savefig(C.FIGURES / f"{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def short_vs_long(buyers: pd.DataFrame, highlight: dict[str, str],
                  label_ids: set[str] | None = None, name: str = "fig1_short_vs_long"):
    """Scatter: rest-of-season WAR acquired (x) vs net long-term cost (y), per buyer.

    ``buyers`` columns: label, d_ros_war, long_term_cost, trade_id. ``highlight`` maps
    trade_id -> 'accent' | 'accent2'. Only highlighted trades and ``label_ids`` get
    direct labels (the CSV twin lists every trade). Guide lines show the implied price
    per rest-of-season win ($M per WAR).
    """
    label_ids = label_ids or set()
    fig, ax = plt.subplots(figsize=(8.4, 5.8))
    xmax = max(1.6, buyers.d_ros_war.max() * 1.15)
    ymin = min(-10, buyers.long_term_cost.min() * 1.15)
    ymax = max(10, buyers.long_term_cost.max() * 1.18)
    for price in (25, 50, 100):
        xs = np.linspace(0, xmax, 50)
        ax.plot(xs, price * xs, color=GRID, lw=1.0, zorder=1)
        x_end = min(xmax, ymax / price)
        y_end = price * x_end
        ax.text(x_end - 0.01 * xmax, y_end - 0.035 * (ymax - ymin), f"${price}M per ROS win",
                color=INK_2, fontsize=7.5, ha="right", va="top")
    ax.axhline(0, color=AXIS, lw=1.0, zorder=1)
    base = buyers[~buyers.trade_id.isin(highlight)]
    ax.scatter(base.d_ros_war, base.long_term_cost, s=46, color=MUTED,
               edgecolor=SURFACE, linewidth=1.5, zorder=3)
    for _, r in base[base.trade_id.isin(label_ids)].iterrows():
        ax.annotate(r.label, (r.d_ros_war, r.long_term_cost), xytext=(6, 3),
                    textcoords="offset points", fontsize=8, color=INK_2)
    for tid, kind in highlight.items():
        r = buyers[buyers.trade_id == tid]
        if r.empty:
            continue
        r = r.iloc[0]
        col = ACCENT if kind == "accent" else ACCENT_2
        ax.scatter([r.d_ros_war], [r.long_term_cost], s=110, color=col, edgecolor=SURFACE,
                   linewidth=2, zorder=4)
        right_side = r.d_ros_war < 0.75 * xmax
        ax.annotate(r.label, (r.d_ros_war, r.long_term_cost),
                    xytext=(8, 4) if right_side else (-8, 6), ha="left" if right_side else "right",
                    textcoords="offset points", fontsize=9, color=INK, weight="semibold")
    ax.set_xlim(0, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_xlabel("Rest-of-season WAR added by the buyer (net of MLB players sent away)")
    ax.set_ylabel("Net long-term cost to the buyer ($M of surplus value)")
    ax.set_title("What 2026 buyers paid for rest-of-season wins", pad=24)
    ax.text(0, 1.02, "One dot per buyer. Long-term cost = prospects and future seasons given up "
            "minus future seasons received (central case).", transform=ax.transAxes,
            fontsize=8.5, color=INK_2)
    _save(fig, name)


def dumbbell(df: pd.DataFrame, highlight: set[str], name: str = "fig2_analogs_dumbbell",
             title: str = "Historical analogs: expected at the deadline vs. what happened"):
    """Per trade: ex ante expected net value vs realized net value (buyer side)."""
    d = df.sort_values("ex_post")
    fig, ax = plt.subplots(figsize=(8.4, 0.34 * len(d) + 1.6))
    y = np.arange(len(d))
    for i, (_, r) in enumerate(d.iterrows()):
        hl = r.trade_id in highlight
        ax.plot([r.ex_ante, r.ex_post], [i, i], color=ACCENT if hl else MUTED, lw=2,
                solid_capstyle="round", zorder=2)
        ax.scatter([r.ex_ante], [i], s=36, facecolor=SURFACE,
                   edgecolor=ACCENT if hl else INK_2, linewidth=1.6, zorder=3)
        ax.scatter([r.ex_post], [i], s=46, color=ACCENT if hl else INK_2,
                   edgecolor=SURFACE, linewidth=1.5, zorder=4)
    ax.axvline(0, color=AXIS, lw=1.0, zorder=1)
    ax.set_yticks(y)
    ax.set_yticklabels(d.label, fontsize=8.5)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Net value to the acquiring club ($M surplus; >0 = acquirer came out ahead)")
    ax.set_title(title, pad=22)
    ax.text(0, 1.01, "Blue rows: the nearest historical analogs to the two featured trades "
            "(Detroit-Skubal, Boston-Rutschman).", transform=ax.transAxes, fontsize=8.5,
            color=INK_2)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], marker="o", ls="", markerfacecolor=SURFACE,
                      markeredgecolor=INK_2, markersize=6, label="Expected at the deadline (ex ante)"),
               Line2D([], [], marker="o", ls="", color=INK_2, markersize=7,
                      label="Realized through 2026 (ex post)")]
    ax.legend(handles=handles, loc="upper left")
    _save(fig, name)


def sensitivity_panels(sens: pd.DataFrame, sides: list[tuple[str, str, str]],
                       name: str = "fig3_sensitivity"):
    """Dot plot of context-adjusted net value by scenario, one panel per trade side.

    ``sides``: list of (trade_id, team, panel title).
    """
    n = len(sides)
    scen = list(dict.fromkeys(sens.scenario))
    fig, axes = plt.subplots(1, n, figsize=(5.2 * n, 0.32 * len(scen) + 1.8), sharey=True)
    axes = np.atleast_1d(axes)
    for ax, (tid, team, title) in zip(axes, sides):
        s = sens[(sens.trade_id == tid) & (sens.team == team)].set_index("scenario").reindex(scen)
        y = np.arange(len(scen))[::-1]
        base = float(s.loc["Base case", "context_net"])
        ax.axvline(0, color=INK_2, lw=1.0, zorder=1)
        ax.axvline(base, color=GRID, lw=1.0, zorder=1)
        cols = [ACCENT if sc == "Base case" else INK_2 for sc in scen]
        ax.scatter(s.context_net, y, s=[70 if sc == "Base case" else 34 for sc in scen],
                   color=cols, edgecolor=SURFACE, linewidth=1.5, zorder=3)
        for yy, (sc, val) in zip(y, s.context_net.items()):
            if sc == "Base case":
                ax.annotate(f"{val:+.0f}", (val, yy), xytext=(0, 7), textcoords="offset points",
                            ha="center", fontsize=8, color=INK)
        ax.set_yticks(y)
        ax.set_yticklabels(scen, fontsize=8.5)
        ax.grid(axis="y", visible=False)
        ax.set_title(title, fontsize=10.5)
        ax.set_xlabel("Context-adjusted net value ($M)")
        lo, hi = s.context_net.min(), s.context_net.max()
        pad = max(5, 0.08 * (hi - lo))
        ax.set_xlim(min(lo, 0) - pad, max(hi, 0) + pad)
    fig.suptitle("Do the verdicts survive changes in assumptions?", x=0.01, ha="left",
                 fontsize=12, fontweight="semibold", color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    _save(fig, name)


def playoff_context(ev: pd.DataFrame, highlight: set[str], name: str = "fig4_playoff_context"):
    """Deadline playoff probability vs leverage of one win, by club (2026)."""
    d = ev.drop_duplicates("team").copy()
    d["lev"] = d.dP_per_win * 100
    fig, ax = plt.subplots(figsize=(7.8, 4.9))
    base = d[~d.team.isin(highlight)]
    ax.scatter(base.p_playoffs, base.lev, s=40, color=MUTED, edgecolor=SURFACE,
               linewidth=1.5, zorder=3)
    out = base[base.p_playoffs < 0.01]
    placed: list[tuple[float, float]] = []  # label anchors already used (data coords)
    for _, r in base[base.p_playoffs >= 0.01].sort_values("p_playoffs").iterrows():
        near_hl = any(abs(r.p_playoffs - h.p_playoffs) < 0.07 and abs(r.lev - h.lev) < 0.8
                      for _, h in d[d.team.isin(highlight)].iterrows())
        if near_hl:
            continue
        clash = any(abs(r.p_playoffs - x) < 0.06 and abs(r.lev - y) < 0.6 for x, y in placed)
        ax.annotate(r.team, (r.p_playoffs, r.lev), xytext=(4, -10) if clash else (4, 3),
                    textcoords="offset points", fontsize=7.5, color=INK_2)
        placed.append((r.p_playoffs, r.lev))
    if len(out):
        ax.annotate("Out of the race: " + ", ".join(sorted(out.team)), (0.0, 0.0),
                    xytext=(8, 10), textcoords="offset points", fontsize=7.5, color=INK_2)
    hl = d[d.team.isin(highlight)]
    ax.scatter(hl.p_playoffs, hl.lev, s=90, color=ACCENT, edgecolor=SURFACE,
               linewidth=2, zorder=4)
    for _, r in hl.iterrows():
        left = r.team in ("DET",) or r.p_playoffs > 0.97
        ax.annotate(r.team, (r.p_playoffs, r.lev), xytext=(-7, 5) if left else (7, 4),
                    ha="right" if left else "left", textcoords="offset points",
                    fontsize=9, color=INK, weight="semibold")
    ax.set_xlabel("Simulated playoff probability on the trade date")
    ax.set_ylabel("Playoff probability added by one extra win (pct. points)")
    ax.set_xlim(-0.03, 1.05)
    ax.set_ylim(-0.6, max(11.5, d.lev.max() * 1.12))
    ax.set_title("A rest-of-season win was worth most to clubs on the bubble", pad=10)
    _save(fig, name)
