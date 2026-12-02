# Data: sources, provenance, and the information cutoff

Every number the analysis uses comes from one of the sources below. Raw downloads are
cached under `data/raw/` (re-created by `src/run_pipeline.py`; not needed in version
control), hand-curated inputs live in `data/manual/`, and nothing in `results/` is
edited by hand.

## The information cutoff (look-ahead rules)

| Use | Allowed information |
|---|---|
| **Ex ante evaluation** of a trade (the decision) | Data dated **before the trade**: Baseball-Reference WAR for prior seasons and for the trade-season stint with the trading club; MLB Stats API pitching lines up to the day before the trade; Statcast pitches before the trade date; standings entering the trade date; MLB Pipeline rankings published before the trade (or cited in same-day trade coverage); contracts as reported at the time. For 2026 the cutoff is **2026-08-04 06:00 UTC** (the night of the deadline). |
| **Ex post / retrospective** | Anything later (post-trade stints, later seasons, playoff results). Used only in clearly labelled retrospective sections and the backtest. |

Known limitations of the cutoff:
* Baseball-Reference WAR is published with today's methodology; historical values can
  differ slightly from what was displayed at the time, but they summarize performance
  that was observable then.
* Statcast expected stats (xwOBA) use Savant's current model.
* The playoff simulator uses each club's actual remaining schedule; opponents and
  home/away were fixed in advance, but postponement dates were not.
* Archived ZiPS/Steamer projections and FanGraphs playoff odds are not freely
  downloadable for each trade date, so the project builds its own clearly labelled
  substitutes (Marcel-style projections; a standings-based playoff simulation).

## Sources

| Source | What it provides | How accessed | Cutoff handling |
|---|---|---|---|
| MLB Stats API (`statsapi.mlb.com/api/v1`) | Official transactions (trade verification, player IDs), standings by date, schedules and scores, player pitching lines by date range, team pitching totals (FIP constant) | `src/tdl/fetch.py`, cached JSON in `data/raw/statsapi/` | Date-bounded queries |
| Baseball-Reference WAR files (`baseball-reference.com/data/war_daily_bat.txt`, `war_daily_pitch.txt`) | WAR, playing time and salary by player-season-team stint | `fetch.bref_war_files()`; downloaded 2026-11-30 | Pre-trade stints only for ex ante |
| Baseball Savant Statcast search CSV (`baseballsavant.mlb.com/statcast_search/csv`) | Pitch-level data → wOBA, xwOBA, barrel/hard-hit/ground-ball/whiff rates | `fetch.savant_statcast()`; cached CSV in `data/raw/savant/` | `game_date_lt` = trade date |
| MLB.com trade coverage (84 articles, 2026-07-11 to 2026-08-04) | Trade terms, contemporaneous MLB Pipeline organization and Top-100 ranks, contract and injury status, club statements | `fetch.mlb_article()`; HTML in `data/raw/mlb_articles/` and extracted text in `data/raw/mlb_articles_text/` (each file records its published timestamp) | Only articles published by the cutoff are used ex ante (tested) |
| MLB Pipeline (via MLB.com, Wayback Machine snapshots for 2014-2023) | Pre-trade prospect rankings for the historical sample | Research tables `data/manual/research_hist_assets_*.csv` (every rank has a URL and list date) | Preseason list used when the midseason re-rank came out after the trade |
| Published prospect-value and $/WAR research | Tier value ranges, market price of a win | `data/manual/prospect_tiers.csv`, `data/manual/valuation_sources.md` | Values tied to the publication's $/WAR year and rescaled |

## Hand-curated tables (`data/manual/`)

| File | Grain | Key fields |
|---|---|---|
| `trades_2026.csv` | one row per 2026 trade (18) | dates (announced / official), MLB transaction id, acquirer, provider, roles, forgone qualifying-offer value for the club trading a rental, source URLs |
| `assets_2026.csv` | one row per asset (players, cash, PTBNL) | MLBAM id, from/to club, valuation method, position group, contemporaneous Top-100 and organization ranks (trading club and receiving club), 2026 salary, last season of control, contracted future salaries, arbitration status by season, injured-list status and expected games missed, share of remaining salary paid, source notes |
| `trades_hist.csv` | one row per historical trade (25, 2014-2023) | as above, plus the analytical categories each trade illustrates |
| `assets_hist.csv` | one row per historical asset | as above; ranks merged from the research tables by `src/merge_research.py` |
| `prospect_tiers.csv` | one row per prospect tier (P1-P7) | low / central / high surplus value for hitters and pitchers ($M, 2026 dollars) with sources |
| `research_hist_assets_*.csv`, `research_hist_notes_*.md` | research output | pre-trade rankings and contract details with URLs and publication dates; corrections and unverifiable fields are flagged |

## Conventions

* Money is in millions of US dollars. Surplus value = expected WAR × $/WAR − salary,
  discounted 8% per future season.
* Pre-arbitration and arbitration seasons (and club options) are treated as club options:
  a club can non-tender or decline, so those seasons never carry negative surplus.
* Prospect tiers use the **trading** club's organization rank when available (the market
  view at the time) and the receiving club's re-rank otherwise; Top-100 rank overrides.
* Team abbreviations follow MLB (WSH, CWS, KC, SD, SF, TB); Baseball-Reference codes are
  mapped in `src/tdl/war.py`.
