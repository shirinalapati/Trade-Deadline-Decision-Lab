"""Merge researched contemporaneous prospect rankings into data/manual/assets_hist.csv.

The research tables (one per batch of trades) list, for every player, the most recent
MLB Pipeline / Baseball America ranking published *before* the trade, with source URL and
publication date. This script copies the overall Top-100 rank, organization rank, and
provenance into the manual asset table so the valuation can use them.

Usage: .venv/bin/python src/merge_research.py research_A.csv [research_B.csv ...]
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "data" / "manual" / "assets_hist.csv"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z ]", "", s).strip()


def last(s: str) -> str:
    parts = norm(s).split()
    parts = [p for p in parts if p not in ("jr", "iii", "ii")]
    return parts[-1] if parts else ""


def to_num(x):
    if pd.isna(x):
        return None
    m = re.match(r"^\s*#?(\d+)", str(x))
    return float(m.group(1)) if m else None


def main(paths: list[str]):
    assets = pd.read_csv(ASSETS)
    for col in ("top100_rank", "org_rank_old", "rank_source"):
        if col not in assets:
            assets[col] = None
    assets["rank_source"] = assets["rank_source"].astype("object")
    frames = []
    for p in paths:
        f = pd.read_csv(p)
        f.columns = [re.sub(r"\(.*?\)", "", c).strip() for c in f.columns]
        frames.append(f)
    research = pd.concat(frames, ignore_index=True)
    research = research[research.asset_type.astype(str).str.lower().isin(["prospect", "ptbnl"])]
    n = 0
    for _, r in research.iterrows():
        m = (assets.trade_id == r.trade_id) & (assets.valuation == "prospect")
        cand = assets[m]
        hit = cand[cand.player.map(norm) == norm(r.player)]
        if hit.empty:
            hit = cand[cand.player.map(last) == last(r.player)]
        if hit.empty:
            print(f"  no match for {r.trade_id} {r.player}")
            continue
        i = hit.index[0]
        assets.loc[i, "top100_rank"] = to_num(r.top100_rank)
        assets.loc[i, "org_rank_old"] = to_num(r.org_rank)
        src = "; ".join(str(x) for x in (r.get("top100_list"), r.get("org_list"),
                                         r.get("list_pub_date"), r.get("ranking_source_url"))
                        if pd.notna(x))
        assets.loc[i, "rank_source"] = src[:400]
        n += 1
    assets.to_csv(ASSETS, index=False)
    print(f"merged rankings for {n} prospects into {ASSETS}")


if __name__ == "__main__":
    main(sys.argv[1:])
