# Trade Deadline Decision Lab: evaluating the 2026 MLB deadline with deadline-day information

*Research report. Analysis date: December 2026. Decision cutoff for 2026 trades: information published by the end of August 4, 2026 (ET). Anything later is labelled **retrospective** and is never used in a verdict. Interactive version: https://trade-deadline-decision-lab.vercel.app*

---

## 1. Summary

**Question.** Which of the biggest trades at the August 3, 2026 deadline made sense on deadline day, judged only by what each club could know at the time? And what do comparable deadline trades from 2014–2023 say about the uncertainty around them?

**Scope.** The study covers 26 trades and 52 club-sides: every deal in MLB.com's ranking of the deadline's top 25, plus the Connelly Early–Curtis Mead swap. All 199 players in the 2026 and historical deals were matched to MLB's official transaction records.

**The two clearest calls.**

| | Trade | Club judged | Verdict | Context-adjusted net | Range across 22 single-assumption scenarios | Break-even value of a postseason berth |
|---|---|---|---|---|---|---|
| Clearest favorable decision | Tarik Skubal to the Dodgers for Zyhir Hope, River Ryan, Brady Smith (Aug 2) | Detroit (seller) | Robustly favorable | **+$104M** | +$50M to +$158M | about $880M |
| Clearest unfavorable decision | Adley Rutschman and Jake Rogers to Boston for Anthony Eyanson, Kyson Witherspoon, Enddy Azocar, Carlos Narváez, PTBNL (Aug 3) | Boston (buyer) | Robustly unfavorable | **−$77M** | −$109M to −$45M | about $7.5B |

The two verdicts mirror each other on one principle: **a rest-of-season win is worth most to a club on the playoff bubble and least to a club that is already in.**

- **Detroit.** The Tigers were 53-58 with a +52 run differential: a 27% playoff team by FanGraphs' August 1 odds and by this study's simulation, and 32% by ZiPS. They traded about 1.4 projected wins from a pending free agent for two Top-100 prospects and a third arm. The alternative was, at best, a single compensation pick.
- **Boston.** The Red Sox were already an 82–94% playoff team. They paid a prospect package MLB Pipeline ranked close to the Dodgers' Skubal package, plus a controllable MLB catcher, for an injured catcher with one more year of control. That works out to about $191M of net long-term value per rest-of-season win, the highest price of any 2026 buyer.

**Other robust verdicts.**
- **Robustly unfavorable for the buyer:**
  - the Cubs' Clay Holmes deal (−$40M) and Ryan Zeferjahn deal (−$23M);
  - the White Sox's Luis Castillo deal (−$31M);
  - the Twins' Jeff Hoffman deal (−$25M);
  - the Brewers' Dustin May–JoJo Romero deal (−$19M);
  - the Padres' Robbie Ray deal (−$28M);
  - the Astros' Daulton Varsho deal (−$20M);
  - the Cubs' Kevin Gausman deal (−$18M);
  - the Rays' Freddy Peralta deal (−$18M).
- **Robustly favorable for the buyer:** the Rays' Liam Hicks deal (+$34M).
- **The other side of the Skubal trade.** The Dodgers' purchase also scores as robustly unfavorable (−$118M). It is not featured because its verdict turns on what a championship is worth to a club that was already certain to make the playoffs, which the framework handles only roughly (Section 11).

Section 11 covers every trade.

**What history adds.**
- In the five nearest analogs to Detroit's sale, the seller came out ahead three times. The value often came from secondary pieces (Matt Boyd, Josh Hader, Willy Adames), which argues for returns with several credible bets.
- In the nearest analogs to Boston's purchase (Texas–Lucroy 2016, Houston–Gómez 2015), buyers paid top-prospect prices for about 1.4 seasons and got 1.2 and −0.2 WAR from the headline players.
- The backtest shows ex ante value sorts outcomes only weakly (Spearman ρ ≈ 0.13 for buyers, 90% CI −0.23 to 0.47). Historical outcomes inform the range of possibilities; they are not forecasts.

---

## 2. Approach

1. **Verify the transactions.** I pulled the official trade records for June 15–August 4, 2026 from the MLB Stats API, then built the 26-trade set and the 25-trade historical sample. Every player asset was matched to an official record (`results/tables/verification.csv`).
2. **Use deadline-day information only.** Inputs were:
   - Baseball-Reference WAR split by team stint (pre-trade stints only)
   - Statcast pitches before the trade date
   - standings entering the trade date
   - MLB Pipeline ranks published by deadline night
   - contracts as reported at the time
3. **Value each side transparently.** Each side gets a market view (surplus value at the price of a win) and a context view (rest-of-season wins valued by the club's playoff leverage). Favourable and unfavourable cases bracket the uncertainty (Section 4).
4. **Build a historical sample.** The 25 deadline trades from 2014–2023 were evaluated the same way ex ante. Their ex post value comes from realized WAR and salaries through 2026.
5. **Match analogs.** For each 2026 trade, the five nearest historical trades come from decision-relevant features, with a stability check and a qualitative review.
6. **Backtest and stress-test.** I measured rank and sign agreement, leave-one-out influence and tier calibration, and ran 22 single-assumption sensitivity scenarios for the 2026 verdicts.
7. **Make it interactive.** The web app ports the valuation to TypeScript and recomputes every verdict in the browser. A parity test confirms the browser model reproduces the Python results at default settings: 52 club-sides, worst difference $0.01M, identical verdicts.

---

## 3. Data and look-ahead safeguards

| Input | Source | Ex ante handling |
|---|---|---|
| Trades, player IDs | MLB Stats API `/transactions` | Official records; announcement date used for context |
| Standings and schedules | MLB Stats API `/schedule`, `/standings` | Games completed **before** the trade date; rebuilt standings match MLB's official standings exactly (test) |
| WAR, playing time, salaries | Baseball-Reference `war_daily_bat/pitch` files | Pre-trade stints only; trade-season stint with the trading club |
| Pitching components (FIP) | MLB Stats API `byDateRange` | Season start to the day before the trade (all clubs) |
| Contact quality (wOBA, xwOBA) | Baseball Savant Statcast search | `game_date_lt` = trade date |
| Prospect rankings | MLB Pipeline via MLB.com trade-day coverage (2026); MLB Pipeline/BA lists via MLB.com and the Wayback Machine (2014–2023) | Lists published before the trade. For three historical trades the midseason re-rank came out after the trade, so the preseason list is used |
| Contracts | MLB.com coverage, Baseball-Reference salaries, Cot's Baseball Contracts (Wayback captures May–Aug 2026), FanGraphs contract history | Contracted years known at the time; arbitration years estimated, never read from later actual awards |
| Contemporaneous projections | FanGraphs ZiPS before/after deadline (Aug 4, 2026); archived FanGraphs playoff odds (Aug 1–2) | Projections only, no outcomes |

**Known limitations:**
- Baseball-Reference WAR uses today's methodology.
- Savant's xwOBA model has been revised over time.
- The simulator knows the actual remaining schedule. Opponents were fixed in advance, but postponement dates were not.
- There are no archived ZiPS or Steamer projections for the historical dates, so all projections use the same transparent, simplified recipe (Section 4A).

---

## 4. The evaluation framework

### A. Expected major league value (Marcel-style, labelled "simplified")
- **Inputs.** WAR and playing time for the two prior seasons plus the trade season through the trade.
- **Weights.** Hitters 5/4/3; pitchers 3/2/1.
- **Regression to the league average.** 1,200 weighted PA for hitters; 300 IP for starters and 150 IP for relievers.
- **Pitchers.** Each season blends runs-allowed WAR 50/50 with a FIP-adjusted version.
- **Hitters (2015+).** Each season blends results 50/50 with an xwOBA-adjusted version.
- **Availability.** Comes from recent playing-time pace, using the current season for young players whose earlier partial seasons reflect minor-league time.
- **Aging.** +0.2 WAR a year before 27 and −0.4 after 30, scaled down for relievers.

### B. Contract and control value
- **Surplus.** Surplus = Σ (WAR × $/WAR − salary), discounted at 10% a year. The price of a win grows about 3% a year, so the net rate is about 7%, matching FanGraphs' 2026 prospect model.
- **Price of a win.** $11.2M in 2026 (Clemens, FanGraphs, Feb 2026), smoothed back to $7.7M in 2014 (Swartz, FanGraphs, 2017).
- **Arbitration salaries.** They step up from the prior salary (+$2M per projected WAR; raises between $0.5M and $8M).
- **Non-tender floor.** Pre-arbitration years, arbitration years and club options never carry negative surplus.
- **Rentals.** A rental's value ends with the season. The club trading a pending free agent also gives up its qualifying-offer alternative, which is valued explicitly.

### C. Prospect value (tiers, not invented point estimates)

Each prospect is assigned a tier from its contemporaneous rank:
1. its overall Top-100 rank, if it has one;
2. otherwise, its rank in the *trading* club's organization list;
3. otherwise, the receiving club's re-rank.

Central values follow FanGraphs' July 2026 prospect valuation (Clemens), mapped from rank to Future Value using the 2026 grade distribution. Low and high values come from Edwards (FanGraphs, 2018) and Creagh & DiMiceli (The Point of Pittsburgh, 2018). Dollar values scale with the price of a win. Full source review: `data/manual/valuation_sources.md`.

| Tier | Definition | Hitter $M (low / central / high) | Pitcher $M (low / central / high) |
|---|---|---|---|
| P1 | MLB Top 25 | 65 / 75 / 90 | 45 / 65 / 80 |
| P2 | Top 26–50 | 40 / 48 / 55 | 28 / 37 / 45 |
| P3 | Top 51–100 | 28 / 36 / 45 | 20 / 27 / 33.5 |
| P4 | Org top 10 (not Top 100) | 8 / 16 / 20 | 5 / 11 / 15 |
| P5 | Org 11–20 | 4 / 7 / 9 | 3 / 5.5 / 8 |
| P6 | Org 21–30 | 2 / 4.5 / 6 | 1.5 / 3.5 / 5 |
| P7 | Unranked | 0.3 / 1.2 / 2 | 0.2 / 1.0 / 1.5 |

**Base rates.**
- About 91% of BA Top-100 prospects reach the majors (BA, Jan 2026).
- Of prospects traded at the 2015–2020 deadlines, 71% finished under 1 career WAR.
- Only 6.3% of 2015–2025 deadline prospects have reached 5+ career WAR (BA, Jul 2026).

### D. Contending context
- **Playoff simulation.** A Monte Carlo of the remaining schedule (20,000 runs) uses regressed Pythagorean strength and the correct playoff format for each season.
- **Leverage.** The added playoff probability per extra win of rest-of-season talent.
- **Context view.** Rest-of-season WAR is valued at leverage × the value of a postseason berth: $60M central, $30–120M range. The anchors are Gennaro (SABR, 2009), who put a postseason appearance at $30–40M NPV for a mid-market club and more than $50M for big markets (in 2009 dollars), scaled to 2026 revenues.
- **Break-even berth value.** Each side reports the berth value at which its trade breaks even, rather than asserting a single figure.
- **October model.** For near-certain playoff clubs, `src/tdl/postseason.py` estimates the change in title odds. ZiPS's contemporaneous title-odds changes are reported alongside.
- **Validation.** The simulator matches FanGraphs and ZiPS closely for the featured clubs:
  - Detroit: 27.1% vs 27.3% (FanGraphs) vs 32.2% (ZiPS).
  - Boston: 94% vs 82% (FanGraphs) vs 92% (ZiPS).

  It misses where rosters projected differently from run differentials (e.g., Washington 13% vs 4% and 0.4%; Baltimore 7% vs 23% and 34%), so every trade is re-run with leverage calibrated to ZiPS in the sensitivity analysis.

![Playoff context](results/figures/fig4_playoff_context.png)

### E. Decision quality and uncertainty
- **Favourable / unfavourable cases.** For each side, the favourable case values its incoming assets high (projections +30%, high prospect tier) and its outgoing assets low; the unfavourable case does the reverse.
- **"Robust" verdict.** The sign holds in both cases **and** the central effect exceeds $5M.
- **Single-assumption scenarios.** Section 12 varies one assumption at a time.

---

## 5. All 26 trades, both sides (ex ante)

"Market net" values every win at the market price; "context net" values rest-of-season wins by the club's playoff leverage. Rows are generated by `src/report_tables.py` from `results/tables/trade_sides_2026.csv`.

| Trade | Club (role) | Record | Sim. playoff odds | ZiPS odds (before) | ROS WAR in/out | Market net $M (unfav, central, fav) | Context net $M | Verdict |
|---|---|---|---|---|---|---|---|---|
| T01 Tarik Skubal | LAD (buyer) | 69-42 | 100% | 100% | 1.4 / 0.0 | -131, -102, -78 | -118 | robustly unfavorable |
| T01 Tarik Skubal | DET (seller) | 53-58 | 27% | 32% | 0.0 / 1.4 | +69, +96, +128 | +104 | robustly favorable |
| T02 Adley Rutschman | BOS (buyer) | 60-51 | 94% | 92% | 0.7 / 0.3 | -109, -73, -31 | -77 | robustly unfavorable |
| T02 Adley Rutschman | BAL (seller) | 54-58 | 7% | 34% | 0.3 / 0.7 | +31, +73, +109 | +77 | robustly favorable |
| T03 Foster Griffin | CLE (buyer) | 57-56 | 41% | 33% | 0.8 / 0.0 | -5, +1, +8 | -3 | roughly neutral |
| T03 Foster Griffin | WSH (seller) | 55-58 | 13% | 0% | 0.0 / 0.8 | -11, -2, +6 | +4 | roughly neutral |
| T04 Luis García Jr. | NYY (buyer) | 62-49 | 99% |  | 0.6 / 0.1 | -12, +1, +16 | -4 | roughly neutral |
| T04 Luis García Jr. | WSH (seller) | 55-57 | 17% | 0% | 0.1 / 0.6 | -16, -1, +12 | +2 | roughly neutral |
| T05 Connelly Early | WSH (swap) | 52-52 | 27% | 0% | 0.5 / 0.4 | -4, +35, +74 | +35 | favorable (assumption-sensitive) |
| T05 Connelly Early | BOS (swap) | 53-49 | 79% | 92% | 0.4 / 0.5 | -74, -35, +4 | -35 | unfavorable (assumption-sensitive) |
| T06 Marcelo Mayer | SF (buyer) | 47-65 | 0% |  | 0.0 / 0.2 | -13, +0, +14 | +2 | roughly neutral |
| T06 Marcelo Mayer | BOS (seller) | 60-51 | 94% | 92% | 0.2 / 0.0 | -14, -0, +13 | -2 | roughly neutral |
| T07 Clay Holmes | CHC (buyer) | 63-49 | 95% | 93% | 0.8 / 0.0 | -44, -33, -22 | -40 | robustly unfavorable |
| T07 Clay Holmes | NYM (seller) | 47-66 | 0% |  | 0.0 / 0.8 | +22, +33, +44 | +41 | robustly favorable |
| T08 Luis Castillo | CWS (buyer) | 58-51 | 84% | 45% | 0.4 / 0.2 | -37, -29, -21 | -31 | robustly unfavorable |
| T08 Luis Castillo | SEA (seller) | 53-58 | 25% |  | 0.2 / 0.4 | +21, +29, +37 | +31 | robustly favorable |
| T09 José Soriano | TOR (buyer) | 52-60 | 2% |  | 0.8 / 0.0 | -30, -6, +18 | -15 | unfavorable (assumption-sensitive) |
| T09 José Soriano | LAA (seller) | 43-69 | 0% |  | 0.0 / 0.8 | -18, +6, +30 | +15 | favorable (assumption-sensitive) |
| T10 Freddy Peralta | TB (buyer) | 65-45 | 100% | 94% | 0.6 / 0.0 | -18, -10, -1 | -18 | robustly unfavorable |
| T10 Freddy Peralta | NYM (seller) | 47-65 | 0% |  | 0.0 / 0.6 | -0, +10, +18 | +17 | robustly favorable |
| T11 Kevin Gausman | CHC (buyer) | 63-48 | 96% | 93% | 0.7 / 0.0 | -16, -10, -2 | -18 | robustly unfavorable |
| T11 Kevin Gausman | TOR (seller) | 52-59 | 4% |  | 0.0 / 0.7 | +2, +10, +16 | +18 | robustly favorable |
| T12 Casey Mize | SD (buyer) | 58-54 | 33% | 35% | 0.6 / 0.0 | -14, -7, +2 | -10 | unfavorable (assumption-sensitive) |
| T12 Casey Mize | DET (seller) | 54-58 | 32% | 32% | 0.0 / 0.6 | -6, +5, +14 | +8 | favorable (assumption-sensitive) |
| T13 Robbie Ray | SD (buyer) | 58-54 | 33% | 35% | 0.6 / 0.0 | -34, -25, -9 | -28 | robustly unfavorable |
| T13 Robbie Ray | SF (seller) | 47-65 | 0% |  | 0.0 / 0.6 | +9, +25, +34 | +31 | robustly favorable |
| T14 Liam Hicks | TB (buyer) | 65-46 | 99% | 94% | 0.5 / 0.0 | +17, +39, +65 | +34 | robustly favorable |
| T14 Liam Hicks | MIA (seller) | 58-55 | 32% |  | 0.0 / 0.5 | -65, -39, -17 | -36 | robustly unfavorable |
| T15 Luis Arraez | PHI (buyer) | 59-53 | 48% |  | 0.6 / 0.0 | -12, -4, +7 | -7 | unfavorable (assumption-sensitive) |
| T15 Luis Arraez | SF (seller) | 47-65 | 0% |  | 0.0 / 0.6 | -8, +4, +12 | +11 | robustly favorable |
| T16 Daulton Varsho | HOU (buyer) | 58-55 | 62% |  | 0.6 / 0.2 | -27, -17, -8 | -20 | robustly unfavorable |
| T16 Daulton Varsho | TOR (seller) | 52-60 | 2% |  | 0.2 / 0.6 | +6, +17, +27 | +22 | robustly favorable |
| T17 Heliot Ramos | NYY (buyer) | 63-49 | 99% |  | 0.4 / 0.0 | -2, +15, +35 | +10 | favorable (assumption-sensitive) |
| T17 Heliot Ramos | SF (seller) | 47-65 | 0% |  | 0.0 / 0.4 | -35, -15, +2 | -10 | unfavorable (assumption-sensitive) |
| T18 Taylor Ward | SEA (buyer) | 55-58 | 31% |  | 0.8 / 0.0 | -2, +3, +7 | -2 | roughly neutral |
| T18 Taylor Ward | BAL (seller) | 54-58 | 7% | 34% | 0.0 / 0.8 | -8, -3, +2 | +4 | roughly neutral |
| T19 Lars Nootbaar | ARI (buyer) | 59-53 | 55% |  | 0.4 / 0.0 | -17, -6, +7 | -8 | unfavorable (assumption-sensitive) |
| T19 Lars Nootbaar | STL (seller) | 55-57 | 8% |  | 0.0 / 0.4 | -7, +6, +17 | +10 | favorable (assumption-sensitive) |
| T20 Jo Adell | CLE (buyer) | 57-56 | 41% | 33% | 0.4 / 0.0 | -4, +3, +11 | +1 | roughly neutral |
| T20 Jo Adell | LAA (seller) | 43-69 | 0% |  | 0.0 / 0.4 | -11, -3, +4 | +1 | roughly neutral |
| T21 Luke Weaver | PIT (buyer) | 56-57 | 15% |  | 0.3 / 0.0 | -15, -7, +5 | -9 | unfavorable (assumption-sensitive) |
| T21 Luke Weaver | NYM (seller) | 47-66 | 0% |  | 0.0 / 0.3 | -5, +7, +15 | +10 | favorable (assumption-sensitive) |
| T22 Dustin May | MIL (buyer) | 69-42 | 100% |  | 0.6 / 0.0 | -19, -13, -5 | -19 | robustly unfavorable |
| T22 Dustin May | STL (seller) | 55-57 | 8% |  | 0.0 / 0.6 | +4, +13, +19 | +18 | robustly favorable |
| T23 Ryan Zeferjahn | CHC (buyer) | 63-49 | 95% | 93% | 0.2 / 0.2 | -40, -24, -8 | -23 | robustly unfavorable |
| T23 Ryan Zeferjahn | LAA (seller) | 43-69 | 0% |  | 0.2 / 0.2 | +8, +24, +40 | +23 | robustly favorable |
| T24 Jeff Hoffman | MIN (buyer) | 56-57 | 19% |  | 0.2 / 0.0 | -34, -24, -12 | -25 | robustly unfavorable |
| T24 Jeff Hoffman | TOR (seller) | 52-60 | 2% |  | 0.0 / 0.2 | +12, +24, +34 | +26 | robustly favorable |
| T25 Kris Bubic | LAD (buyer) | 69-43 | 100% | 100% | 0.3 / 0.0 | -1, +0, +2 | -3 | roughly neutral |
| T25 Kris Bubic | KC (seller) | 46-67 | 0% |  | 0.0 / 0.3 | -2, -0, +1 | +3 | roughly neutral |
| T26 Nathaniel Lowe | CLE (buyer) | 57-56 | 41% | 33% | 0.3 / 0.0 | -5, -2, +2 | -4 | roughly neutral |
| T26 Nathaniel Lowe | CIN (seller) | 53-58 | 1% |  | 0.0 / 0.3 | -2, +2, +5 | +6 | robustly favorable |

**Reading the table.**
- **Buyers usually look negative in surplus terms.** That is the deadline premium: contenders pay more than a win's market price because a win is worth more to them. A buyer's verdict therefore has to be judged against its own leverage and against other buyers.
- **Boston stands out.** Its net long-term cost per rest-of-season win (about $191M) is the highest of any buyer. Next come the White Sox–Castillo (about $148M), the Twins–Hoffman (about $143M) and the Dodgers–Skubal (about $86M). Most rental buyers paid about $20–55M per win (`results/tables/fig1_buyers_price_per_ros_win.csv`).

![Figure 1](results/figures/fig1_short_vs_long.png)

**Underlying indicators that moved verdicts** (Statcast, pitches before the trade date; pitchers' figures are allowed):

| Player | Surface line | Underlying | Implication |
|---|---|---|---|
| Foster Griffin (WSH→CLE) | 3.06 ERA, 129.1 IP | 4.09 FIP; .303 wOBA vs .313 xwOBA | A league-average-plus starter, not an ace; the market priced him that way |
| Connelly Early (BOS→WSH) | 3.44 ERA | 4.60 FIP; .324 wOBA vs .322 xwOBA | Sustainability risk on top of an arm-inflammation IL stint |
| Freddy Peralta (NYM→TB) | 4.99 ERA | .353 wOBA vs **.303 xwOBA**; 5.2% barrels | A genuine buy-low |
| Luis Castillo (SEA→CWS) | 5.06 ERA | 4.57 FIP; .337 xwOBA; career-low 19.6% K | A real decline; $22.75M guaranteed for 2027 |
| Clay Holmes (NYM→CHC) | 2.39 ERA before injury | .265 wOBA vs **.308 xwOBA** | ERA flattered; returning from a fractured fibula |
| Adley Rutschman (BAL→BOS) | 115 OPS+ | .340 wOBA vs .348 xwOBA; 14.1% K, 10.6% BB | The bat was real; health and price were the problems |
| Luis García Jr. (WSH→NYY) | 135 OPS+, 23 HR | .379 wOBA vs .356 xwOBA; 12.5% barrels | Mostly real, partly luck; selling near the peak was sensible |
| Liam Hicks (MIA→TB) | .360 wOBA | **.309 xwOBA**; 3.7% barrels | Miami sold high on contact quality, but four cheap controllable seasons remain valuable |

---

## 6. Historical sample (2014–2023): ex ante vs ex post

The 25 deadline trades were chosen to cover:
- successful and failed contender acquisitions;
- strong and weak prospect returns;
- trades where both sides benefited;
- trades whose reputations reversed.

All asset lists were verified against MLB transaction records. The two players to be named later (Ryan Cordell in 2016, Shane Baz in 2018) are included. Pre-trade ranks and contracts for every player are in `data/manual/research_hist_assets_A.csv` and `_B.csv`, each with a source URL and list date.

**Ex post definition.**
- **Realized value.** The WAR each asset produced *for the club that acquired it*, through the end of team control (through 2026 for prospects), valued at the price of a win minus salary.
- **Net.** What the buyer received minus what the traded-away assets produced for the seller.
- **What it misses.** Later flips: most importantly, Milwaukee using Lewis Brinson, the centerpiece of the Lucroy trade, to acquire Christian Yelich in 2018.

| Trade | Buyer odds | Ex ante buyer net $M | Ex post buyer net $M | Buyer WAR received / given | Buyer made playoffs | Illustrates |
|---|---|---|---|---|---|---|
| H01 2014 Andrew Miller (BOS→BAL) | 83% | -6 | -99 | 1.0 / 14.0 | yes | seller prospect win; less-publicized |
| H02 2014 David Price (TB→DET) | 84% | -53 | -70 | 5.3 / 12.7 | yes | criticized initially then successful (TB) |
| H03 2015 Johnny Cueto (CIN→KC) | 99% | -16 | +16 | 0.3 / -1.1 | yes | successful contender rental; prospects underdelivered |
| H04 2015 David Price (DET→TOR) | 49% | -51 | -84 | 2.5 / 16.0 | yes | rental ace sold by fringe contender |
| H05 2015 Carlos Gómez (MIL→HOU) | 92% | -15 | -149 | 0.2 / 18.8 | yes | buyer sacrificed excessive future value |
| H06 2016 Aroldis Chapman (NYY→CHC) | 99% | -84 | -124 | 1.2 / 18.3 | yes | both benefited; fringe contender sold |
| H07 2016 Andrew Miller (NYY→CLE) | 96% | -64 | +18 | 4.6 / 0.7 | yes | successful contender acquisition; prospects underdelivered |
| H08 2016 Rich Hill (OAK→LAD) | 85% | -24 | -57 | 1.3 / 7.7 | yes | sign-and-flip; both benefited |
| H09 2016 Jonathan Lucroy (MIL→TEX) | 88% | -54 | +8 | 1.7 / -0.3 | yes | praised initially then disappointing (TEX); top prospect did not fulfill expectations |
| H10 2016 Mark Melancon (PIT→WSH) | 99% | -23 | -47 | 1.2 / 7.1 | yes | seller win; buyer sacrificed future value |
| H11 2017 José Quintana (CWS→CHC) | 12% | -26 | -142 | 2.6 / 17.1 | yes | seller prospect win; buyer sacrificed excessive future value |
| H12 2017 Sonny Gray (OAK→NYY) | 94% | -21 | -7 | 1.2 / 1.4 | yes | expensive acquisition underperformed; praised initially |
| H13 2017 Yu Darvish (TEX→LAD) | 100% | -29 | +27 | 0.5 / -1.9 | yes | expensive rental underperformed in October |
| H14 2017 Justin Verlander (DET→HOU) | 100% | -19 | +64 | 15.5 / 1.9 | yes | successful contender acquisition; prospects underdelivered |
| H15 2018 Manny Machado (BAL→LAD) | 78% | -27 | -30 | 2.6 / 5.9 | yes | rental star; top prospect did not fulfill expectations |
| H16 2018 Chris Archer (TB→PIT) | 5% | -48 | -149 | 1.2 / 18.1 | no | expensive acquisition underperformed; buyer sacrificed excessive future value |
| H17 2019 Marcus Stroman (TOR→NYM) | 3% | -0 | +11 | 1.0 / 0.2 | no | fringe buyer of controllable SP |
| H18 2021 Max Scherzer (WSH→LAD) | 99% | -61 | -4 | 10.1 / 10.0 | yes | seller rebuild trade; mixed |
| H19 2021 Javier Báez (CHC→NYM) | 54% | -9 | -164 | 3.6 / 18.0 | no | seller prospect win (long horizon) |
| H20 2021 Adam Frazier (PIT→SD) | 92% | +2 | +13 | 1.0 / 0.3 | no | sell-high on a career year |
| H21 2022 Juan Soto (WSH→SD) | 72% | -111 | -257 | 6.6 / 29.2 | yes | seller rebuild trade; seller prospect win |
| H22 2022 Christian Vázquez (BOS→HOU) | 100% | -6 | -138 | -0.1 / 13.0 | yes | both benefited; catcher analog |
| H23 2022 José Quintana (PIT→STL) | 73% | -15 | -20 | 2.1 / 3.8 | yes | sign-and-flip |
| H24 2023 Jordan Montgomery (STL→TEX) | 93% | -6 | +16 | 2.2 / 1.1 | yes | successful contender rental |
| H25 2023 Michael Lorenzen (DET→PHI) | 66% | -13 | -10 | -0.1 / 0.8 | yes | sign-and-flip |

![Figure 2](results/figures/fig2_analogs_dumbbell.png)

**Patterns.**
- **Who won.** In 17 of 25 trades, the buyer received less realized value than it gave up. Realized seller gains (mean +$55M) exceeded the framework's ex ante expectation (+$30M), partly because the sample over-represents famous, lopsided trades.
- **Champions appear on both sides of the ledger.** The 2016 Cubs (Chapman), 2015 Royals (Cueto), 2017 Astros (Verlander), 2022 Astros (Vázquez) and 2023 Rangers (Montgomery) all won the World Series. Their trades range from large realized losses (Gleyber Torres produced 15.9 WAR for the Yankees) to large gains (Verlander).
- **Secondary pieces matter.** Several of the biggest realized seller values came from players outside the Top 100, alongside Top-100 hits like Gleyber Torres (No. 24) and Dylan Cease (No. 63):
  - Wilyer Abreu (Houston No. 30; 13.5 WAR for Boston)
  - Josh Hader (Houston No. 14; 10.3 WAR)
  - Matt Boyd (Toronto No. 11; 9.2 WAR)
  - Frankie Montas (Dodgers No. 8; 7.5 WAR)
  - Willy Adames (Detroit No. 3; 7.5 WAR)
- **Rebuild sell-offs span the outcome range.** The 2021 Max Scherzer–Trea Turner trade returned roughly equal realized WAR to each side (10.0 vs 10.1). The 2022 Juan Soto–Josh Bell trade became the largest realized seller win in the sample: 29.2 WAR to the selling club through 2026.

---

## 7. Backtest and validation

| Check | Result | Interpretation |
|---|---|---|
| Rank agreement, buyers (market view) | Spearman ρ = 0.13 (90% bootstrap CI −0.23 to 0.47), n = 25 | Weak; not distinguishable from zero |
| Rank agreement, buyers (context view) | ρ = 0.15 (−0.20 to 0.49) | Same |
| Rank agreement, sellers | ρ = 0.20 (−0.16 to 0.55) | Same |
| Sign agreement, buyers | 72% vs 68% for a naive "buyers always lose" rule | Barely better than the base rate |
| Leave-one-trade-out ρ (buyers) | 0.01 to 0.22 | No single trade drives the result |
| Mean net (buyers): ex ante vs ex post | −$31M vs −$55M | The framework does not overstate the seller advantage in this sample |

**Prospect-tier calibration** (realized surplus vs assumed central value, 67 prospects; leave-one-trade-out ranges):

| Tier | Prospects | Mean assumed $M | Mean realized $M | Median realized $M | Share > $1M | Realized / assumed | LOO min | LOO max |
|---|---|---|---|---|---|---|---|---|
| P1 | 7 | 57.2 | 47.9 | 25.1 | 57% | 0.84 | 0.63 | 0.98 |
| P2 | 5 | 34.4 | 29.2 | 28.3 | 80% | 0.85 | 0.65 | 1.01 |
| P3 | 13 | 23.8 | 22.4 | 0.0 | 46% | 0.94 | 0.57 | 1.10 |
| P4 | 12 | 11.4 | 34.6 | 0.4 | 42% | 3.05 | 1.80 | 3.51 |
| P5 | 11 | 4.6 | 14.4 | 0.1 | 36% | 3.15 | 1.90 | 4.19 |
| P6 | 9 | 3.1 | 23.1 | 0.0 | 44% | 7.52 | 3.61 | 8.71 |
| P7 | 10 | 0.9 | -0.4 | 0.0 | 10% | -0.41 | -1.87 | 1.13 |

**What this means.**
1. **Is the framework predictive?** No. Outcome variance is enormous: the median realized prospect value is $0, while the top few return $50–145M. The framework is a way to weigh expected value and downside at the time of a decision, not a forecaster.
2. **Does it overvalue prospects?** Top-100 values are roughly calibrated (0.84–0.94). Ranked prospects outside the Top 100 (P4–P6) realized 3–7.5 times their assumed value, while unranked ones (P7) returned less than nothing on average. A few famous hits (Abreu, Hader, Boyd) drive the P4–P6 result, in a sample chosen partly *because* those trades became famous. The tiers are not recalibrated. If lower-ranked prospects are undervalued, buyers who gave them up look worse, not better.
3. **Does it favour buyers or sellers?** It rates most buyers negative and most sellers positive. That is the economics of a deadline premium, and realized seller gains were larger still.
4. **Is the sample big enough?** It does not support a predictive-accuracy claim. Treat this as a structured retrospective with sensitivity analysis.

---

## 8. Historical analog matching

**Features** (acquirer's view, all measured on the trade date):
- seasons of control after the trade season
- the headline player's projected WAR, age, and position group (with a categorical penalty)
- buyer and seller playoff odds
- package value in WAR-equivalents (log-scaled)
- whether the headline player was on the injured list

Features are standardized and combined in a weighted Euclidean distance (weights in `src/tdl/analogs.py`). Stability is the share of 200 random weight perturbations (each weight ×0.5–1.5) in which an analog stays in the top five.

| 2026 trade | Five nearest historical analogs (closest first) | Median distance |
|---|---|---|
| T01 Tarik Skubal | H13 (Darvish 2017); H02 (Price 2014); H04 (Price 2015); H03 (Cueto 2015); H05 (Gómez 2015) | 1.87 |
| T02 Adley Rutschman | H09 (Lucroy 2016); H05 (Gómez 2015); H02 (Price 2014); H08 (Hill 2016); H06 (Chapman 2016) | 2.80 |
| T03 Foster Griffin | H25 (Lorenzen 2023); H24 (Montgomery 2023); H19 (Báez 2021); H17 (Stroman 2019); H23 (Quintana 2022) | 1.83 |
| T04 Luis García Jr. | H20 (Frazier 2021); H22 (Vázquez 2022); H19 (Báez 2021); H24 (Montgomery 2023); H01 (Miller 2014) | 1.94 |
| T05 Connelly Early | H16 (Archer 2018); H11 (Quintana 2017); H12 (Gray 2017); H17 (Stroman 2019); H07 (Miller 2016) | 5.18 |
| T06 Marcelo Mayer | H16 (Archer 2018); H11 (Quintana 2017); H17 (Stroman 2019); H12 (Gray 2017); H20 (Frazier 2021) | 6.24 |
| T07 Clay Holmes | H08 (Hill 2016); H23 (Quintana 2022); H10 (Melancon 2016); H25 (Lorenzen 2023); H24 (Montgomery 2023) | 2.44 |
| T08 Luis Castillo | H23 (Quintana 2022); H25 (Lorenzen 2023); H10 (Melancon 2016); H24 (Montgomery 2023); H01 (Miller 2014) | 1.58 |
| T09 José Soriano | H17 (Stroman 2019); H16 (Archer 2018); H11 (Quintana 2017); H04 (Price 2015); H02 (Price 2014) | 1.45 |
| T10 Freddy Peralta | H24 (Montgomery 2023); H25 (Lorenzen 2023); H23 (Quintana 2022); H10 (Melancon 2016); H01 (Miller 2014) | 1.23 |
| T11 Kevin Gausman | H24 (Montgomery 2023); H23 (Quintana 2022); H25 (Lorenzen 2023); H10 (Melancon 2016); H13 (Darvish 2017) | 1.69 |
| T12 Casey Mize | H25 (Lorenzen 2023); H17 (Stroman 2019); H23 (Quintana 2022); H19 (Báez 2021); H24 (Montgomery 2023) | 2.12 |
| T13 Robbie Ray | H23 (Quintana 2022); H25 (Lorenzen 2023); H17 (Stroman 2019); H24 (Montgomery 2023); H19 (Báez 2021) | 2.04 |
| T14 Liam Hicks | H12 (Gray 2017); H20 (Frazier 2021); H07 (Miller 2016); H22 (Vázquez 2022); H09 (Lucroy 2016) | 3.55 |
| T15 Luis Arraez | H19 (Báez 2021); H20 (Frazier 2021); H25 (Lorenzen 2023); H22 (Vázquez 2022); H01 (Miller 2014) | 1.72 |
| T16 Daulton Varsho | H19 (Báez 2021); H20 (Frazier 2021); H25 (Lorenzen 2023); H22 (Vázquez 2022); H24 (Montgomery 2023) | 1.73 |
| T17 Heliot Ramos | H20 (Frazier 2021); H12 (Gray 2017); H07 (Miller 2016); H22 (Vázquez 2022); H19 (Báez 2021) | 2.99 |
| T18 Taylor Ward | H19 (Báez 2021); H25 (Lorenzen 2023); H17 (Stroman 2019); H20 (Frazier 2021); H24 (Montgomery 2023) | 2.56 |
| T19 Lars Nootbaar | H20 (Frazier 2021); H19 (Báez 2021); H25 (Lorenzen 2023); H22 (Vázquez 2022); H01 (Miller 2014) | 1.95 |
| T20 Jo Adell | H19 (Báez 2021); H20 (Frazier 2021); H25 (Lorenzen 2023); H17 (Stroman 2019); H01 (Miller 2014) | 2.23 |
| T21 Luke Weaver | H17 (Stroman 2019); H25 (Lorenzen 2023); H23 (Quintana 2022); H01 (Miller 2014); H19 (Báez 2021) | 2.17 |
| T22 Dustin May | H01 (Miller 2014); H24 (Montgomery 2023); H25 (Lorenzen 2023); H10 (Melancon 2016); H23 (Quintana 2022) | 1.32 |
| T23 Ryan Zeferjahn | H12 (Gray 2017); H07 (Miller 2016); H16 (Archer 2018); H20 (Frazier 2021); H01 (Miller 2014) | 3.37 |
| T24 Jeff Hoffman | H25 (Lorenzen 2023); H23 (Quintana 2022); H17 (Stroman 2019); H01 (Miller 2014); H10 (Melancon 2016) | 2.20 |
| T25 Kris Bubic | H24 (Montgomery 2023); H01 (Miller 2014); H25 (Lorenzen 2023); H22 (Vázquez 2022); H08 (Hill 2016) | 2.79 |
| T26 Nathaniel Lowe | H19 (Báez 2021); H25 (Lorenzen 2023); H22 (Vázquez 2022); H01 (Miller 2014); H20 (Frazier 2021) | 1.96 |

**Where matching fails.**
- **Swaps of young controllable players** (Early–Mead, Mayer): no historical deadline trade is close, with median distance 5–6 against about 2 elsewhere.
- **The Castillo salary transfer:** its analogs share role and timing but not the negative contract.
- **Controllable catchers and relievers** (Hicks, Zeferjahn): no close twin.

For these trades, the analogs are context, not evidence.

---

## 9. Case study — Detroit trades Tarik Skubal (seller's decision)

**The trade (Aug 2).**
- **Detroit received:** OF Zyhir Hope (MLB No. 25; LAD No. 5); RHP River Ryan (MLB No. 68; LAD No. 7); RHP Brady Smith (LAD No. 17).
- **Pipeline's view:** in its deadline-night ranking of every prospect who changed organizations, MLB Pipeline put Hope **1st** and Ryan **5th**.
- **What Detroit gave up:** Skubal was in his final year before free agency, on a record $32M arbitration salary.

**Rationale (Detroit's view).**
1. **The marginal value of Skubal's remaining starts was modest for this club.**
   - Detroit entered August 2 at 53-58 with a +52 run differential.
   - Playoff odds were 27% (simulation and FanGraphs) and 32% by ZiPS.
   - Skubal projected for 1.36 WAR over his remaining starts (2.79 ERA, 2.60 FIP, 31% K, 3.7% BB, .269 xwOBA allowed).
   - At Detroit's leverage (9.3 points of playoff probability per win), that is about 12–13 points of playoff probability. Meaningful, not decisive.
2. **The alternative to trading was, at best, one compensation pick.**
   - MLB.com framed it as "possibly at the end of the first round".
   - Detroit, a revenue-sharing recipient, was about $1M over the luxury-tax threshold after the July 30 Jake Rogers trade (MLB Trade Rumors, July 22 and August 2). Staying over would have pushed the pick to after Round 4. MLB Trade Rumors put the slot values at about $3.2M (end of Round 1) and about $0.6M (after Round 4).
   - The alternative is valued at $6M central, which is generous to keeping him, and stress-tested at $15M.
3. **The return was two Top-100 prospects plus a third arm.** It included a nearly MLB-ready, controllable starter, which was exactly what Detroit was reported to be seeking. Central value: $107.5M.

**Evidence for.**
- Market net +$96M (unfavourable case +$69M); context net +$104M.
- Selling loses only if a postseason berth is worth about **$880M**, far above any published estimate.
- The verdict holds in all 22 single-assumption scenarios. The lowest is +$50M, with every prospect valued at half.
- In the browser model it turns negative only if prospects are worth a quarter of their published values **and** a berth is worth $400M at the same time.

**Evidence against (strongest counterarguments).**
- **ZiPS saw a larger cost.** It estimated Detroit's deadline moves (Skubal, Mize and Rogers together) cut its playoff odds from 32.2% to 9.9% and its title odds from 3.2% to 0.3%. Valuing all 22 points at a $150M berth (about $33M) still leaves selling strongly positive.
- **Credibility.** Selling a two-time Cy Young winner while 2.5 games out carries a cost with players and fans. MLB Pipeline called the trade "pretty polarizing".
- **Health cuts both ways.** Skubal had elbow surgery in May, which raises the buyer's risk and lowers the value of keeping him for an extension.

**Historical analogs** (both featured trades; Boston's are discussed in Section 10).

| 2026 trade | Analog | Distance | Stability | Largest difference | Buyer net ex ante $M | Buyer net ex post $M | Seller net ex post $M |
|---|---|---|---|---|---|---|---|
| T01 | H13 2017 Yu Darvish (TEX→LAD) | 1.49 | 100% | pkg_war | -29 | +27 | -27 |
| T01 | H02 2014 David Price (TB→DET) | 1.59 | 100% | seller_p | -53 | -70 | +58 |
| T01 | H04 2015 David Price (DET→TOR) | 1.87 | 96% | buyer_p | -51 | -84 | +84 |
| T01 | H03 2015 Johnny Cueto (CIN→KC) | 1.88 | 94% | pkg_war | -16 | +16 | -16 |
| T01 | H05 2015 Carlos Gómez (MIL→HOU) | 2.08 | 74% | seller_p | -15 | -149 | +149 |
| T02 | H09 2016 Jonathan Lucroy (MIL→TEX) | 2.34 | 100% | injured | -54 | +8 | -8 |
| T02 | H05 2015 Carlos Gómez (MIL→HOU) | 2.76 | 92% | injured | -15 | -149 | +149 |
| T02 | H02 2014 David Price (TB→DET) | 2.80 | 100% | injured | -53 | -70 | +58 |
| T02 | H08 2016 Rich Hill (OAK→LAD) | 2.86 | 60% | age | -24 | -57 | +57 |
| T02 | H06 2016 Aroldis Chapman (NYY→CHC) | 2.90 | 50% | injured | -84 | -124 | +124 |

- **What happened:** for Detroit's trade (T01), the seller came out ahead in three of five analogs.
  - Tampa Bay, via Adames and Smyly.
  - Detroit's own 2015 Price sale, which got more from **Matt Boyd** (9.2 WAR) than from headliner **Daniel Norris** (6.6).
  - Milwaukee, via **Josh Hader**.
  - The two failures (Cueto 2015, Darvish 2017) were packages in which every piece stalled.
- **Lesson.** Returns are high-variance and the hit is often not the headliner, so the number of credible bets matters.
- **Where the comparison breaks down.** Skubal is better than any analog pitcher at the time of his trade, and Detroit was closer to contention than most analog sellers.

**Verdict.** Given what Detroit knew on August 2, selling dominated holding under every plausible valuation of a postseason berth.

---

## 10. Case study — Boston acquires Adley Rutschman (buyer's decision)

**The trade (Aug 3).**
- **Boston received:** C Adley Rutschman, C Jake Rogers and cash.
- **Boston gave up:**
  - RHP Anthony Eyanson (MLB No. 49; BOS No. 2)
  - RHP Kyson Witherspoon (BOS No. 4; 2025 No. 15 overall pick)
  - OF Enddy Azocar (BOS No. 5)
  - C Carlos Narváez (MLB catcher; sixth in 2025 AL Rookie of the Year voting)
  - a player to be named later
- **Pipeline's view:** Eyanson, Witherspoon and Azocar ranked **3rd, 10th and 12th** among prospects traded at the deadline. The Dodgers' Skubal package ranked 1st, 5th and 14th.

**Rationale (Boston's view).**
- Boston's catchers ranked 20th in OPS (.615) and last in home runs.
- Rutschman's bat was real: .340 wOBA vs .348 xwOBA, 115 OPS+, 37% caught stealing.
- Boston was 60-51 and 23-3 since July 2.

**Evidence against the rationale.**
1. **Timing and health.** Rutschman was on the injured list with left wrist inflammation, his third stint of 2026, and had played 157 of 264 possible games across 2025–26. Boston's front office declined to give a timetable until its own medical staff had examined him.
2. **Little regular-season leverage.**
   - Boston was already 82% (FanGraphs, Aug 2), 92% (ZiPS) or 94% (simulation) to make the playoffs.
   - Rutschman's projected 0.57 rest-of-season WAR, net of Narváez, adds about one point of playoff probability.
   - ZiPS credited *all* of Boston's deadline additions with +4.5 points of playoff odds and +1.7 points of title odds.
   - The October series model (`src/tdl/postseason.py`) puts Rutschman's own effect at +0.5 to +1.3 points of title odds. At those rates the trade breaks even only if a title is worth $6–15B.
3. **Short control.** One arbitration season (2027, an estimated ~$12M) is the main future value. Rutschman's total surplus to Boston is $18.7M central ($10.4–26.9M).
4. **The price.**
   - Outgoing surplus is $92.9M central: Narváez $28.4M, Eyanson $37M, Azocar $16M, Witherspoon $11M, PTBNL $0.5M.
   - That is **4.8 times** what Boston acquired, and still 3.1 times with every prospect valued at half.
   - Net: market −$73M (favourable −$31M; unfavourable −$109M); context −$77M.
   - The break-even berth value is about **$7.5B**.

**Sensitivity.**
- The verdict holds in all 22 scenarios; the best case is −$45M.
- Valuing Narváez at zero still leaves −$52M.
- In the browser model, Boston's purchase stays negative in every combination tested.

**Strongest counterarguments.**
- **2027 and an extension window.** A healthy Rutschman is an above-average catcher for 2027, but that season is already in the valuation.
- **Division-rival denial.** Keeping him from the Yankees or Rays has some value, but not tens of millions.
- **Boston's farm depth.** This is the most legitimate argument, but the package included the system's best pitcher and its MLB catcher.

**Historical analogs.**
- **Matches:** Lucroy 2016 (closest; a catcher with 1.4 seasons of control bought by a contender for a top-prospect package), Gómez 2015, Price 2014, Hill 2016, Chapman 2016. Distances are larger than for most trades (2.3–2.9) because no analog combined a catcher, an injury and 1.4 seasons of control.
- **What happened:**
  - Texas got 1.2 WAR from Lucroy, who declined sharply in 2017, and lost the 2016 ALDS.
  - Houston got −0.2 WAR from Gómez and gave up Hader, Domingo Santana, Adrian Houser and Brett Phillips.
  - Four of the five buyers gave up substantially more realized value than they received.
  - Texas's ledger is the exception (+$8M) only because Brinson busted in Milwaukee, which then flipped him for Christian Yelich.

**Verdict.** The target was sensible. Buying an injured catcher with one year of control at a Skubal-level prospect price, when the club was already a near-certain playoff team, was not.

---

## 11. Every other trade, briefly

| Trade | Verdict (buyer / seller) | Why |
|---|---|---|
| **Dodgers acquire Tarik Skubal from the Tigers** (the buyer's side of Section 9) | Robustly unfavorable (−$118M; range −$171M to −$64M) / robustly favorable | The Dodgers were a 100% playoff team, so regular-season leverage gives Skubal's starts almost no value; what they bought was October. The series model puts an ace's effect at +4.7 to +11.3 points of title odds, and ZiPS credited the Dodgers' whole deadline with +3.3 points. Breaking even needs a title worth roughly $1.0–2.5B (series model) or $3.6B (ZiPS). That is a high bar, but what a championship is worth to the sport's highest-revenue club is a judgment this framework cannot settle, so the verdict is reported rather than featured. |
| **Cubs acquire Clay Holmes and Tyrone Taylor from the Mets** | Robustly unfavorable (−$40M; range −$58M to −$22M) / robustly favorable | The No. 63 overall prospect went for a starter returning from a fractured fibula whose .265 wOBA allowed was flattering (.308 xwOBA). His $12M 2027 option was asymmetric: he keeps it only if he pitches poorly. |
| **White Sox acquire Luis Castillo from the Mariners** | Robustly unfavorable (−$31M) / robustly favorable | The White Sox absorbed the rest of 2026 plus $22.75M for 2027 on a 33-year-old with a 4.57 FIP, covered Seranthony Domínguez's salary, and gave up their No. 15 prospect. This is the least assumption-sensitive negative in the set (−$35M to −$28M). |
| **Twins acquire Jeff Hoffman from the Blue Jays** | Robustly unfavorable (−$25M) / robustly favorable | Two ranked arms (Nos. 7 and 17) for a reliever with $11M owed for 2027. About $143M of long-term value per rest-of-season win. |
| **Cubs acquire Ryan Zeferjahn from the Angels** | Robustly unfavorable (−$23M) / robustly favorable | A former top prospect (Moisés Ballesteros, the Cubs' No. 1 prospect entering 2026) and their No. 18 prospect for a reliever. Zeferjahn's control through 2030 is real value, but not enough. |
| **Brewers acquire Dustin May and JoJo Romero from the Cardinals** | Robustly unfavorable (−$19M) / robustly favorable | Milwaukee was already a near-certain playoff team, so rest-of-season wins added little playoff probability; the price was two top-15 outfield prospects. |
| **Padres acquire Robbie Ray / Casey Mize** | Ray robustly unfavorable (−$28M); Mize unfavorable, assumption-sensitive (−$10M) | San Diego was the right kind of club to buy: a bubble team whose odds ZiPS raised by 8.6 points. Ray's price (San Diego's No. 4 and No. 9 prospects for a 34-year-old with an 11% walk rate) is the less defensible half. |
| **Astros / Cubs / Rays buy rentals (Varsho, Gausman, Peralta)** | Robustly unfavorable (−$20M / −$18M / −$18M) | Standard deadline premiums. Tampa Bay's Peralta buy-low (.303 xwOBA allowed against a 4.99 ERA) is smarter than the number suggests, because the framework does not credit a near-certain club's division and bye leverage. |
| **Rays acquire Liam Hicks from the Marlins** | Robustly favorable (+$34M) / robustly unfavorable | Four cheap controllable seasons of a catcher-capable bat outweigh three organization 16th–27th prospects, even after the xwOBA adjustment. |
| **Nationals–Red Sox swap Connelly Early for Curtis Mead** | Washington favorable, assumption-sensitive (+$35M; +$17M to +$53M) / Boston the reverse | A 24-year-old left-handed starter controlled through 2031 for a 25-year-old infielder with strong 2026 contact quality (.359 xwOBA). The risks are Early's arm (IL at the time) and a 4.60 FIP; no close historical analog exists. |
| **Guardians acquire Foster Griffin from the Nationals** | Roughly neutral both sides | Selling a one-year signing with low single-digit playoff odds was right. The modest return fit Griffin's 4.09 FIP rather than his 3.06 ERA. The closest analog is Detroit's 2023 Michael Lorenzen sign-and-flip. |
| **Yankees acquire Luis García Jr. from the Nationals** | Roughly neutral both sides | A sensible sell-high (.379 wOBA vs .356 xwOBA) with quantity over quality in return. The closest analog is Pittsburgh's 2021 Adam Frazier sale. |
| **D-backs acquire Lars Nootbaar / Pirates acquire Luke Weaver** | Buyers unfavorable and sellers favorable, both assumption-sensitive (Nootbaar −$8M / +$10M; Weaver −$9M / +$10M) | Fair-to-rich prices for 1.4 seasons of a corner outfielder and a reliever. The Mets covered most of Weaver's money, which kept the Pirates' cost down. |
| **Phillies acquire Luis Arraez; Yankees acquire Heliot Ramos; Mariners acquire Taylor Ward** | Arraez buyer −$7M (assumption-sensitive); Ramos buyer +$10M (assumption-sensitive); Ward neutral | Ramos's three-plus years of control make the Yankees' side favorable in the central case. |
| **Guardians acquire Jo Adell and Nathaniel Lowe; Dodgers acquire Kris Bubic; Blue Jays acquire José Soriano; Giants acquire Marcelo Mayer** | Mostly neutral or assumption-sensitive | Small effects relative to their ranges: Toronto's controllable-starter bet on Soriano (−$15M) depends on how much one trusts his 3.29 ERA (.321 xwOBA allowed). |

---

## 12. Sensitivity: what could change the verdicts

Context-adjusted net value ($M), one assumption changed at a time:

| Scenario | T01 DET | T02 BOS | T07 CHC | T08 CWS | T14 TB | T22 MIL | T24 MIN |
|---|---|---|---|---|---|---|---|
| Base case | +104 | -77 | -40 | -31 | +34 | -19 | -25 |
| Prospect values x0.5 | +50 | -45 | -22 | -28 | +41 | -12 | -16 |
| Prospect values x1.5 | +158 | -109 | -58 | -35 | +26 | -26 | -34 |
| $/WAR -20% | +83 | -62 | -33 | -31 | +23 | -16 | -23 |
| $/WAR +20% | +126 | -93 | -47 | -32 | +44 | -22 | -28 |
| Discount rate 0% | +104 | -81 | -40 | -32 | +44 | -19 | -26 |
| Discount rate 15% | +104 | -76 | -40 | -31 | +29 | -19 | -25 |
| Pitchers: ERA-based only | +104 | -77 | -40 | -31 | +34 | -19 | -28 |
| Pitchers: FIP-based only | +104 | -77 | -40 | -31 | +34 | -19 | -23 |
| Hitters: results only (no xwOBA) | +104 | -83 | -40 | -31 | +52 | -19 | -25 |
| Hitters: xwOBA-based only | +104 | -72 | -40 | -31 | +16 | -19 | -25 |
| Half regression to the mean | +103 | -76 | -40 | -32 | +35 | -19 | -25 |
| Double regression to the mean | +105 | -79 | -40 | -30 | +32 | -19 | -26 |
| Playoff berth worth $150M | +93 | -77 | -39 | -30 | +34 | -19 | -24 |
| Playoff berth worth $300M | +74 | -75 | -36 | -29 | +34 | -19 | -22 |
| Steeper aging after 30 | +104 | -76 | -40 | -32 | +32 | -19 | -26 |
| No aging gains before 27 | +104 | -77 | -40 | -31 | +34 | -19 | -25 |
| Rutschman misses 0 more games | +104 | -77 | -40 | -31 | +34 | -19 | -25 |
| Rutschman misses 30 more games | +104 | -78 | -40 | -31 | +34 | -19 | -25 |
| Rutschman 2027 salary $14M | +104 | -79 | -40 | -31 | +34 | -19 | -25 |
| Narváez valued at zero | +104 | -52 | -40 | -31 | +34 | -19 | -25 |
| Detroit QO pick worth $15M | +95 | -77 | -40 | -31 | +34 | -19 | -25 |
| Playoff odds calibrated to ZiPS | +104 | -77 | -40 | -30 | +34 | -19 | -25 |

![Figure 3](results/figures/fig3_sensitivity.png)

**What would reverse the featured calls?**
- **Detroit:** a postseason berth worth roughly $880M, or prospects worth about a quarter of their sourced value combined with a $400M berth.
- **Boston:** Rutschman's value roughly quadrupled. Nothing in the deadline-day evidence supports that.

---

## 13. Retrospective (post-deadline information; not used in any verdict)

| Trade | Player | New club | bWAR after trade (2026) | Realized surplus $M |
|---|---|---|---|---|
| T01 | Tarik Skubal | LAD | 1.94 | +11.7 |
| T02 | Adley Rutschman | BOS | 0.63 | +4.8 |
| T02 | Jake Rogers | BOS | 0.20 | +1.3 |
| T02 | Carlos Narváez | BAL | -0.55 | -6.4 |
| T07 | Clay Holmes | CHC | 0.20 | -1.8 |
| T07 | Tyrone Taylor | CHC | 0.87 | +8.6 |
| T08 | Luis Castillo | CWS | -0.92 | -18.0 |
| T08 | Seranthony Domínguez | SEA | 0.58 | +3.3 |
| T14 | Liam Hicks | TB | 0.65 | +7.0 |
| T22 | Dustin May | MIL | -0.27 | -6.7 |
| T22 | JoJo Romero | MIL | 0.18 | +0.7 |
| T24 | Jeff Hoffman | MIN | 0.65 | +3.4 |

**Season outcomes (MLB Stats API).**
- **Detroit** went 22-28 after August 2, finished 76-86, and missed the playoffs by eight games. The sale did not cost it a berth, but the verdict would be the same had it surged.
- **The Dodgers** won 100 games and were swept by Milwaukee in the NLCS.
- **Boston** made the playoffs by seven games, so Rutschman's 0.63 WAR was not pivotal, and lost the Wild Card Series 0–2 to the Yankees. The verdict would be the same had Boston won the World Series.
- **Milwaukee** won the World Series over Tampa Bay. Its May–Romero purchase still scores as unfavorable, which is the point: decision quality and outcome are different questions.

---

## 14. Limitations

- **Projections.** The project uses its own Marcel-style projections, not ZiPS or Steamer. They miss pitch characteristics, scouting and medical information. The backtest's classic failure is Tyler Glasnow: projected at 0.2 WAR a season when traded, he produced 8.6 WAR for Tampa Bay.
- **Playoff simulation.** It has no roster or projection information. It diverges from FanGraphs and ZiPS for clubs like Washington, Baltimore and the White Sox; a ZiPS-calibrated option is built into the app.
- **Prospect tiers.** Organization ranks vary in meaning across systems; the Dodgers' No. 17 is not Detroit's No. 17. FanGraphs' Future Value grades on each trade date would be better, but they are not openly archived.
- **Relievers.** The market pays relievers more per WAR than starters; reliever values here are probably conservative.
- **Ex post accounting.** It ignores later flips and uses Baseball-Reference WAR.
- **Historical sample.** 25 hand-picked trades cannot validate a model.
- **Unverified fields.** A few pre-arbitration salaries and several cash amounts are marked unverified in the research tables. None changes a featured verdict.

---

## 15. Sources

All sources were accessed November–December 2026. Publication times are UTC.

**2026 transactions and contemporaneous coverage (ex ante)**

- **MLB Stats API.** https://statsapi.mlb.com/api/v1/ (transactions June 15–August 4, 2026; standings by date).
- **MLB.com deal tracker.** "MLB Trade Deadline 2026 transaction tracker", 2026-08-04 01:13. https://www.mlb.com/news/mlb-trade-deadline-2026-deal-tracker
- **Per-trade coverage.** MLB.com articles for every trade, listed with publication timestamps in `data/manual/trades_2026.csv` and in the app's trade pages. Highlights:
  - "Tarik Skubal traded from Tigers to Dodgers for three prospects", 2026-08-02 16:03. https://www.mlb.com/news/tarik-skubal-traded-from-tigers-to-dodgers-for-three-prospects
  - "Adley Rutschman traded from Orioles to Red Sox" (Ian Browne), 2026-08-04 01:05. https://www.mlb.com/news/adley-rutschman-red-sox-orioles-trade
  - "Orioles trade Adley Rutschman to Red Sox" (Jake Rill), 2026-08-04 00:39. https://www.mlb.com/news/orioles-trade-adley-rutschman-to-red-sox
- **MLB Pipeline.**
  - "Ranking the prospects traded at the 2026 Deadline", 2026-08-04 04:06. https://www.mlb.com/milb/news/ranking-the-prospects-traded-at-the-2026-deadline-mlb
  - "Prospects dealt at the 2026 Trade Deadline", 2026-08-04 05:32. https://www.mlb.com/milb/news/prospects-dealt-at-the-2026-trade-deadline
- **ZiPS.** Dan Szymborski, "ZiPSing Up the Trade Deadline: 2026 Edition", FanGraphs, 2026-08-04. https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2026-edition/
- **FanGraphs Playoff Odds** (Wayback captures):
  - August 1: https://web.archive.org/web/20260801141453/https://www.fangraphs.com/standings/playoff-odds/fg/div
  - August 2: https://web.archive.org/web/20260802195842/https://www.fangraphs.com/standings/playoff-odds/fg/div
- **MLB Trade Rumors** (Detroit's luxury-tax position and compensation-pick tiers):
  - 2026-07-22: https://www.mlbtraderumors.com/2026/07/tigers-trade-rumors-tarik-skubal-luxury-tax-compensation-pick.html
  - Skubal trade post, 2026-08-02: https://www.mlbtraderumors.com/2026/08/dodgers-to-acquire-tarik-skubal.html
- **Contracts.** Cot's Baseball Contracts (Wayback captures), MLB Trade Rumors, MLB.com, FanGraphs contract history. Per-player URLs and capture dates: `data/manual/research_contracts_2026.csv`.

**Performance data**
- Baseball-Reference WAR files (downloaded 2026-11-30): https://www.baseball-reference.com/data/war_daily_bat.txt and https://www.baseball-reference.com/data/war_daily_pitch.txt
- Baseball Savant Statcast search: https://baseballsavant.mlb.com/statcast_search

**Valuation research**

- **Prospect valuation (FanGraphs, 2026).** Ben Clemens, "Introducing an Updated Method for Prospect Valuation" and "The Details of Our New Prospect Valuation Methodology", FanGraphs, 2026-07-02.
  - https://blogs.fangraphs.com/introducing-an-updated-method-for-prospect-valuation/
  - https://blogs.fangraphs.com/the-details-of-our-new-prospect-valuation-methodology/
- **Prospect valuation (FanGraphs, 2018).** Craig Edwards, "An Update to Prospect Valuation", FanGraphs, 2018-11-12. https://blogs.fangraphs.com/an-update-to-prospect-valuation/
- **Prospect valuation (TPOP, 2018).** Kevin Creagh & Steve DiMiceli, "MLB Prospect Surplus Values: 2018 Updated Edition", The Point of Pittsburgh, 2018-02-19. https://thepointofpittsburgh.com/mlb-prospect-surplus-values-2018-updated-edition
- **Price of a win (2026).** Ben Clemens, "What Are Teams Paying For A Win In Free Agency? 2026 Edition", FanGraphs, 2026-02-24. https://blogs.fangraphs.com/what-are-teams-paying-for-a-win-in-free-agency-2026-edition/
- **Price of a win (history).** Matt Swartz, "The Recent History of Free-Agent Pricing", FanGraphs, 2017-07-11. https://blogs.fangraphs.com/the-recent-history-of-free-agent-pricing/
- **Top-100 outcomes.** J.J. Cooper, "How Good Is The Top 100 Prospects List At Identifying Future MLB Stars?", Baseball America, 2026-01-20. https://www.baseballamerica.com/stories/how-good-is-the-top-100-prospects-list-at-identifying-future-mlb-stars/
- **Deadline-prospect outcomes.** J.J. Cooper, "How Often Do Prospects Traded At The Deadline Become Successful MLB Players?", Baseball America, 2026-07-24. https://www.baseballamerica.com/stories/how-often-do-prospects-traded-at-the-deadline-become-successful-mlb-players/
- **Value of a postseason berth.** Vince Gennaro, "Estimating the Dollar Value of Players", SABR *Baseball Research Journal* 38(1), 2009. https://sabr.org/journal/article/estimating-the-dollar-value-of-players/
- **Postseason value of elite players.** Anthony Krautmann & James Ciecka, "The Postseason Value of an Elite Player to a Contending Team", *Journal of Sports Economics* 10(2), 2009. https://ideas.repec.org/a/sae/jospec/v10y2009i2p168-179.html
- **Qualifying offers.** "History of MLB qualifying offer decisions", MLB.com. https://www.mlb.com/news/history-of-mlb-qualifying-offer-decisions-c300602464

**Historical trades (2014–2023)**
- Trade records: MLB Stats API.
- Pre-trade rankings and contracts, each with a URL and list date: `data/manual/research_hist_assets_A.csv` and `data/manual/research_hist_assets_B.csv`, plus the notes files beside them.

---

## 16. Reproducing this report

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python src/run_pipeline.py        # first run downloads public data into data/raw/
.venv/bin/python src/report_tables.py       # Markdown tables
.venv/bin/python src/sync_report_tables.py  # refresh the tables embedded in this report
.venv/bin/python src/export_web.py          # web app data
.venv/bin/python -m pytest -q
cd web && npm install && npm run parity && npm run build
```
