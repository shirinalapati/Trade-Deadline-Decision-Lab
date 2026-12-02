"""Cached downloads from public baseball data sources.

All network access in the project goes through this module. Every response is cached
under ``data/raw/<source>/`` so the analysis can be re-run offline and so the exact
inputs used are inspectable. Re-download with ``force=True``.

Sources
-------
* MLB Stats API (statsapi.mlb.com): transactions, standings by date, schedules/scores,
  player biographical data and stats over date ranges.
* Baseball-Reference WAR files (baseball-reference.com/data/war_daily_*.txt).
* Baseball Savant Statcast search CSV (baseballsavant.mlb.com).
* MLB.com news articles (contemporaneous trade coverage).
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import time
from pathlib import Path
from typing import Iterable

import requests

from .config import RAW

UA = {"User-Agent": "Mozilla/5.0 (trade-deadline-decision-lab; academic research)"}
STATSAPI = "https://statsapi.mlb.com/api/v1"


def _cache_path(source: str, key: str, suffix: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", key)[:120]
    digest = hashlib.md5(key.encode()).hexdigest()[:8]
    p = RAW / source / f"{safe}_{digest}{suffix}"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def get_cached(url: str, source: str, key: str | None = None, params: dict | None = None,
               suffix: str = ".json", force: bool = False, sleep: float = 0.4,
               timeout: int = 120) -> Path:
    """Download ``url`` once and return the cached file path."""
    key = key or (url + ("?" + json.dumps(params, sort_keys=True) if params else ""))
    path = _cache_path(source, key, suffix)
    if path.exists() and path.stat().st_size > 0 and not force:
        return path
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=timeout)
            if r.status_code == 200:
                path.write_bytes(r.content)
                time.sleep(sleep)
                return path
            if r.status_code in (403, 404):
                raise RuntimeError(f"HTTP {r.status_code} for {r.url}")
        except requests.RequestException:
            pass
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"Failed to download {url} {params}")


def get_json(url: str, source: str = "statsapi", params: dict | None = None,
             force: bool = False) -> dict:
    return json.loads(get_cached(url, source, params=params, force=force).read_text())


# --------------------------------------------------------------------------------------
# MLB Stats API
# --------------------------------------------------------------------------------------
def transactions(start: str, end: str, force: bool = False) -> list[dict]:
    js = get_json(f"{STATSAPI}/transactions", params={"startDate": start, "endDate": end,
                                                      "sportId": 1}, force=force)
    return js.get("transactions", [])


def standings(season: int, date: str | None = None) -> dict:
    params = {"leagueId": "103,104", "season": season, "standingsTypes": "regularSeason",
              "hydrate": "team"}
    if date:
        params["date"] = date
    return get_json(f"{STATSAPI}/standings", params=params)


def schedule(season: int, game_types: str = "R") -> dict:
    params = {"sportId": 1, "season": season, "gameType": game_types,
              "hydrate": "team", "fields": None}
    params.pop("fields")
    return get_json(f"{STATSAPI}/schedule", params=params)


def teams(season: int) -> dict:
    return get_json(f"{STATSAPI}/teams", params={"sportId": 1, "season": season})


def people(ids: Iterable[int]) -> list[dict]:
    ids = sorted({int(i) for i in ids})
    out = []
    for i in range(0, len(ids), 100):
        chunk = ",".join(str(x) for x in ids[i:i + 100])
        js = get_json(f"{STATSAPI}/people", params={"personIds": chunk,
                                                    "hydrate": "currentTeam"})
        out.extend(js.get("people", []))
    return out


def player_stats_range(pid: int, group: str, start: str, end: str, season: int) -> dict:
    """Season stats for one player between two dates (inclusive), any teams."""
    params = {"stats": "byDateRange", "group": group, "startDate": start, "endDate": end,
              "season": season, "sportId": 1}
    return get_json(f"{STATSAPI}/people/{pid}/stats", params=params)


def player_game_log(pid: int, group: str, season: int) -> dict:
    params = {"stats": "gameLog", "group": group, "season": season, "sportId": 1}
    return get_json(f"{STATSAPI}/people/{pid}/stats", params=params)


def player_year_by_year(pid: int, group: str) -> dict:
    params = {"stats": "yearByYear", "group": group, "sportId": 1}
    return get_json(f"{STATSAPI}/people/{pid}/stats", params=params)


# --------------------------------------------------------------------------------------
# Baseball-Reference WAR files
# --------------------------------------------------------------------------------------
BREF_FILES = ("war_daily_bat.txt", "war_daily_pitch.txt")


def bref_war_files(force: bool = False) -> dict[str, Path]:
    out = {}
    for f in BREF_FILES:
        p = RAW / "bref" / f
        p.parent.mkdir(parents=True, exist_ok=True)
        if force or not p.exists() or p.stat().st_size == 0:
            r = requests.get(f"https://www.baseball-reference.com/data/{f}", headers=UA,
                             timeout=600)
            r.raise_for_status()
            p.write_bytes(r.content)
        out[f] = p
    return out


# --------------------------------------------------------------------------------------
# Baseball Savant (Statcast) search CSV
# --------------------------------------------------------------------------------------
def savant_statcast(player_id: int, player_type: str, season: int, start: str, end: str,
                    force: bool = False) -> Path:
    """Pitch-level Statcast rows for a batter or pitcher in [start, end].

    ``player_type`` is "batter" or "pitcher". Regular season only.
    """
    lookup = "batters_lookup[]" if player_type == "batter" else "pitchers_lookup[]"
    params = {"all": "true", "hfGT": "R|", "hfSea": f"{season}|", "player_type": player_type,
              lookup: str(player_id), "game_date_gt": start, "game_date_lt": end,
              "type": "details"}
    key = f"savant_{player_type}_{player_id}_{season}_{start}_{end}"
    return get_cached("https://baseballsavant.mlb.com/statcast_search/csv", "savant",
                      key=key, params=params, suffix=".csv", force=force, sleep=1.5)


# --------------------------------------------------------------------------------------
# MLB.com articles
# --------------------------------------------------------------------------------------
def mlb_article(url: str, force: bool = False) -> dict:
    """Download an MLB.com article and return title, timestamps, author and text."""
    slug = url.rstrip("/").split("/")[-1].split("?")[0]
    path = RAW / "mlb_articles" / f"{slug}.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    if force or not path.exists() or path.stat().st_size == 0:
        r = requests.get(url, headers=UA, timeout=60)
        r.raise_for_status()
        path.write_bytes(r.content)
        time.sleep(0.5)
    return parse_mlb_article(path)


def parse_mlb_article(path: Path) -> dict:
    s = Path(path).read_text(encoding="utf-8", errors="ignore")

    def _first(pattern: str) -> str:
        m = re.search(pattern, s, re.S)
        return html.unescape(m.group(1).strip()) if m else ""

    title = _first(r"<title>(.*?)</title>")
    published = _first(r'"datePublished"\s*:\s*"([^"]+)"')
    modified = _first(r'"dateModified"\s*:\s*"([^"]+)"')
    author = _first(r'"author"\s*:\s*\[?\s*\{[^}]*"name"\s*:\s*"([^"]+)"')
    body = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    art = re.search(r"<article.*?</article>", body, re.S)
    chunk = art.group(0) if art else body
    txt = re.sub(r"<(p|li|h[1-6]|div|br)[^>]*>", "\n", chunk)
    txt = html.unescape(re.sub(r"<[^>]+>", "", txt))
    lines = [ln.strip() for ln in txt.split("\n") if ln.strip()]
    return {"file": Path(path).name, "title": title, "published": published,
            "modified": modified, "author": author, "text": "\n".join(lines)}
