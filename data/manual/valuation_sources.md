# Valuation inputs for a transparent trade-deadline framework: source review

Compiled 2026-11-30. Covers four questions: (1) how prospects turn out, by pre-trade ranking or grade, and what they are worth; (2) the free-agent price of a win ($/WAR); (3) qualifying-offer (QO) rules and amounts; (4) research on the win curve, on how much deadline deals move playoff odds, and on how deadline deals turned out.

## How to read this file

- Every number comes from a published source, with its publication date and data years. The only numbers I produced are in rows marked **derived**. Those are my arithmetic on published tables, and the method is stated each time.
- **Flag column.** **V** means I checked the number against the source text myself (the live page, a Wayback Machine copy, or the PDF). **S** means the number came from an automated page extraction and was not re-read line by line. Spot-check S numbers before you publish.
- **WAR flavors are not interchangeable.**
  - fWAR is FanGraphs WAR.
  - bWAR is Baseball-Reference WAR.
  - WARP is Baseball Prospectus WAR.
  - WAB/WSAB is Wins Above Bench, built from Win Shares Above Bench. Its baseline is higher than replacement level. Victor Wang used it in 2008.
  - "PV WAR" or "present-day WAR" (Edwards 2018) means WAR that has been discounted and reduced for arbitration salaries. It is a measure of surplus, not raw WAR.
- **Dollars.** Figures are nominal in the year of publication unless a row says otherwise. FanGraphs' 2026 $/WAR series is restated in **2025 dollars**, using a league-payroll index.
- **Year labels.**
  - FanGraphs $/WAR articles name an offseason by its later calendar year. "2026" means the 2025-26 offseason, which is contracts for the 2026 season.
  - MLB.com names a QO by the season just finished. "2026 ($23.15M)" means the offer made after the 2026 season, for 2027.

---

## Q1. Prospect outcome base rates and surplus values by pre-trade ranking/grade

### Q1 source table

| # | Source (author, outlet, title) | Published | Data / sample years | Tier definitions | Key numbers | Caveats | Flag | URL |
|---|---|---|---|---|---|---|---|---|
| 1 | Ben Clemens, FanGraphs, "Introducing an Updated Method for Prospect Valuation" + "The Details of Our New Prospect Valuation Methodology" | 2026-07-02 | BA Top 100 lists 2005–16 and FanGraphs lists 2017–18, converted to FV grades using today's grade distribution. Team-control outcomes for MLB debuts 2005–2020. Upgrade odds from 2019–23. $/WAR is the 2024–26 FA average. Sub-50 grades valued top-down using FanGraphs lists since 2019. | FanGraphs Future Value (FV) 35+ through 70, hitters and pitchers separately. "Star" = 2+ seasons of 4+ WAR during team control. | Surplus (2026 $) / undiscounted team-control WAR / star odds: 50 FV hitter $45M / 7.0 / 13.5%; 50 FV pitcher $33.5M / 5.0 / 7%; 45 FV hitter $14.5M / 2.5 / 3.5%; 40 FV hitter $5.5M / 0.75 / 0.8%. Full table in §1.2.1. Total value of graded minor leaguers is about $12B (range $10.5–13.75B). | 2026 dollars. Tiered $/WAR: about $7M per WAR for 0–1 WAR players, $8.5M for 1–2, $13M above 2. Net discount rate 7% (10% minus 3% annual growth in the cost of a win). Arbitration salaries set at 15/35/50/75% of the prior year's FA value. Calibration ranges: 70 FV $150–200M; 65 FV hitter $75–105M; 60 FV pitcher $60–78M; 40 FV $3–7M. Sub-50 values involve judgment calls ("most confident in the total"). Legacy ranks were mapped to FV with hindsight. A new CBA would require recalibration. | V | https://blogs.fangraphs.com/introducing-an-updated-method-for-prospect-valuation/ ; https://blogs.fangraphs.com/the-details-of-our-new-prospect-valuation-methodology/ |
| 2 | Craig Edwards, FanGraphs, "An Update to Prospect Valuation" | 2018-11-12 | BA Top 100 lists 1996–2010 (1990–95 excluded). WAR over 9 seasons, including the season of the ranking. | FV 50–70; position players (POS) and pitchers (P) separately. | 2018 $ at a flat $9M/WAR: 70 POS $112M; 70 P $85M; 65 POS $62M; 65 P $64M; 60 POS $55M; 60 P $60M; 55 POS $46M; 55 P $34M; 50 POS $28M; 50 P $21M. Bust rate (<1 PV WAR): 50 POS 51.5%, 50 P 58.1%. Star rate (>10 PV WAR): 50 POS 9.9%, 50 P 5.7%. Full table in §1.2.2. | The "WAR" columns are PV WAR: 8% discount plus arbitration haircuts of 3% (years 3–5), 15%, 32%, 48%, 72% (years 6–9). Means are far above medians (50 POS: mean 3.1 vs median 0.8). Clemens 2026 labels these values "2019 $". | V | https://blogs.fangraphs.com/an-update-to-prospect-valuation/ |
| 3 | Craig Edwards, FanGraphs, "Putting a Dollar Value on Prospects Outside the Top 100" | 2018-11-12 | BA lists 1999–2010 plus the 2010 WAR distribution; FanGraphs 2017–18 lists used to estimate risers. | FV 45+, 45, 40+, 40 (POS/P). | 2018 $ at $9M/WAR: 45+ POS $8M (0.9 PV WAR); 45+ P $6M (0.7); 45 POS $6M (0.7); 45 P $4M (0.4); 40+ POS $4M (0.4); 40+ P $3M (0.3); 40 POS $2M (0.2); 40 P $1M (0.1). | A back-of-envelope, top-down estimate using two proxies. Clemens 2026 values these grades at roughly 2× this, partly because he includes the chance of being upgraded. | V (values match Clemens 2026 Table 2) | https://blogs.fangraphs.com/putting-a-dollar-value-on-prospects-outside-the-top-100/ |
| 4 | Dave Cameron, FanGraphs, "Valuing the 2017 Top 100 Prospects" | 2017-03-13 | Licensed the Creagh/DiMiceli model; BA Top 100 1994–2007 assigned FV grades after the fact. | FV 45–75, hitters/pitchers. | Hitter / pitcher: 75 $175M / $83M; 70 $107M / $62M; 65 $70M / $62M; 60 $60M / $34M; 55 $38M / $22M; 50 $20M / $14M; 45 $11M / $13M. | $/WAR, discount rate and arbitration assumptions are not stated. The 75 FV hitter figure rests on 2 players. 65 and 70 FV pitchers were merged. Grades were partly subjective. | S | https://blogs.fangraphs.com/valuing-the-2017-top-100-prospects/ |
| 5 | Kevin Creagh & Steve DiMiceli, The Point of Pittsburgh (TPOP), "MLB Prospect Surplus Values: 2018 Updated Edition" | 2018-02-19 | BA Top 100 lists 1994–2008. Each player placed in the tier of his **final** list appearance. 6+ seasons of team-control fWAR. | BA rank tiers 1–10, 11–25, 26–50, 51–75, 76–100; hitters/pitchers. | Hitters: #1–10 $81.4M (15.9 WAR); #11–25 $65.6M (12.9); #26–50 $37.6M (7.5); #51–75 $24.1M (4.9); #76–100 $20.2M (4.2). Pitchers: #1–10 $73.4M (14.4); #11–25 $45.9M (9.1); #26–50 $32.2M (6.5); #51–75 $19.7M (4.1); #76–100 $15.1M (3.2). Full table with bust rates in §1.2.3. | $8.5M/WAR; 8% discount. Arbitration: 3/5 of PV WAR is paid at 42% of market (25/40/60%). $1.6M for three minimum-salary years. Placing players by final appearance pushes lower tiers down: prospects who rose leave them, prospects who fell join them. | V | https://thepointofpittsburgh.com/mlb-prospect-surplus-values-2018-updated-edition |
| 6 | Creagh & DiMiceli, TPOP, "MLB Prospect Surplus Values: 2016 Updated Edition" | 2016-02-15 | BA 1994–2006 | Same as #5 | Hitters #1–10 $73.5M (15.3 WAR) down to pitchers #76–100 $15.6M (3.5). See §1.2.3. | $8M/WAR; 8% discount; same arbitration structure as #5. | S | https://thepointofpittsburgh.com/mlb-prospect-surplus-values-2016-updated-edition |
| 7 | Creagh & DiMiceli, TPOP, "How Much An MLB Prospect Is Worth – Updated Trade Surplus Values" (summarized by Dave Cameron, FanGraphs, "Updating Prospect Valuations", 2014-12-16) | 2014-12-13 | BA 1994–2005 | Same as #5 | Hitters #1–10 $48.4M (15.6 WAR) down to pitchers #76–100 $9.6M (3.5). See §1.2.3. | $6.5M/WAR; 8% discount. Arbitration at 60% of value, applied to 2/3 of PV WAR. | S (two independent extractions agree) | https://thepointofpittsburgh.com/how-much-an-mlb-prospect-is-worth-updated-trade-surplus-values ; https://blogs.fangraphs.com/updating-prospect-valuations/ |
| 8 | Kevin Creagh, Pirates Prospects, "How Much Trade Value Does Your Prospect Have?" (first WAR-based update of Wang) | 2012-06-18 | BA 1994–2003; 6 team-control seasons of fWAR | Wang's 10 tiers | Hitters #1–10: 17.76 WAR, $42.2M; #11–25: 14.16, $33.36M; #26–50: 7.98, $18.12M; #51–75: 4.75, $10.2M; #76–100: 4.84, $10.43M. Pitchers #1–10: 11.45, $26.7M; #11–25: 8.28, $18.89M; #26–50: 6.58, $14.7M; #51–75: 3.66, $7.5M; #76–100: 3.83, $7.93M. | $5M/WAR; 8% discount; arbitration at 60% on 2/3 of PV WAR; $1.5M minimum-salary cost. The original URL is dead (404); read from Wayback. | V | https://web.archive.org/web/2013/http://www.piratesprospects.com/2012/06/updating-the-trade-surplus-values.html |
| 9 | Victor Wang, The Hardball Times, "The bright side of losing Santana" (same data as Wang, SABR *By the Numbers* Nov. 2007, "How Much is a Top-100 Prospect Worth?") | 2008-01-31 (BTN: Nov 2007) | BA Top 100 lists 1990–1999; first 6 full MLB seasons | Hitters/pitchers × ranks 1–10, 11–25, 26–50, 51–75, 76–100. Outcomes (average WAB per year): bust ≤0; contributor 0–2; everyday 2–4; star >4 (>3 for pitchers). | Top-10 hitters: bust 10.4% / contributor 50% / everyday 25% / star 14.6%; PV savings $33.96M. Top-10 pitchers: 30.8 / 61.5 / 3.8 / 3.8%; $12.72M. Ranks 76–100: hitters bust 43.0%, pitchers 43.4%. Full table in §1.2.4. | Uses WAB, not WAR. $4.88M per WAB, a 2007 market figure built on an assumed 10% inflation rate. 8% discount. Small samples. | S (top-10 hitter row V against the BTN PDF) | https://tht.fangraphs.com/the-bright-side-of-losing-santana/ ; http://philbirnbaum.com/btn2007-11.pdf |
| 10 | Victor Wang, "How Much Is a Top Prospect Worth?" (SABR; first published in *By the Numbers*, Aug. 2007 per Wang and McKinney; SABR.org files it as a *Baseball Research Journal* article) | 2007 | BA top 25 overall, 1990–1999 | Top 10 and 11–25; hitters/pitchers; WARP-based outcome bins | Top-10 hitters average about 24 WARP over 6 years. About 1/3 became everyday players, about 1/5 busts, about 1/6 stars. More than half of top-10 pitchers busted. $1.69M per WARP (2007). | WARP as computed in 2007 (McKinney calls that version flawed). The tables are images. | S | https://sabr.org/journal/article/how-much-is-a-top-prospect-worth/ |
| 11 | Scott McKinney, Royals Review, "Success and Failure Rates of Top MLB Prospects" | 2011-02-14 | BA Top 100 lists 1990–2003; every list appearance counted | Success = average ≥1.50 fWAR per season over cost-controlled years (with minimum PA/IP rules for the first two seasons). Superior = ≥2.5. | From the text: "About 70% of Baseball America top 100 prospects fail." About 60% of top-20 position players succeed vs about 40% of top-20 pitchers. Ranks 21–100: about 30% of position players (falling from ~36% to ~25%) and about 20% of pitchers (~22% to ~15%). Success is roughly flat from 41 to 100. | The data tables are images. Only the text conclusions are verified. | V (text) | https://www.royalsreview.com/2011/2/14/1992424/success-and-failure-rates-of-top-mlb-prospects (Wayback copy used) |
| 12 | Matt Perez, Camden Depot, "Death to TINSTAAPP: Updating McKinney's Work on Prospect Success" | 2013-12-03 | BA Top 100 lists 1990–2006 | McKinney's definitions, plus a "didn't qualify" bin | Success by rank: 1–10 51.8%; 11–20 44.7%; 21–30 28.8%; 31–40 28.2%; 41–50 25.3%; 51–60 21.8%; 61–70 20.6%; 71–80 24.7%; 81–90 18.8%; 91–100 24.7%. Overall: position players 34.0%, pitchers 22.5%. 14.7% never qualified. See §1.2.5. | A blog study; every appearance counted. Pitcher success rose over time (ranks 1–20: 15.6% for the 1990–93 lists vs 70.8% for 2003–06). | V | https://camdendepot.blogspot.com/2013/12/death-to-tinstaapp-updating-mckinneys.html |
| 13 | J.J. Cooper, Baseball America, "How Good Is The Top 100 Prospects List At Identifying Future MLB Stars?" | 2026-01-20 | BA Top 100 lists 1990–2022 (1,794 players in 3,300 slots); career bWAR | Rank deciles | Reached MLB: 91.2% overall (1,636 of 1,794). By rank: 1–10 97.58%; 11–20 97.27%; 21–30 96.97%; 31–40 95.76%; 41–50 94.85%; 51–60 91.21%; 61–70 93.94%; 71–80 88.79%; 81–90 90.00%; 91–100 89.70%. Career bWAR: 46% reach 5+, 33% reach 10+, 18% reach 20+, 9% reach 30+. | Career WAR, not team-control WAR. No WAR split by rank tier. Recent classes are incomplete. | V | https://www.baseballamerica.com/stories/how-good-is-the-top-100-prospects-list-at-identifying-future-mlb-stars/ |
| 14 | Jonathan Mayo, MLB.com (MLB Pipeline), "A look back at 20 years of prospect rankings" | 2024-01-31 | MLB.com Top 50/100 lists, 2004–2024 | — | 85.3% of 950 listed players reached MLB; 94.4% for lists before 2020. | Aggregate figures only. | V | https://www.mlb.com/news/mlb-pipeline-20-years-of-prospect-rankings |
| 15 | Jeff Zimmerman, RotoWire, "The Saber's Edge: When to Give Up on Prospects" | updated 2016-06-03 | BA Top 100 lists 1990–2010 | All Top 100 vs top 20; hitters/pitchers | Reached MLB: hitters 92% (529/579), pitchers 92% (448/489); top-20 hitters 90%, pitchers 91%. Career fWAR >2: hitters 59%, pitchers 55%. At least one 3-WAR season: hitters 40% (top 20: 57%), pitchers 29% (top 20: 51%). | Career totals, not team control. | S | https://www.rotowire.com/baseball/article/the-sabers-edge-when-to-give-up-on-prospects-28541 |
| 16 | Jeff Zimmerman, FanGraphs, "MLB Farm Systems Ranked by Surplus WAR" (method from *THT Annual 2016*) | 2016-02-15 | BA Prospect Handbook grades | BA grade (not FanGraphs FV) | Total WAR / surplus WAR: 80 25.0/18.5; 75 18.0/13.0; 70 11.0/9.0; 65 8.5/6.0; 60 4.7/3.0; 55 2.5/1.5; 50 1.1/0.5; 45 0.4/0.0. | No hitter/pitcher split. I did not see the *THT Annual* article itself. | S | https://blogs.fangraphs.com/mlb-farm-systems-ranked-by-surplus-war |
| 17 | Ben Clemens, FanGraphs, "How Do Prospect Grades Translate to Future Outcomes?" | 2025-02-10 | FanGraphs lists 2019–22 compared with Steamer projections three years later (685 hitters, 438 pitchers at 45+ FV) | Projected WAR per 600 PA / 200 IP: washed out <0.5; backup 0.5–1.5; regular 1.5–2.5; above average 2.5–4; star 4+ | 50 FV hitters: 23 / 24 / 30 / 21 / 2%. 45 FV hitters: 51 / 25 / 17 / 6 / 1%. See §1.2.6. | These are projected rates, not realized outcomes. Tiny samples at 65+. | V | https://blogs.fangraphs.com/how-do-prospect-grades-translate-to-future-outcomes/ |
| 18 | Eric Longenhagen & Kiley McDaniel, FanGraphs, "The New FanGraphs Scouting Primer" | 2018-11-13 | — | FV = average annual WAR over the first six seasons of service | Hitters: 40 = 0.0–0.7 WAR; 45 = 0.8–1.5; 50 = 1.6–2.4; 55 = 2.5–3.3; 60 = 3.4–4.9; 70 = 5.0–7.0; 80 = >7. Starting pitchers: 40 = 0.0–0.9; 45 = 1.0–1.7; 50 = 1.8–2.5; 55 = 2.6–3.4; 60 = 3.5–4.9; 70 = 5.0–7.0. | Defines what a grade means, not outcome rates. | S | https://blogs.fangraphs.com/the-new-fangraphs-scouting-primer |
| 19 | Neil Paine, FiveThirtyEight, "What to Expect From Baseball America's Top 100 Prospects" | 2014-03-19 | BA lists 1990–2007; WAR over the 7 seasons after each list | By rank slot | The #1 slot averaged "nearly 20 WAR" (18 players). #10 averaged 15.5 and #5 averaged 9.3. The decline is roughly logarithmic. Expected value for a #1 prospect is about 17 WAR over 7 seasons. | Slot averages are noisy. The site is closed; a Wayback copy was used. | V | https://fivethirtyeight.com/features/what-to-expect-from-baseball-americas-top-100-prospects/ |
| 20 | Rob Arthur, Baseball Prospectus, "Moonshot: Another Look at Prospect Values" | 2015-03-12 | Consensus of BP and BA lists, 1990–2010; position players only; lifetime WARP | By average rank | Top-5 hitting prospects average about 15 lifetime WARP. Regression R² = 0.18. | Excludes pitchers; lifetime totals; results sensitive to the time window. | S | https://www.baseballprospectus.com/prospects/article/25764/moonshot-another-look-at-prospect-values/ |
| 21 | Sky Andrecheck, SI.com, "How often do the game's top prospects turn into gold?" | 2010-03-03 | BA overall Top 10, 1990–2006 (126 slots) | Career-WAR bins | Bust (<5) 26%; average (5–15) 21%; good (15–30) 26%; great (30–50) 16%; franchise (>50) 11%. Hitters average about 27 career WAR, pitchers about 15. | Career WAR; active players' outcomes were projected. | S | https://www.si.com/more-sports/2010/03/03/top-prospects |
| 22 | J.J. Cooper, Baseball America, "How Often Do Prospects Traded At The Deadline Become Successful MLB Players?" | 2026-07-24 | Every deadline deal 2015–2025 that included a prospect (716 prospect moves, 689 distinct prospects) | Deadline-traded prospects (mostly outside the Top 100) | 6.3% reached 5+ career bWAR. Of 2015–2020 trades: 30% never reached MLB, 29% had ≤0 WAR, 12% had 0–1 WAR, so 71% finished under 1 WAR. | The article's own percentages do not fully reconcile. No split by rank tier. | V | https://www.baseballamerica.com/stories/how-often-do-prospects-traded-at-the-deadline-become-successful-mlb-players/ |
| 23 | Adam Daily, FanGraphs Community, "Your Team's Prospects Are Probably Not Going To Work Out" | 2021-05-18 | BA Prospect Handbook 2001–2015 | Organization rank (focus on #11 and below) | 97 players ranked 11th or lower in their organization reached 10+ WAR within 6 seasons. | Rates appear only in heat-map images; none are stated in the text. | S | https://community.fangraphs.com/your-teams-prospects-are-probably-not-going-to-work-out/ |
| 24 | J.J. Cooper, Baseball America, "How Many MLB Draftees Make It To The Majors" | 2019-05-17 | Drafts 1981–2010 | Draft round | 17.6% of signed draftees reached MLB. Round 1: 73%; round 2: 51%; round 3: 40%. 9.8% reached 0.1 career WAR. | A base rate for the general population, not for ranked prospects. | S | https://www.baseballamerica.com/?p=40722 |
| 25 | Baseball America (byline not shown), "The Top Farm Systems That Produced The Most Major League Regulars" | 2021-02-18 | 1998–2012 | Organization systems | Teaser only: "the average farm system had about 11 players who would go on to become big league regulars." | Paywalled; method not seen. | S | https://www.baseballamerica.com/stories/players/5048-dellin-betances/ (URL as indexed) |
| 26 | Erik Manning, FanGraphs, "A Dose of Reality for Prospect Watchers" | 2009-09-10 | Secondary summary of Wang's work | BA rank bands and John Sickels B/C grades | Bust rates: top-10 hitters 10% / pitchers 31%; ... 76–100: 43% / 43%; Sickels B: hitters 59% / pitchers 52%; Sickels C: hitters 83% / pitchers ~75%. | The B/C figures could not be traced to a primary Wang text (see the unverified list). | S | https://blogs.fangraphs.com/dose-reality-prospect-watchers/ |

### 1.2 Detailed tables

#### 1.2.1 FanGraphs (Clemens, 2026-07-02): value by FV, plus 2026 counts of graded prospects (V)

| FV | Hitter surplus | Hitter team-control WAR | Hitter star odds | Pitcher surplus | Pitcher team-control WAR | Pitcher star odds | # hitters graded (2026) | # pitchers graded (2026) |
|---|---|---|---|---|---|---|---|---|
| 70 | $195.0M | 27.5 | 87.5% | $195.0M | 27.0 | 87.5% | 1 | 0 |
| 65 | $95.0M | 13.5 | 40.0% | $95.0M | 13.5 | 40.0% | 2 | 1 |
| 60 | $82.0M | 12.5 | 33.0% | $70.0M | 11.0 | 21.0% | 4 | 4 |
| 55 | $55.0M | 8.0 | 17.5% | $45.0M | 7.0 | 7.0% | 13 | 7 |
| 50 | $45.0M | 7.0 | 13.5% | $33.5M | 5.0 | 7.0% | 52 | 39 |
| 45+ | $18.5M | 3.2 | 6.0% | $15.0M | 2.6 | 3.0% | 33 | 20 |
| 45 | $14.5M | 2.5 | 3.5% | $9.5M | 1.6 | 1.5% | 59 | 62 |
| 40+ | $8.0M | 1.2 | 1.8% | $7.0M | 1.0 | 1.0% | 102 | 94 |
| 40 | $5.5M | 0.75 | 0.8% | $4.0M | 0.55 | 0.4% | 168 | 208 |
| 35+ | $2.0M | 0.3 | 0.4% | $1.5M | 0.25 | 0.4% | 182 | 239 |

- **WAR column.** "Expected WAR" is undiscounted WAR over the team-control years. Prospects who never reached MLB are kept in the data as zero WAR and zero surplus.
- **Comparison with Edwards.** The same article restates Edwards' values in 2026 dollars, for example 70 FV hitter $112M → $146.2M and 50 FV hitter $28M → $36.5M. That conversion is about ×1.305.
- **Sensitivity of the $12B total.** It rises to $12.7B or falls to $11.3B if the cost of a win is ±10%. A linear (flat) $/WAR gives $10.5B, and the drop falls "disproportionately" on Top 100 prospects. Moving the discount rate by ±3 points changes the total by about $0.7B.

#### 1.2.2 FanGraphs (Edwards, 2018-11-12): Top 100 by FV, 2018 $ at $9M/WAR (V)

| Type | Value | n (list appearances) | Mean PV WAR | Median PV WAR | SD | Bust (<1 PV WAR) | Star (>10 PV WAR) |
|---|---|---|---|---|---|---|---|
| 70 POS | $112M | 21 | 12.5 | 11.3 | 7.6 | 4.8% | 57.1% |
| 70 P | $85M | 9 | 9.5 | 7.8 | 7.2 | 0.0% | 44.4% |
| 65 POS | $62M | 47 | 6.9 | 5.5 | 6.4 | 18.8% | 29.8% |
| 65 P | $64M | 28 | 7.1 | 6.7 | 6.1 | 14.3% | 17.9% |
| 60 POS | $55M | 154 | 6.1 | 3.9 | 6.6 | 31.8% | 27.3% |
| 60 P | $60M | 86 | 6.7 | 6.6 | 5.6 | 22.1% | 25.6% |
| 55 POS | $46M | 178 | 5.1 | 2.9 | 6.5 | 36.5% | 21.9% |
| 55 P | $34M | 122 | 3.7 | 2.2 | 4.6 | 39.3% | 9.8% |
| 50 POS | $28M | 433 | 3.1 | 0.8 | 4.7 | 51.5% | 9.9% |
| 50 P | $21M | 422 | 2.3 | 0.4 | 3.7 | 58.1% | 5.7% |

#### 1.2.3 Rank-tier surplus studies (TPOP and Pirates Prospects)

Each cell gives surplus value / average team-control fWAR / % of players with <3 WAR / % with ≤0 WAR. The 2012 study did not report bust rates.

| Tier | 2012 (BA 1994–2003; $5M/WAR) | 2014 (BA 1994–2005; $6.5M) | 2016 (BA 1994–2006; $8M) | 2018 (BA 1994–2008; $8.5M), n |
|---|---|---|---|---|
| Hitters #1–10 | $42.2M / 17.76 | $48.4M / 15.6 / 13.2% / 9.4% | $73.5M / 15.3 / 13.0% / 7.4% | $81.4M / 15.9 / 10.3% / 5.2%, n=58 |
| Hitters #11–25 | $33.36M / 14.16 | $38.3M / 12.5 / 32.4% / 8.8% | $62.0M / 13.0 / 26.2% / 7.1% | $65.6M / 12.9 / 23.5% / 15.7%, n=51 |
| Hitters #26–50 | $18.12M / 7.98 | $20.3M / 6.8 / 50% / 31.4% | $38.2M / 8.1 / 47.2% / 29.2% | $37.6M / 7.5 / 50.5% / 32.1%, n=109 |
| Hitters #51–75 | $10.2M / 4.75 | $14.5M / 5.0 / 56.7% / 44.3% | $22.4M / 4.9 / 56.9% / 46.1% | $24.1M / 4.9 / 58.9% / 46.4%, n=112 |
| Hitters #76–100 | $10.43M / 4.84 | $11.6M / 4.1 / 64.6% / 41.7% | $20.6M / 4.5 / 63.7% / 39.2% | $20.2M / 4.2 / 66.7% / 38.5%, n=117 |
| Pitchers #1–10 | $26.7M / 11.45 | $40.4M / 13.1 / 5.6% / 0% | $69.9M / 14.6 / 4.6% / 0% | $73.4M / 14.4 / 6.5% / 0%, n=31 |
| Pitchers #11–25 | $18.89M / 8.28 | $24.5M / 8.1 / 44.7% / 27.7% | $39.0M / 8.3 / 44.2% / 27.9% | $45.9M / 9.1 / 39.2% / 23.5%, n=51 |
| Pitchers #26–50 | $14.7M / 6.58 | $18.7M / 6.3 / 41.6% / 24.7% | $29.8M / 6.4 / 41.2% / 23.5% | $32.2M / 6.5 / 42.2% / 23.3%, n=90 |
| Pitchers #51–75 | $7.5M / 3.66 | $9.4M / 3.4 / 70.2% / 47.9% | $16.5M / 3.7 / 69.2% / 44.2% | $19.7M / 4.1 / 63.6% / 43.0%, n=121 |
| Pitchers #76–100 | $7.93M / 3.83 | $9.6M / 3.5 / 66.7% / 44.8% | $15.6M / 3.5 / 65.5% / 43.4% | $15.1M / 3.2 / 68.2% / 44.4%, n=135 |

Every edition found almost no difference between the #51–75 and #76–100 tiers, and the authors merged them as #51–100.

#### 1.2.4 Wang (THT, 2008-01-31): 1990–99 BA Top 100, first six full seasons, WAB basis (S)

| Tier | n | Bust | Contributor | Everyday | Star | 6-yr WAB | PV savings (2007 $M) |
|---|---|---|---|---|---|---|---|
| Hitters 1–10 | 48 | 10.4% | 50.0% | 25.0% | 14.6% | 10.9 | 33.96 |
| Pitchers 1–10 | 26 | 30.8% | 61.5% | 3.8% | 3.8% | 4.26 | 12.72 |
| Hitters 11–25 | 70 | 21.4% | 50.0% | 20.0% | 8.6% | 7.92 | 23.52 |
| Pitchers 11–25 | 59 | 32.2% | 52.5% | 11.9% | 3.4% | 4.44 | 13.32 |
| Hitters 26–50 | 130 | 35.4% | 44.6% | 12.3% | 7.7% | 6.42 | 19.56 |
| Pitchers 26–50 | 80 | 32.5% | 51.3% | 13.8% | 2.5% | 4.44 | 13.26 |
| Hitters 51–75 | 117 | 45.2% | 37.6% | 14.5% | 2.6% | 4.46 | 13.38 |
| Pitchers 51–75 | 101 | 38.6% | 53.5% | 6.0% | 2.0% | 3.42 | 10.02 |
| Hitters 76–100 | 114 | 43.0% | 44.7% | 9.6% | 2.6% | 4.02 | 11.82 |
| Pitchers 76–100 | 106 | 43.4% | 50.0% | 4.7% | 1.9% | 2.88 | 8.16 |

#### 1.2.5 McKinney/Perez definitions and position splits (Perez 2013; V)

- **Categories.** Bust = never qualified, or average fWAR per season under 1.5. Success = average ≥1.5. Superior = ≥2.5.
- **Success rate by five-rank band, position players / pitchers.**
  - 1–20: 53.0% / 40.0%
  - 21–40: 31.9% / 23.5%
  - 41–60: 30.2% / 17.0%
  - 61–80: 25.0% / 19.9%
  - 81–100: 26.5% / 16.4%
- **Superior rate, all players.**
  - 1–20: 30.9%
  - 21–40: 17.1%
  - 41–60: 13.5%
  - 61–80: 11.8%
  - 81–100: 8.5%

#### 1.2.6 FanGraphs (Clemens, 2025-02-10): outcomes by FV, Steamer projections three years out (V)

| FV | Hitters: washed / backup / regular / above avg / star (n) | Pitchers: same columns (n) |
|---|---|---|
| 45 | 51 / 25 / 17 / 6 / 1% (295) | 53 / 26 / 16 / 5 / 0% (230) |
| 45+ | 52 / 18 / 19 / 11 / 1% (91) | 38 / 24 / 25 / 13 / 0% (68) |
| 50 | 23 / 24 / 30 / 21 / 2% (197) | 27 / 27 / 24 / 20 / 2% (96) |
| 55 | 17 / 17 / 30 / 31 / 6% (54) | 17 / 20 / 37 / 27 / 0% (30) |
| 60 | 14 / 12 / 19 / 38 / 17% (42) | 17 / 33 / 25 / 25 / 0% (12) |

### 1.3 Crosswalk from the study's tiers to FV grades (derived)

Clemens converted historical ordinal ranks into FV grades "based on the current distribution of FV grades." I applied the same idea in reverse. Using the 2026 counts in §1.2.1, I ordered the 1,290 graded prospects by FV and read off which grades fill each rank band. Three assumptions:

- League-wide there are about 300 organization top-10 slots (30 teams × 10), roughly 100 of which hold Top 100 players.
- Organization ranks 11–30 add about 600 slots.
- Hitters and pitchers are mixed within each grade in proportion to their counts.

| Study tier | Approximate overall rank | FV mix it implies (2026 distribution) |
|---|---|---|
| Top 25 overall | 1–25 | All 60+ FV (1×70, 3×65, 8×60) plus 13 of the 20 55-FV players |
| 26–50 | 26–50 | 7×55, 18×50 |
| 51–100 | 51–100 | 50 FV (FanGraphs grades ranks ~33–123 as 50) |
| Org top-10, not top-100 | ~101–300 | Remaining 23×50, 53×45+, 121×45 (mostly 45/45+) |
| Org 11–30 | ~300–900 | 196×40+, 376×40, a few 35+ (mostly 40/40+) |
| Unranked (outside org top-30) | ~870+ | 35+ FV (421) and ungraded players |

Real organization lists vary. Deep systems carry 45s at #11–15, and thin systems carry 40+ players in their top 10. If you have FanGraphs FV at the time of the trade (The Board archives), use the FV values directly instead of this crosswalk.

### 1.4 Base rates by study tier (synthesis; each cell sourced)

| Tier | P(reach MLB) | P(becomes at least an average regular) | Mean team-control WAR (undiscounted) | Star odds (2+ seasons of 4+ WAR in control) |
|---|---|---|---|---|
| Top 25 | About 97% (BA 2026: 97.6% for ranks 1–10, 97.3% for 11–20, 97.0% for 21–30) | About 44% (Perez: ranks 1–20 48.2%, 21–30 28.8%; position players 53% vs pitchers 40% for 1–20). Alternative: 57% of hitters and 51% of pitchers in the top 20 had at least one 3-WAR season (Zimmerman 2016). | 10.5 (Clemens, FV-mapped, derived). 13.0 under TPOP 2018 rank tiers (hitters 15.9/12.9, pitchers 14.4/9.1). | About 24% (Clemens, FV-mapped, derived) |
| 26–50 | About 96% (BA 2026: 97.0 / 95.8 / 94.9% for ranks 21–30 / 31–40 / 41–50) | About 27% (Perez: 28.8 / 28.2 / 25.3%; position players 31.9% vs pitchers 23.5% for 21–40) | 6.6 (Clemens, derived). TPOP: hitters 7.5, pitchers 6.5. | About 12% (derived) |
| 51–100 | About 91% (BA 2026 deciles: 88.8–93.9%) | About 22% (Perez deciles: 18.8–24.7%; position players ~25–30%, pitchers ~16–20%) | 6.1 under Clemens 50 FV (hitters 7.0, pitchers 5.0). TPOP, which uses final appearance, gives about 4.1 (hitters 4.2–4.9, pitchers 3.2–4.1). | About 11% (Clemens 50 FV) |
| Org top-10, not top-100 (~45/45+ FV) | **No tier-specific published rate found.** Proxies: 70% of prospects traded at the 2015–20 deadlines reached MLB (BA 2026); 117 of 204 (57%) of July 2015–19 deadline prospects had reached MLB by mid-2021 (USA Today). | Projections only: share projected at ≥1.5 WAR per 600 PA or 200 IP three years out is 45 FV 24% hitters / 21% pitchers; 45+ FV 31% / 38% (Clemens 2025). | 2.3 (Clemens, derived; 45+ hitters 3.2 / pitchers 2.6; 45 hitters 2.5 / pitchers 1.6) | About 3% (derived) |
| Org 11–30 (~40/40+ FV) | Not found (see the proxies above) | Not found | 0.8 (Clemens, derived; 40+ 1.2 / 1.0; 40 0.75 / 0.55) | About 1% |
| Unranked (~35+ FV or ungraded) | Not found. General base rate: 17.6% of signed draftees from 1981–2010 reached MLB (BA 2019). | Not found | 0.3 (Clemens 35+: hitters 0.3, pitchers 0.25) | 0.4% |

Two notes on this table:

- **Medians sit far below means.** Edwards' 50 FV position players had a median PV WAR of 0.8 against a mean of 3.1. In TPOP 2018, 59–68% of players ranked 51–100 produced under 3 WAR in team control. The model should use expected values, but present the risk alongside them.
- **The "regular" definitions are not comparable across columns.** Perez measures realized average fWAR per qualified season. Clemens 2025 measures projected rates.

---

## Q2. Market price of a win ($/WAR) in free agency

### Q2 source table

| # | Source | Published | Method | Years covered | Key numbers | Caveats | Flag | URL |
|---|---|---|---|---|---|---|---|---|
| 1 | Ben Clemens, FanGraphs, "What Are Teams Paying For A Win In Free Agency? 2026 Edition" | 2026-02-24 | Steamer projected WAR for the first contract year; aging of −0.4 WAR per year; future guarantees inflated 5% per year; league minimum subtracted; starting pitchers and position players only (relievers excluded); one-tier and three-tier models; **2025 dollars** via league-payroll index | Offseasons 2019-20 through 2025-26 | 2025-26 offseason: one-tier $11.23M/WAR (89 players). Three-tier: 0–1 WAR $6.74M (41 players), 1–2 WAR $8.51M (29), 2+ WAR $12.84M (19). The 2+ group received $1.866B. Averages: $9.8M for 2020–23 and $11.7M for 2024–26. 95% confidence intervals for 2020–26: 0–1 WAR $6.3–8.6M; 1–2 WAR $7.8–9.4M; 2+ WAR $10.6–12.9M. Full table below. | Real (2025) dollars, so 2020–23 are not nominal. A flat $/WAR overprices role players by about $4M and underprices stars by about $10M per contract. The next CBA could change pay levels. | V | https://blogs.fangraphs.com/what-are-teams-paying-for-a-win-in-free-agency-2026-edition/ |
| 2 | Ben Clemens, FanGraphs, "More Musings on What Teams Are Paying for a Win in Free Agency" | 2026-02-26 | Tier refinements and replacement-level sensitivity | 2020–2026 pooled | Four tiers: 0–1 WAR $7.4M (n=406); 1–2 $8.6M (236); 2–3 $10.5M (83); 3+ $12.3M (62). Five tiers add 3–4 at $11.1M and 4+ at $13.2M. Hitters / pitchers: 0–1 $6.2M / $9.9M; 1–2 $8.2M / $8.9M; 2+ $12M / $11.4M. | The top two bands are not statistically different. Moving from 3 to 4 tiers improves fit by only about 1–2%. Raising replacement level compresses the spread. | S | https://blogs.fangraphs.com/more-musings-on-what-teams-are-paying-for-a-win-in-free-agency/ |
| 3 | Michael Rosen, FanGraphs, "Reliever Contracts Make Plenty of Sense" | 2026-01-14 | First-year dollars divided by first-year ZiPS WAR | 2025-26 offseason, mid-market | About $8M per projected win for starting pitchers and position players. The median reliever contract in the 2020s is above $15M per projected win. | Ignores contract years after the first. Shows that relievers must not be priced at the starter/position-player rate. | S | https://blogs.fangraphs.com/reliever-contracts-make-plenty-of-sense/ |
| 4 | Ben Clemens, FanGraphs, "What Are Teams Paying Per WAR in Free Agency?" | 2021-12-14 | Edwards' method with Steamer; playing time discounted | Offseasons ending 2018–2022 | Players projected at 2+ WAR: 2018 $9.3M; 2019 $7.8M; 2020 $9.5M; 2021 $5.5M; 2022 $8.5M. Players projected at 0–2 WAR, relievers excluded: 2018 $8.0M; 2019 $5.3M; 2020 $8.0M; 2021 $4.8M; 2022 $6.5M. | 2022 is partial: the market was still open (pre-lockout), and only 19 players were in the 0–2 group. | V | https://blogs.fangraphs.com/what-are-teams-paying-per-war-in-free-agency/ |
| 5 | Dan Szymborski, FanGraphs, "What Did Teams Pay per Win in Free Agency?" | 2021-03-17 | Guaranteed dollars divided by ZiPS projected WAR; $6M added per player who received a QO | 2020-21 offseason | $1.41B for 240.4 projected wins, about $5.87M per win. Multi-year deals $6.84M; one-year deals $4.37M. Linear fit: $0.5635M + $4.78M × WAR. Earlier projections: $7.4M "after 2019" and $7.1M "after 2020". | About 130 players. Assumes inflation and discounting cancel out. | V | https://blogs.fangraphs.com/what-did-teams-pay-per-win-in-free-agency/ |
| 6 | Craig Edwards, FanGraphs, "The Cost of a Win in Free Agency in 2020" | 2020-01-08 | Projections plus a simple aging curve. Adjusted version adds $6M per QO and assumes a 10% projection overshoot. | Offseasons 2017-18, 2018-19, 2019-20 | Adjusted: 2018 $9.3M; 2019 $7.8M; 2020 $9.1M. Three-year average $8.6M. Unadjusted: $8.1M / $6.8M / $8.0M. | No inflation or discounting. Year labels refer to the later calendar year. | V | https://blogs.fangraphs.com/the-cost-of-a-win-in-free-agency-in-2020/ |
| 7 | Craig Edwards, FanGraphs, "Is the Cost of a Win in Free Agency Still Linear?" | 2020-01-09 | Players projected 2+ WAR vs 0–2 WAR | Same offseasons as #6 | 2+ WAR: $9.4M / $7.9M / $9.5M. 0–2 WAR, relievers excluded: $8.1M / $5.3M / $6.7M. Totals $8.8M vs $6.6M, a 25% gap, from which Edwards concludes the market is "no longer linear". | Three offseasons; small samples. | S | https://blogs.fangraphs.com/is-the-cost-of-a-win-in-free-agency-still-linear/ |
| 8 | Matt Swartz, FanGraphs, "The Recent History of Free-Agent Pricing" | 2017-07-11 | Actual salary (net of the minimum) and actual WAR for all players with 6+ years of service; draft-pick cost included; three-year smoothing | 2006–2017 | 2006 $4.6M; 2007 5.3; 2008 5.6; 2009 5.7; 2010 5.8; 2011 6.4; 2012 6.9; 2013 7.5; **2014 7.7; 2015 8.7; 2016 9.6; 2017 10.5**. Average growth about 8% a year. **Forecast** (not realized): 2018 $11.1M rising to 2022 $13.9M (about 5.9% a year). | Uses actual WAR, so levels run above projection-based estimates. 2017 was preliminary. The forecasts were not borne out by later projection-based estimates. | V | https://blogs.fangraphs.com/the-recent-history-of-free-agent-pricing/ |
| 9 | Matt Swartz, The Hardball Times, "Methodology and Calculations of Dollars per WAR" | 2014-03-27 | Same family as #8; 10% discount | 2006–2013, rough estimates back to 1985, 2014 projection | $/fWAR from actual WAR: 2013 $7.4M; total 2006–13 $6.2M; 2014 projection $7.6M per fWAR ($7.7M per rWAR). | The 1985–2005 figures are rough. Swartz calls the series descriptive, not prescriptive. | S | https://tht.fangraphs.com/methodology-and-calculations-of-dollars-per-war/ |
| 10 | Dave Cameron, FanGraphs, "The Cost of a Win in the 2014 Off-Season" | 2014-03-04 | 50/50 blend of Steamer and ZiPS; aging curve; relievers and Cuban signings excluded | 2013-14 offseason | Average $7.0M per WAR (median $5.9M). NPV at 5%: $6.1M / $5.3M. NPV at 10%: $5.8M / $4.9M. | Small-denominator outliers; the median is the more robust figure. | S | https://blogs.fangraphs.com/the-cost-of-a-win-in-the-2014-off-season/ |
| 11 | Dave Cameron, FanGraphs, "An Early Look at the Price of a Win This Off-Season" | 2013-11-26 | 12 early contracts | 2013-14 offseason (early) | $6.2M per WAR; the prior winter's rough guide was about $5M. | Very small sample. | S | https://blogs.fangraphs.com/an-early-look-at-the-price-of-a-win-this-off-season/ |
| 12 | Lewie Pollis, Baseball Prospectus, "Explaining Spending: How the Market Sets the Price of a Win" | 2014-04-10 | Conceptual piece that cites estimates | 2013–14 | Pollis's 2013 estimate: $7,032,099 per win. Cites Swartz at about $8M for 2013 and Ballevski at $7.5M projected for 2014. | Market-clearing price, not value to any one team. | S | https://www.baseballprospectus.com/news/article/23269/explaining-spending-how-the-market-sets-the-price-of-a-win/ |
| 13 | Matt Swartz, FanGraphs, "A Retrospective Look at the Price of a Win" | 2012-02-14 | Actual salaries vs FanGraphs "Dollars" for players with 6+ years of service | 2007–2011 | All contracts $4.92M per WAR; first contract year $4.25M; later years $5.5M; team-switchers (rWAR) $6.8M vs re-signed players $4.9M. | Players produced about 16% less than projected. | S | https://blogs.fangraphs.com/a-retrospective-look-at-the-price-of-a-win/ |
| 14 | Prices assumed inside prospect studies (for consistency checks) | — | — | — | TPOP: $6.5M (Dec 2014), $8.0M (Feb 2016), $8.5M (Feb 2018). Edwards Nov 2018: $9.0M. Pirates Prospects 2012: $5M. Clemens 2026 prospect model: $7 / 8.5 / 13M tiers. | These are assumptions, not estimates. | V | see the Q1 rows |

### 2.1 Year-by-year compilation, 2013–2026 ($M per WAR)

| Season (offseason) | Swartz retrospective (actual WAR, nominal) | Projection-based, new FA contracts (nominal) | FanGraphs 2026 series, **2025 $**: overall / 0–1 / 1–2 / 2+ | Recommended central (basis) |
|---|---|---|---|---|
| 2013 | 7.5 (THT 2014: 7.4) | Pollis 7.03 | — | 7.5 (Swartz) |
| 2014 | 7.7 (THT projection 7.6) | Cameron 7.0 avg / 5.9 median; early read 6.2 | — | **7.7** (Swartz) |
| 2015 | 8.7 | — | — | **8.7** (Swartz) |
| 2016 | 9.6 | — | — | **9.6** (Swartz) |
| 2017 | 10.5 (preliminary) | — | — | **10.5** (Swartz; note the preliminary basis) |
| 2018 | forecast 11.1 (not realized) | Edwards 9.3 adjusted (8.1 unadjusted); Clemens 2021: 9.3 for 2+ WAR | — | **9.3** (Edwards) |
| 2019 | forecast 11.7 (not realized) | Edwards 7.8 adjusted (6.8); Clemens 2021: 7.8 for 2+ WAR | — | **7.8** (Edwards) |
| 2020 | — | Edwards 9.1 adjusted (8.0); Clemens 2021: 9.5 for 2+ WAR | 10.85 / 10.93 / 8.52 / 11.99 | **9.1** nominal (Edwards) |
| 2021 | — | Szymborski 5.87; Clemens 2021: 5.5 for 2+ WAR | 6.70 / 4.09 / 6.31 / 7.22 | **5.9** nominal (Szymborski) |
| 2022 | — | Clemens Dec 2021: 8.5 for 2+ WAR (partial market) | 11.24 / 9.46 / 8.77 / 12.15 | **8.5** nominal-partial; 11.2 in 2025 $ |
| 2023 | — | none located | 10.34 / 6.87 / 9.77 / 10.81 | **10.3** (2025 $; no nominal estimate found) |
| 2024 | — | — | 12.08 / 8.22 / 8.83 / 14.13 | 12.1 (2025 $) |
| 2025 | — | — | 11.92 / 5.96 / 8.95 / 13.91 | 11.9 (2025 $) |
| 2026 | — | Rosen about 8 (first-year dollars only) | 11.23 / 6.74 / 8.51 / 12.84 | **11.2** |

There is a break in method in this series:

- **Swartz** measures retrospective prices across all players with 6+ years of service, using actual WAR.
- **Edwards, Szymborski and Clemens** measure prices on newly signed FA contracts against projections.

The projection-based numbers run lower, because projections tend to overshoot actual output. Nothing reconciles the two series for 2014–2017.

---

## Q3. Qualifying offer rules (2022–26 CBA) and amounts

### Q3 source table

| # | Source | Published | Key content | Caveats | Flag | URL |
|---|---|---|---|---|---|---|
| 1 | MLB.com Glossary, "Qualifying Offer" | live page, read 2026-11-30 | QO = mean salary of MLB's 125 highest-paid players. Eligible only if (a) the player never received a QO before and (b) he "spent the entire season in that organization (in-season acquisitions are ineligible)". "The qualifying offer value for 2027 has been set at $23.15 million." Compensation and penalty tiers as in §3.1. | The page still describes the system as "restructured" under the 2017–21 CBA. The rules carried over into 2022–26. | S | https://www.mlb.com/glossary/transactions/qualifying-offer |
| 2 | David Adler & Matt Kelly, MLB.com, "History of qualifying-offer decisions" | updated 2026-11-30 | QO amount for every year 2012–2026 (§3.2). 165 players have received a QO since 2012 and 20 have accepted, including David Bednar and Ryan Jeffers after 2026. | MLB.com labels each year by the season just completed. | V | https://www.mlb.com/news/history-of-mlb-qualifying-offer-decisions-c300602464 |
| 3 | Thomas Harrigan, MLB.com, "How the Trade Deadline could impact this year's qualifying offers" | 2026-08-08 | "players are eligible to receive a QO only once in their careers. They also must have spent the entire preceding season with one team -- meaning anyone traded in-season is ineligible." "Those rules are already locked in under the 2022-26 CBA." Players dealt at the 2026 deadline (for example Tarik Skubal and Luis Arraez) reach free agency with no QO attached. | — | V | https://www.mlb.com/news/2026-trade-deadline-impact-on-qualifying-offer-free-agents |
| 4 | Anthony Castrovince, MLB.com, "CBA compensation FAQ: Deadline edition" | 2017-07-17 | Eligibility (a) never received a QO, called "a new wrinkle in the CBA"; (b) "spent the entire season on that team's roster (so in-season acquisitions are ineligible)". 10-day decision window in 2017. Compensation tiers and signing penalties, with a rule of thumb (see §3.1). The rules change sellers' incentives (Royals vs Tigers examples). | 2017–21 CBA text, carried into 2022–26. | V | https://www.mlb.com/news/new-mlb-cba-faq-for-2017-trade-deadline-c242693490 |
| 5 | Anthony Franco, MLB Trade Rumors, "Qualifying Offer Price Set At $22.025MM" | 2025-10-14 | $22.025M for 2025-26. "A team can only issue a QO to a player who spent the entire preceding season on their roster"; "Trade deadline acquisitions and August waiver claims are ineligible." Once per career. Compensation and penalties under the current CBA. Teams must decide within 5 days of the World Series; players then had 15 days. | Lists the 2013-14 amount as $14.4MM, which conflicts with MLB.com's $14.1M. | S | https://www.mlbtraderumors.com/2025/10/qualifying-offer-price-set-at-22-025mm.html |
| 6 | Ben Nicholson-Smith, MLB Trade Rumors, "Qualifying Offers For Free Agents" | 2012-05-17 | The 2012 system replaced Type A/B designations: "Only players who have been with their clubs for the entire season will be eligible for compensation." | Historical. | S | https://www.mlbtraderumors.com/2012/05/qualifying-offers-for-free-agents.html |
| 7 | Eric Fisher, Front Office Sports, on the 2026-27 QO | 2026-10-21 | $23.15M, up 5.1% and up 74% since the system began. Decisions due 5 days after the World Series; players decide about a week later. Made before an expected lockout when the CBA expires in December, so the format of the next draft is uncertain. | — | S | https://frontofficesports.com/article/mlb-qualifying-offer-figure-rises-amid-labor-strife/ |

### 3.1 Rules (QO system of the 2017–21 CBA, continued under the 2022–26 CBA)

**Eligibility**
- The player must have spent the entire preceding season with the club. In-season acquisitions, including deadline trades and August waiver claims, are ineligible.
- A player can receive a QO only once in his career.

**Amount and timing**
- The amount is the mean salary of the 125 highest-paid players.
- The offer must be made within 5 days after the World Series.
- The player has a short window to accept and can talk to all 30 clubs during it. Sources give different lengths for that window: 10 days (MLB.com, 2017), 15 days (MLBTR, 2025), about one week (FOS/AP, 2026).

**Compensation to the club that loses a player who declined the QO** (a pick in the next draft, set by the losing club's status)

| Losing club's status | Player signs for ≥$50M guaranteed | Player signs for <$50M |
|---|---|---|
| Revenue-sharing recipient | Pick after Round 1, before Competitive Balance Round A | Pick after Competitive Balance Round B |
| Neither a recipient nor over the tax (prior season) | Pick after Competitive Balance Round B | Same |
| Paid the competitive balance tax (prior season) | Pick after Round 4 | Same |

Compensation picks within a tier are ordered by the previous season's standings (MLB.com Glossary).

**Penalties for the club that signs a player who declined a QO**
- **Tax payors** lose their 2nd- and 5th-highest picks plus $1M of international bonus pool. A second such signing costs the 3rd- and 6th-highest picks.
- **Revenue-sharing recipients** lose their 3rd-highest pick. A second signing costs the 4th.
- **All other clubs** lose their 2nd-highest pick plus $500K of international pool. A second signing costs the 3rd.
- The highest first-round pick is exempt; the 2017 FAQ also exempts Competitive Balance picks.
- A forfeited pick also takes its slot bonus-pool money with it.
- A player still unsigned when the next draft begins no longer carries the penalty.

### 3.2 QO amounts by year (MLB.com "History of qualifying-offer decisions", V)

| Offseason after season | Contract season | QO amount |
|---|---|---|
| 2012 | 2013 | $13.3M |
| 2013 | 2014 | $14.1M (MLBTR's 2025 recap says $14.4MM; MLB.com used here) |
| 2014 | 2015 | $15.3M |
| 2015 | 2016 | $15.8M |
| 2016 | 2017 | $17.2M |
| 2017 | 2018 | $17.4M |
| 2018 | 2019 | $17.9M |
| 2019 | 2020 | $17.8M |
| 2020 | 2021 | $18.9M |
| 2021 | 2022 | $18.4M |
| 2022 | 2023 | $19.65M |
| 2023 | 2024 | $20.325M |
| 2024 | 2025 | $21.05M |
| 2025 | 2026 | $22.025M |
| 2026 | 2027 | $23.15M (8 offers made per AP, Nov 2, 2026; Bednar and Jeffers accepted) |

### 3.3 Does a club that trades for a pending free agent at the deadline get any QO rights?

**No.** A player acquired in-season cannot receive a QO from his new club (MLB.com Glossary; Castrovince 2017; Franco/MLBTR 2025; Harrigan/MLB.com 2026). So the acquiring club gets no draft compensation if he leaves. The selling club also gives up any chance of QO compensation by trading him.

Implications for the framework:
- **Buyer.** A rental's value is rest-of-season production plus any postseason or win-curve premium. There is no compensation pick.
- **Seller.** Count the forgone compensation as an opportunity cost: P(the player would have received a QO) × P(he declines) × the value of the pick in the slot his market and status imply. The selling club's tier (revenue-sharing recipient, tax payor, or neither) and the $50M threshold set the slot.
- **Player.** A traded player's market may improve because no QO penalty is attached (Harrigan 2026, Skubal example).

I did not research draft-pick values themselves.

---

## Q4. Marginal value of a win (the win curve), deadline odds changes, and deadline outcomes

### Q4 source table

| # | Source | Published | Data / method | Key numbers | Caveats | Flag | URL |
|---|---|---|---|---|---|---|---|
| 1 | Neil deMause, Baseball Prospectus, "When Is A Win Not A Win?: Improving on MP/MW" (summarizes Nate Silver's win curve from *Baseball Between the Numbers*, 2006) | 2007-02-08 | Silver's marginal-revenue scale, 2006 dollars (2005 figures inflated by 8%) | The 90th win generates $4,744,481, or 5.88 "weighted wins", against $806,597 for a replacement-level win. The curve has a large lump from 80 to 98 wins. | Secondary account of Silver; the chart is an image. | S | https://www.baseballprospectus.com/?p=5852 |
| 2 | Vince Gennaro, The Hardball Times, "Diamond Dollars: The Economics of Winning in Baseball (Part 1)" | 2007-03-22 | Team-specific revenue regressions (2006 win curve) | Average 81st win $0.9M (by team $0.5–1.4M). Average 90th win $2.8M ($1.6–4.3M). Five-win gains: 78→83 wins averages $4.2M, 86→91 wins averages $11.7M (NYY $18.4M, PIT $7.3M). | 2006–07 economics. | S | https://tht.fangraphs.com/diamond-dollars-the-economics-of-winning-in-baseball-part-1 |
| 3 | Vince Gennaro, SABR *Baseball Research Journal* 38(1), "Estimating the Dollar Value of Players" | Summer 2009 | Attendance and revenue regressions; logistic playoff-probability model (2002–08) | Wins move revenue mainly between 70 and 100. A postseason appearance is worth $30–40M NPV for mid-market teams and more than $50M for top-quartile teams; a title roughly doubles it. A 4-win player is worth $20.5M on an 88-win base but $10.5M on an 80-win base. Beltran at 5 WAR on an 85-win base: playoff odds 21%→65%, value $26.2M, of which $19.8M is postseason. | 2009 dollars; team-specific. | S | https://sabr.org/journal/article/estimating-the-dollar-value-of-players/ |
| 4 | John D. Burger & Stephen J.K. Walters, *Journal of Sports Economics* 4(2):108–125, "Market Size, Pay, and Performance" (peer-reviewed) | 2003 | MLB, 1995–1999 | Per the abstract: market size and expected team performance interact to raise the marginal value of wins significantly. The largest markets value a given player about 6× what the smallest do, and becoming a contender raises a player's value about sixfold. | Abstract only (paraphrase). DOI 10.1177/1527002503004002002. | S | https://ideas.repec.org/a/sae/jospec/v4y2003i2p108-125.html |
| 5 | Anthony Krautmann & James Ciecka, *Journal of Sports Economics* 10(2):168–179, "The Postseason Value of an Elite Player to a Contending Team" (peer-reviewed) | 2009 | MLB, 2004–2007 | Per the abstract: about 4 extra home playoff games on average, an expected revenue gain of about $11M from making the playoffs. Contenders pay elite players about $2.8M more, a 40% premium. | Abstract only. DOI 10.1177/1527002508321457. | S | https://ideas.repec.org/a/sae/jospec/v10y2009i2p168-179.html |
| 6 | Matt Swartz, FanGraphs, "Valuing Midseason Trade Targets" | 2012-07-26 | Splits win value using Gennaro's figures; playoff odds per win | About 75% of a win's market value comes from its effect on playoff odds. For the most competitive teams, playoff odds per win are about 6% preseason vs nearly 11% at the deadline. For contenders a win is "worth about 44% more now than it was in April" (more than $9.1M vs about $6.3M preseason). | 2012 format (second wild card just added); illustrative teams. | S | https://blogs.fangraphs.com/valuing-midseason-trade-targets |
| 7 | Max Gruber, The Hardball Times, "Rethinking the Win Curve" | 2017-11-21 | Silver-style curve with projection uncertainty (SD 8 wins) | The most valuable wins before the season are 85–95. An 81-win team should "never pay more than about $6.5 million" per projected win. Its peak wins are worth more than $10M. The deadline curve has "a much larger peak" (not quantified). | Hypothetical curve. | S | https://tht.fangraphs.com/rethinking-the-win-curve/ |
| 8 | Eno Sarris, FanGraphs, "Which Teams Most Need the Next Win?" | 2017-11-22 | Gruber's curve applied to projections | The curve is steepest from about 77 to 84 projected wins. | Theoretical; based on older research. | S | https://blogs.fangraphs.com/which-teams-most-need-the-next-win |
| 9 | Jonah Keri, Grantland, "What Is the MLB Win Curve Anyway?" | 2013-01-23 | Explainer built on Gennaro | Location on the curve "often trumps market size". MIN 86→91 wins is worth $6.8M. | Popular explainer. | S | https://grantland.com/the-triangle/what-is-the-mlb-win-curve-anyway/ |
| 10 | Neil Paine & Nate Silver, FiveThirtyEight, "Did Your Team Blow It At The Trade Deadline?" (introduces the Doyle Number) | 2015-08-04 | Odds of reaching the Division Series from true talent and coin-flip odds; title odds by binomial series; six future seasons | Title odds given a Division Series berth: 80-win talent about 5%, 90-win 12%, 100-win 24%. Marginal title odds keep accelerating up to about 118-win talent. The average team starts with a 27% chance of reaching the Division Series, and teams below that at the deadline should usually sell. Doyle numbers ranged from 2.07 (STL) to 0.00 (PHI). | Objective is championships; ignores the wild-card game; rentals only. Wayback copy. | V | https://fivethirtyeight.com/features/did-your-team-blow-it-at-the-trade-deadline/ |
| 11 | Neil Paine, FiveThirtyEight, Doyle updates | 2016-07-25; 2017-07-18; 2022-07-28 | Same model | 2016: league-average Doyle 0.62; CHC 2.01. 2017: CLE 1.48, NYM 0.08; Quintana for multiple years raised CHC from 0.66 to 1.31. 2022: the expanded postseason "depresses" the value for good-but-not-great teams, and only 7 teams were above 1.0. | — | V | https://fivethirtyeight.com/features/should-your-team-buy-or-sell-at-the-mlb-trade-deadline/ ; https://fivethirtyeight.com/features/a-buyers-and-sellers-guide-to-the-mlb-trade-deadline/ ; https://fivethirtyeight.com/features/mlbs-expanded-postseason-changed-the-trade-deadline-and-maybe-not-for-the-better/ |
| 12 | Neil Paine (Substack), "Who Should Buy — And Sell — At the 2024 MLB Trade Deadline?" | 2024-07-23 | Doyle rebuilt for the 12-team format; adds age, payroll and farm quality | PHI 2.11 (rank 1); CWS 0. | No formula published. | S | https://neilpaine.substack.com/p/who-should-buy-and-sell-at-the-2024 |
| 13 | Sam Miller, ESPN, "Hey bubble teams, how much is a wild-card spot worth?" | 2019-07-29 | 63 teams since 2014 with ≥25% playoff odds on July 31 | Deadline activity score: division favorites 3.2 vs 2.6–2.9 for wild-card-dependent teams. Division winners average 8.7 playoff games vs 4.7 for wild cards. 27 of 28 wild-card teams (2012–2018) did not win the title. | Subjective activity scores. | S | https://www.espn.com/mlb/story/_/id/27245669/hey-bubble-teams-how-much-wild-card-spot-worth |
| 14 | Dan Szymborski, FanGraphs, "ZiPSing Up the Trade Deadline: 2025 Edition" | 2025-08-01 | ZiPS standings with vs without the trades since July 16 | Largest playoff-odds gain: SD +12.2 points (75.9%→88.1%). Largest title-odds gain: SD +3.4 points. Largest sellers' losses: CLE −5.7, STL −5.4 points. | Projections, not outcomes. | S | https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2025-edition/ |
| 15 | Dan Szymborski, FanGraphs, "ZiPSing Up the Trade Deadline: 2026 Edition" | 2026-08-04 | Same method | Playoff odds: CLE +16.8 points (33.3%→50.1%), SD +8.6, PHI +5.6. Title odds: LAD +3.3 (19.8%→23.1%), CHC and BOS +1.7. Sellers: DET −22.3 points playoff / −2.9 title; BAL −17.5. | Projections. | S | https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2026-edition/ |
| 16 | Michael Baumann, FanGraphs, "Let's Judge Midseason Trades Now" | 2025-09-25 | 2025 midseason acquisitions; WAR and WPA for the new team | Of 144 players who played for their new club, 15 (about 1 in 10) added at least 1 win by WAR or WPA, and none reached 2. Best team totals: MIL 3.6 WAR, KC 2.6. | One season, regular season only. | S | https://blogs.fangraphs.com/lets-judge-midseason-trades-now/ |
| 17 | J.J. Cooper, Baseball America (deadline prospects; see Q1 #22) | 2026-07-24 | Deadline deals 2015–2025 | Prospect side as in Q1 #22. Traded big leaguers over the rest of the season: 42.5% produced ≥0.5 WAR, 23% produced ≥1 WAR, more than 3 in 10 were negative. | — | V | (see Q1) |
| 18 | Gabe Lacques, USA Today, "Seller beware? Stars aren't fetching much at the MLB trade deadline" | 2021-07-26 | 94 July deadline deals 2015–19; 204 prospects sent from buyers to sellers | 117 of 204 reached MLB. 38 of 204 produced ≥1.0 WAR for the acquiring club. 39 of the 117 major leaguers were below replacement. Prospects with ≥1 WAR by deadline year: 2015 14/28; 2016 7/37; 2017 9/48; 2018 3/59. | Journalistic analysis; the 2018–19 classes were immature. | S | https://sports.yahoo.com/seller-beware-stars-arent-fetching-122831719.html |
| 19 | Kieran Fitzgerald, RotoWire, "Buying vs. Selling at the MLB Trade Deadline: What History and Analytics Say" | 2025-06-20 | The 2024 deadline only. Crude prospect values: top-15 prospect = 1.0 WAR, 16–30 = 0.5, outside top 30 = −0.5. | Winners: buyers 24 of 56 team-sides (42%), sellers 17 (30%), both-buyer or both-seller 15 (27%). | One season; arbitrary prospect values. | S | https://www.rotowire.com/baseball/article/mlb-trade-deadline-buyers-vs-sellers-93711 |

### 4.1 Takeaways for the framework

1. **The win curve is nonlinear and depends on where a team sits.** The most valuable wins fall in roughly the 80–98 range on Silver's curve and 85–95 before the season on Gennaro's and Gruber's, with the steepest slope around 77–84 projected wins (Sarris/Gruber). The two peer-reviewed papers (Burger & Walters 2003; Krautmann & Ciecka 2009) confirm that contention and market size raise the marginal value of wins. A postseason appearance carried an NPV of about $30–40M for a mid-market team in 2009 dollars (Gennaro).
2. **The objective decides who should buy.** If the goal is making the playoffs, bubble teams gain most per win. If the goal is a championship, the Doyle analysis says top teams gain most, because title odds keep accelerating with talent (FiveThirtyEight 2015–2022). The expanded postseason since 2022 lowers the value for good-but-not-great teams (FiveThirtyEight 2022). No published, quantified win curve for the 12-team format was found.
3. **Deadline moves change odds only modestly.** The largest one-deadline gains in recent ZiPS before/after studies were +12 to +17 points of playoff odds and +3.3 to +3.4 points of title odds (2025–2026). Most buyers gained a few points.
4. **Realized deadline outcomes favor neither side clearly, and no rigorous multi-year buyer-vs-seller surplus study was found.** On the prospect side, about 70% of deadline-traded prospects end below 1 career WAR and about 6% reach 5+ (BA 2026). On the veteran side, only about 23% of acquired major leaguers produce ≥1 WAR after the trade (BA 2026), and about 1 in 10 midseason acquisitions add a full win (Baumann 2025). The one available buyer-vs-seller tally (RotoWire, 2024 only) is too crude to cite as evidence.

---

## Recommended inputs

### (a) Expected prospect surplus by pre-trade tier

**Method.** Three published frameworks were each converted to "surplus WAR", meaning WAR-equivalents after pre-arbitration and arbitration salaries and after discounting:

- **Edwards 2018:** PV WAR, which equals his dollar value divided by $9M.
- **TPOP 2018:** surplus divided by $8.5M.
- **Clemens 2026:** surplus divided by $11.23M, FanGraphs' one-tier 2025-26 price.

For TPOP the rank tiers were used directly. For Edwards and Clemens, the §1.3 crosswalk mapped ranks to FV. **Central** is the median of the available methods; where only Edwards and Clemens cover a tier, central is Clemens, which is the more recent and models today's minors and upgrade odds. **Low** and **high** are the outer methods. For an FV-specific or hitter/pitcher-specific value, use §1.2.1 directly.

| Tier | Surplus WAR, low / central / high | 2026 $ at $11.23M/WAR, low / central / high | Mean team-control WAR (Clemens; TPOP in brackets) | P(reach MLB) | Basis |
|---|---|---|---|---|---|
| Top 25 | 5.8 / **6.3** / 7.8 | $65M / **$70M** / $88M | 10.5 [13.0] | ~97% | Low = Edwards (55–70 FV mix); central = Clemens; high = TPOP #1–25 |
| 26–50 | 3.3 / **3.9** / 4.1 | $37M / **$43M** / $46M | 6.6 [7.1] | ~96% | Low = Edwards; central = Clemens; high = TPOP #26–50 |
| 51–100 | 2.3 / **2.8** / 3.6 | $26M / **$31M** / $40M | 6.1 [4.1] | ~91% | Low = TPOP #51–100; central = Edwards 50 FV; high = Clemens 50 FV |
| Org top-10, not top-100 | 0.6 / **1.2** / 1.5 | $7M / **$13.5M** / $16.5M | 2.3 | not found (proxy: 57–70% of deadline-traded prospects reached MLB; USA Today 2021, BA 2026) | Low = Edwards 45/45+; central = Clemens 45/45+; high = Clemens including the residual 50 FV |
| Org 11–30 | 0.2 / **0.5** / 0.7 | $2.7M / **$5.4M** / $8M | 0.8 | not found | Low = Edwards 40/40+; central = Clemens; high = Clemens 40+ hitter |
| Unranked | 0.05 / **0.15** / 0.2 | $0.6M / **$1.7M** / $2M | 0.3 | not found (17.6% of all signed draftees) | Low = Edwards 35+ ($0.5M, via Clemens' Table 2); central = Clemens 35+ average; high = Clemens 35+ hitter |

**Applying these to 2014–2023 trades.** Multiply surplus WAR by that season's $/WAR from (b). Alternatively, use the contemporaneous nominal values: TPOP Dec 2014 ($6.5M/WAR), TPOP Feb 2016 ($8M), TPOP Feb 2018 ($8.5M), Edwards Nov 2018 ($9M). Note that Clemens 2026 builds in post-2021 minor-league timelines and Prospect Promotion Incentive effects, which slightly favors using the older studies for trades before 2020.

**Hitter vs pitcher.** At the same grade or rank, pitchers are usually worth less than hitters, but the gap varies by framework:

- **Clemens 2026:** pitchers are worth about 66–88% of hitters at 40–60 FV (for example 50 FV $33.5M vs $45M). The two are equal at 65–70 FV.
- **TPOP 2018:** about 70–90% by rank tier.
- **Edwards 2018:** 50–55 FV pitchers are worth about 74–75% of hitters, but 60–65 FV pitchers came out slightly above hitters.
- **Wang (1990s data):** top-10 pitchers were worth about 37% of top-10 hitters.

Use the §1.2.1 hitter and pitcher columns rather than a single blended tier value when the player's type is known.

### (b) $/WAR

| Use | Low | Central | High | Sources |
|---|---|---|---|---|
| **2026**, single number | $8.5M (FanGraphs 1–2 WAR tier, 2025-26: $8.51M; Rosen, first-year-only basis: about $8M) | **$11.2M** (FanGraphs one-tier, 2025-26: $11.23M; 2024–26 average $11.7M in 2025 $) | $12.8M (FanGraphs 2+ WAR tier, 2025-26: $12.84M; Clemens' prospect model uses $13M above 2 WAR) | Clemens 2026-02-24; Rosen 2026-01-14 |
| **2026**, tiered (preferred) | — | 0–1 WAR **$6.7M**; 1–2 WAR **$8.5M**; 2+ WAR **$12.8M**. Pooled 2020–26 four-tier: $7.4M / $8.6M / $10.5M / $12.3M | — | Clemens 2026-02-24 and 2026-02-26 |
| **2014–2023**, period range (nominal) | $6.0M (2013-14 median $5.9M, Cameron 2014; 2021 market $5.5–5.9M, Clemens 2021 and Szymborski 2021) | **$8.5M** (Edwards 2018–20 three-offseason average $8.6M; TPOP 2018 $8.5M; Swartz 2014–16 average about $8.7M) | $10.5M (Swartz 2017 $10.5M; FanGraphs 2020–23 average $9.8M and 2022 $11.24M, both in 2025 $) | As cited |
| **2014–2023**, per-season central (nominal unless noted) | — | 2014 $7.7M; 2015 $8.7M; 2016 $9.6M; 2017 $10.5M (Swartz). 2018 $9.3M; 2019 $7.8M; 2020 $9.1M (Edwards). 2021 $5.9M (Szymborski). 2022 $8.5M (Clemens 2021, partial). 2023 $10.3M (Clemens 2026, in 2025 $). | — | §2.1 |

**Relievers.** Do not price relievers at the starter/position-player rate. The median 2020s reliever contract cost more than $15M per projected WAR (Rosen 2026), and the FanGraphs tiers exclude relievers. Use a leverage-adjusted measure, or a separate reliever price.

### (c) Other parameters, if needed (all sourced above)

- **Deadline premium for contenders' wins.** About ×1.44 versus preseason (Swartz 2012; 2012 playoff format). Use it as a sensitivity, not a base value.
- **Exchange rate of current wins for future wins.** Doyle Numbers run from 0 to about 2.1 (FiveThirtyEight 2015–2024). Sell if Division Series odds at the deadline are below about 27% (2015 format).
- **Value of a playoff berth.** $30–40M NPV mid-market, more than $50M for big markets (Gennaro 2009, 2009 $). About $11M in expected postseason gate (Krautmann & Ciecka 2009, 2004–07 data).
- **QO amounts.** Use §3.2. Deadline acquirers have no QO rights (§3.3).

---

## Numbers I could NOT verify (do not use without a primary source)

1. **Wang's bust rates for Sickels B and C grades** (B: hitters 59%, pitchers 52%; C: hitters 83%, pitchers ~75%). They appear only in Erik Manning's 2009 FanGraphs summary. The BTN Nov 2007 PDF that Manning cites covers only BA Top 100 tiers.
2. **Two figures attributed to Silver**: "$750K per win ignoring the playoffs" and "~$30M per playoff appearance". Seen only in a search snippet of a later BP article, not in a source I read. The figure I did verify is deMause's (2007): $4.74M for the 90th win vs $0.81M for a baseline win.
3. **McKinney's (2011) data tables.** They are images. Only his text conclusions were verified. Use Perez (2013) for tabulated rates.
4. **Kiley McDaniel's 2014–15 FanGraphs FV dollar table.** Not located.
5. **A Matt Eddy (Baseball America) study of Top 100 success rates by tier.** Not located. The closest BA work is Cooper (Jan 2026) on MLB arrival and career WAR, and Cooper (Jul 2026) on deadline prospects.
6. **MLB arrival or regular rates by organization rank** (top-10 vs 11–30 vs unranked). No published primary numbers found. Daily (2021) shows only heat maps. BA's 2021 article on farm systems and regulars is paywalled; its teaser says about 11 regulars per system for 1998–2012.
7. **Nominal, full-market $/WAR for 2022 and 2023.** Only the 2025-dollar figures (Clemens 2026) and a partial, pre-lockout 2022 figure (Clemens 2021) exist in what I found.
8. **Swartz's 2018–2022 forecasts** ($11.1M → $13.9M). These are forecasts. Later projection-based estimates for those seasons were lower ($7.8–9.5M), so do not treat the forecasts as realized prices.
9. **The "similar study of the 2017 class"** that Edwards (2020) mentions as matching his $8.6M. Not located.
10. **Zimmerman's *THT Annual 2016* article.** Not seen; only the FanGraphs conversion table was read.
11. **The 2013-14 QO amount.** MLB.com says $14.1M and MLBTR's 2025 recap says $14.4MM. MLB.com was used.
12. **The length of the QO decision window.** It differs by source and year: 10 days (2017), 15 days (2025), about one week (2026).
13. **Widely repeated claims with no traceable primary study:**
    - "Sellers usually win deadline trades": no multi-year study found.
    - "Every champion since 2010 made a significant deadline addition": theScore asserts it without a comparison group, so it suffers from selection bias.
    - "$8M per WAR" as a universal rule of thumb: it traces only to specific studies' assumptions, such as TPOP 2016.
14. **The two peer-reviewed papers** (Burger & Walters 2003; Krautmann & Ciecka 2009) were read only at the abstract level.
15. **"About 70% of top-100 prospects fail."** This is traceable (McKinney 2011; Perez 2013), but it depends on their definition of failure (average under 1.5 fWAR per season in team control). It is not a general bust rate.

## Local copies (downloads_D) and retrieval notes

The Wayback or direct copies are saved in a local research cache (not included in this repository):

- `wb_fg_clemens2026_intro.html`, `wb_fg_clemens2026_details.html`, `wb_fg_clemens2025_outcomes.html`
- `wb_fg_edwards_update.html`, `wb_fg_edwards_outside100.html`
- `wb_fg_dollars_per_war_2026.html`, `wb_fg_swartz2017.html`, `wb_fg_edwards2020_cost.html`, `wb_fg_szym2021.html`, `wb_fg_clemens2021.html`
- `tpop_2018.html`, `wb_piratesprospects_2012.html`, `camden_perez_2013.html`, `wb_mckinney_2011.html`
- `ba_cooper_top100_2026.html`, `ba_cooper_deadline_2026.html`
- `mlb_pipeline_20yrs.html`, `mlb_qo_history.html`, `mlb_2026_deadline_qo.html`, `mlb_2017_cba_deadline_faq.html`
- `wb_538_top100.html`, `wb_538_blow_it.html`, `wb_538_buy_or_sell.html`, `wb_538_buyers_sellers_guide.html`, `wb_538_expanded_postseason.html`
- `btn/btn2007-11.pdf` (+ `.txt`)

Retrieval notes:

- FiveThirtyEight URLs now redirect to ABC News, so Wayback copies were used.
- The Royals Review page returns 403 to automated requests, so a Wayback copy was used.
- The original Pirates Prospects URL returns 404.
- The tier arithmetic in §1.3, §1.4 and (a) is reproducible with `scripts_D/tier_calc.py`.
