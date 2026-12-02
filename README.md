# Trade Deadline Decision Lab

**Which 2026 MLB trade-deadline deals made sense on deadline day?**

An interactive research project that evaluates 26 of the biggest trades at the August 3, 2026 deadline (every one of MLB.com's top 25 deals, plus the Connelly Early–Curtis Mead swap) using **only the information available when each deal was made**. Each decision is then set against 25 comparable deadline trades from 2014–2023 whose outcomes are known.

- **Live app:** https://trade-deadline-decision-lab.vercel.app
- **Research report:** [`report.md`](report.md)
- **Code:** a Python research pipeline in `src/` and a React + TypeScript web app in `web/`.

The web app recomputes every verdict in the browser as you change the assumptions: prospect values, the price of a win, the value of a postseason berth, projections, the discount rate, and the source of playoff leverage. A parity test confirms that the browser model reproduces the Python pipeline's results.

## Findings

| | Decision | Verdict | Context-adjusted net | Range across 22 single-assumption scenarios |
|---|---|---|---|---|
| Clearest favorable call | **Detroit** trades Tarik Skubal (rental ace) to the Dodgers for Zyhir Hope (MLB No. 25), River Ryan (No. 68) and Brady Smith | Robustly favorable | +$104M | +$50M to +$158M |
| Clearest unfavorable call | **Boston** acquires Adley Rutschman (on the IL; one more year of control) for Anthony Eyanson (No. 49), Kyson Witherspoon, Enddy Azocar, Carlos Narváez and a PTBNL | Robustly unfavorable | −$77M | −$109M to −$45M |

- **The two verdicts mirror each other.** A rest-of-season win is worth most to a club on the playoff bubble and least to a club that is already in.
  - Detroit was a 27–32% playoff team (FanGraphs, ZiPS). Skubal's ~1.4 projected remaining wins did not outweigh two Top-100 prospects.
  - Boston was already an 82–94% playoff team. It paid a prospect package MLB Pipeline ranked close to the Dodgers' Skubal package, plus a controllable MLB catcher, for ~0.4 net rest-of-season wins: about $191M of long-term value per win, the highest price of any 2026 buyer.
- **Other robust calls.**
  - Clearly unfavorable: the Cubs' Clay Holmes and Ryan Zeferjahn deals, the White Sox's Luis Castillo deal, the Padres' Robbie Ray deal, the Twins' Jeff Hoffman deal and the Brewers' May–Romero deal.
  - Clearly favorable: the Rays' Liam Hicks acquisition.
  - The Dodgers' side of the Skubal trade also scores as robustly unfavorable, but that verdict turns on what a title is worth to a club already certain to make the playoffs, which the framework handles only roughly.
  - Details are in [`report.md`](report.md), Sections 5 and 11.
- **What history adds.**
  - In the nearest analogs to Detroit's sale, sellers came out ahead three times in five, often through secondary pieces (Matt Boyd, Josh Hader, Willy Adames).
  - Buyers paying top-prospect prices for about 1.4 seasons of control (Lucroy 2016, Gómez 2015) got little back.
  - Ex ante value sorts outcomes only weakly (Spearman ρ ≈ 0.13, n = 25), so history frames the uncertainty rather than forecasting it.

## How it works

1. **Verify every transaction.** All 199 players traded in the 51 deals studied are matched to MLB's official transaction records.
2. **Use deadline-day information only.** Inputs are:
   - Baseball-Reference WAR split by team stint (pre-trade stints only);
   - Statcast pitches thrown before the trade date;
   - standings from games completed before it;
   - MLB Pipeline ranks published by deadline night;
   - contracts as reported at the time.

   Post-deadline results appear only in labelled retrospectives, and a test checks that cited sources predate the cutoff.
3. **Project MLB players with a simplified, labelled Marcel-style method.** It uses three seasons of weighted WAR regressed to the league average. Each pitcher-season blends in FIP; each hitter-season blends in xwOBA. Availability and aging are included.
4. **Value contracts and control** as surplus at $11.2M per WAR (FanGraphs, 2026). Arbitration salaries step up from the prior year, pre-arbitration, arbitration and option years carry non-tender floors, and the qualifying offer a club forgoes by trading a rental is valued explicitly.
5. **Value prospects with tiers and ranges**, not invented point estimates. Tiers come from contemporaneous ranks; values come from FanGraphs (Clemens 2026, Edwards 2018) and The Point of Pittsburgh (2018).
6. **Model contending context.** A Monte Carlo playoff simulation measures each club's leverage: the playoff probability one extra win adds. Each trade reports the **break-even value of a postseason berth** instead of asserting one. The simulation is cross-checked against archived FanGraphs odds and FanGraphs' ZiPS deadline projections.
7. **Match historical analogs** by nearest neighbour on control, projection, age, position, both clubs' odds, package size and injury status, with a weight-perturbation stability check.
8. **Backtest and stress-test.**
   - Rank and sign agreement against realized value.
   - A leave-one-out check.
   - Prospect-tier calibration.
   - 22 single-assumption sensitivity scenarios.

## Repository layout

```
README.md               this file
report.md               research report with citations
requirements.txt        Python dependencies
data/
  README.md             sources, provenance, information cutoff, data dictionary
  manual/               hand-curated, source-cited inputs: trades, assets, prospect tiers,
                        research tables with URLs, FanGraphs and ZiPS odds, valuation sources
  raw/                  cached downloads (recreated automatically; not committed)
src/
  run_pipeline.py       reproduces every table and figure in results/
  export_web.py         writes the web app's data (web/src/data/*.json)
  report_tables.py      renders report tables from results/tables
  build_notebooks.py    generates and executes notebooks/
  tdl/                  the toolkit: fetch, war, projection, statcast, playoff_sim, valuation,
                        evaluate, expost, analogs, backtest, sensitivity, postseason, figures
notebooks/              exploratory walkthroughs (2026 overview, historical backtest, case studies)
results/
  tables/               every number in the report (CSV/JSON)
  figures/              static figures (PNG + SVG)
tests/                  data-integrity, look-ahead and model-invariant tests
web/                    React + TypeScript app (Vite), deployed on Vercel
  src/lib/model.ts      in-browser port of the valuation model
  scripts/parity.ts     checks the browser model against the Python results
```

## Reproducing

```bash
# research pipeline
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/run_pipeline.py        # first run downloads public data into data/raw/
.venv/bin/python src/export_web.py          # refresh the web app's data
.venv/bin/python -m pytest -q

# web app
cd web
npm install
npm run parity                              # browser model == Python pipeline
npm run dev                                 # http://localhost:5173
npm run build
```

The first run needs network access (MLB Stats API, Baseball-Reference WAR files, Baseball Savant, MLB.com). After that, the pipeline runs from the cache. `--fast` skips the sensitivity re-runs.

## Limitations

- **Projections.** They are a transparent substitute for ZiPS or Steamer, without pitch characteristics, scouting or medical information. The clearest historical miss is Tyler Glasnow in 2018.
- **Playoff simulation.** It uses standings only. It matches FanGraphs and ZiPS for the featured clubs but diverges for some others; a ZiPS-calibrated option is built in.
- **Historical sample.** 25 hand-picked trades support a structured retrospective, not a validated forecasting model.
- **Realized value.** It credits only WAR produced for the acquiring club and ignores later flips (for example, Lewis Brinson in the Christian Yelich trade).

Public data only. Not affiliated with Major League Baseball or any club.
