# Historical deadline trades H14–H25: research notes (batch B)

Companion to `hist_assets_B.csv` (58 rows). Compiled 2026-11-30.

## Method and conventions

- **Asset lists** were checked against the MLB Stats API transaction feed (`typeCode` "TR"), e.g. `https://statsapi.mlb.com/api/v1/transactions?startDate=2017-08-30&endDate=2017-09-01&sportId=1`, then against team press releases on MLB.com.
- **Later flips** come from `https://statsapi.mlb.com/api/v1/people/{id}?hydrate=transactions`, which was pulled on 2026-11-30. Events after mid-2026 (for example Hassell, Rogers, Kremer and Gray) rest on the Stats API alone.
- **Rankings.** MLB Pipeline is the primary source. When the only source is an MLB.com article or team release from the trade day, the CSV labels it "same-day article citing pre-trade list". BA ranks and conflicts between sources are in the `notes` column.
- **Contracts** come from Baseball-Reference salary tables and Wayback snapshots of Cot's Baseball Contracts, where one exists near the trade date. MLB.com and MLB Trade Rumors pieces from the trade date were also used.
- **Projected control years.** A control year marked "projected" is derived from service time. It was not stated in a contemporaneous source.
- **Timing of MLB Pipeline list updates** (verified from MLB.com timestamps):

| Season | Update before the trades | Midseason re-rank |
|---|---|---|
| 2017 | — | 2017-07-24, before H14 |
| 2018 | Top-100 tweaks 2018-06-21, the latest list at H15 | Top 100 and team Top 30s on 2018-07-26: after H15, before H16 |
| 2021 | — | 2021-08-19, after H18–H20, so July 2021 ranks are in-season versions of the preseason lists |
| 2022 | Top-100 update 2022-07-06 | Mid-August, after H21–H23 |
| 2023 | Top-100 update 2023-06-26 | 2023-08-10/11, after H24–H25 |

---

## H14 — 2017-08-31: Astros get Justin Verlander from Tigers

**Confirmed assets, with corrections**
- HOU received RHP Justin Verlander, cash, and a player to be named later.
  - **Correction:** the PTBNL was missing from the original list. The Tigers sent OF Juan Ramírez (18, GCL) on 2017-10-13 to complete the deal ([MLBTR 2017-10-13](https://www.mlbtraderumors.com/2017/10/astros-acquire-juan-ramirez-from-tigers-to-complete-verlander-trade.html); Baseball-Reference Verlander transactions).
  - **Cash detail:** reported at the time as $16M ($8M in each of 2018 and 2019). Cot's (2017-10-20 snapshot) lists $17,355,191 total: $1,355,191 on 10/15/17 plus $8M on each of 6/15/18 and 6/15/19.
- DET received RHP Franklin Pérez, OF Daz Cameron and C Jake Rogers.
- The deal was finalized just before midnight ET on 8/31. The Stats API gives effectiveDate 2017-09-01.

**Contract nuance.** Cot's says Verlander kept full no-trade protection and agreed to waive the $22M 2020 vesting option. So control ran through 2019 at the time of the trade. After the trade, he signed a new HOU contract running from 2020 (Baseball-Reference lists $33M for 2020).

**Contemporaneous reaction** ([MLBTR, "Reactions to the Justin Verlander deal", 2017-09-02](https://www.mlbtraderumors.com/2017/09/reactions-to-the-justin-verlander-deal.html))
- Tigers GM Al Avila called it an "obvious rebuild move."
- FanGraphs' Eric Longenhagen, as summarized there, ranked Pérez as Detroit's No. 2 prospect. He called Cameron a "fringe-to-average hitter with fringe game power."

**Later flips and outcomes**
- **Cameron:** DET lost him on a waiver claim to BAL on 2022-11-09.
- **Pérez:** released 2021-05-12, re-signed to a minor-league deal 2021-05-18, released 2023-08-04. He never reached MLB.
- **Rogers:** DET designated him on 2026-07-28 and traded him to BAL on 2026-07-30 for RHP Zane Barnhart.
- **Ramírez:** released by the HOU organization 2020-05-28.

**Open questions**
- What the 2017 cash payment ($1.36M per Cot's) relates to; it may be the "PTBNL or cash" clause.
- MLB Pipeline Astros Top 30 publication date. The org ranks come from the same-day articles.

---

## H15 — 2018-07-18: Dodgers get Manny Machado from Orioles

**Confirmed assets.** The list is correct as given: Yusniel Díaz, Dean Kremer, Rylan Bannon, Breyvic Valera and Zach Pop for Machado. There was no cash.
- The agreement leaked on All-Star night (7/17). It became official 7/18 after medical reviews.
- Pop had been promoted to AA two days before the trade.

**Contemporaneous reaction**
- [MLB.com/MLB Pipeline, 2018-07-19](https://www.mlb.com/news/yusniel-diaz-headlines-orioles-prospect-haul-c286411150): getting "five quality prospects for Machado, a free agent at the end of the season, was a win" for Baltimore. Four of the five slotted straight into the O's Top 30.
- Baseball Prospectus' Wilson Karaman, via [CBS, 2018-07-18](https://www.cbssports.com/mlb/news/orioles-trade-manny-machado-for-five-prospects-expert-weighs-in-on-baltimores-haul/): "I like this deal on both sides… a nice mix of quality and quantity."

**Later flips and outcomes**
- **Valera:** traded to SF for cash 2019-01-05.
- **Pop:** taken by ARI on 2020-12-10, Rule 5 draft day (the Stats API logs it as a claim), and immediately traded to MIA.
- **Bannon:** claimed by LAD on 2022-08-08.
- **Díaz:** outrighted 2022-11-10, then elected free agency.
- **Kremer:** traded to MIN on 2026-08-01 for OF Jhomnardo Reyes.
- **Machado:** left LAD as a free agent (signed with SD on 2019-02-21).

**Open questions**
- Valera's 2018 salary and service time. Cot's shows "1 year (2018)" with no amount.
- Whether Pop was in the Dodgers' Top 30. Same-day sources give him no rank.
- Exact version and date of the Dodgers Top 30 list.

---

## H16 — 2018-07-31: Pirates get Chris Archer from Rays

**Confirmed assets.** Tyler Glasnow, Austin Meadows and a PTBNL went to TB. The PTBNL was **RHP Shane Baz, named 2018-08-14** (Stats API; [MLB.com](https://www.mlb.com/news/shane-baz-to-rays-to-complete-archer-trade-c290301594)). There was no cash. No correction needed.

**Rankings notes**
- Glasnow (2017) and Meadows (2018) had used up rookie eligibility. Their most recent pre-trade ranks are the MLB Pipeline preseason lists: Glasnow No. 9 in 2017, Meadows No. 45 in 2018.
- Baz's No. 98 is derived from the 2018-07-26 midseason re-rank: "-31" from preseason No. 67.
  - MLB.com later printed No. 97 (2018-08-01) and No. 95 (2018-08-14), after graduations.

**Contemporaneous reaction** ([MLBTR poll, 2018-08-01](https://www.mlbtraderumors.com/2018/08/mlbtr-poll-grading-the-chris-archer-trade.html))
- "Until we know the final piece of the deal, it's a bit difficult to assess it fully."
- It flagged Glasnow's walks (5.5 BB/9) and noted Meadows "had slid down prospect rankings."
- On Archer: "isn't an ace," but "a sensible baseball swap."

**Later flips and outcomes (TB side)**
- **Meadows:** traded to DET on 2022-04-05 for Isaac Paredes plus a Competitive Balance Round B pick ([MLB.com release](https://www.mlb.com/press-release/press-release-rays-acquire-paredes-draft-pick-from-tigers-for-meadows)).
- **Glasnow:** traded with Manuel Margot and cash to LAD on 2023-12-16 for Ryan Pepiot and Jonny DeLuca.
- **Baz:** traded to BAL on 2025-12-19 for C Caden Bodine, OF Slater de Brun, RHP Michael Forret, OF Austin Overn and the 2026 Competitive Balance Round A pick (No. 33).

**PIT side.** PIT bought out Archer's 2021 option ($250K buyout per Baseball-Reference). He re-signed with TB as a free agent in February 2021.

**Open questions**
- Meadows' 2018 salary (Baseball-Reference has no entry).
- Glasnow's and Meadows' control years are projections from service time.
- Baz's exact rank on 7/31 (98 derived vs. 97 printed 8/1).

---

## H17 — 2019-07-28: Mets get Marcus Stroman from Blue Jays

**Confirmed assets.** Stroman plus cash for Anthony Kay and Simeon Woods Richardson. Cash was **$1.5M** (NY Post's Joel Sherman via [MLBTR](https://www.mlbtraderumors.com/2019/07/mets-to-acquire-marcus-stroman.html)). No correction needed.

**Contemporaneous reaction**
- [MLBTR, 2019-07-28](https://www.mlbtraderumors.com/2019/07/mets-to-acquire-marcus-stroman.html): "At first glance, it's a somewhat puzzling acquisition for a team that doesn't boast an especially deep farm system and yet isn't in a position to contend immediately."
- [MLB.com, 2019-07-28](https://www.mlb.com/news/marcus-stroman-deal-to-mets) called the Mets "the Trade Deadline's flashiest buyers" in a move "further weakening a system" already thinned by the Kelenic/Dunn trade.

**Later flips and outcomes (TOR side)**
- **Woods Richardson:** flipped to MIN on 2021-07-30 with Austin Martin in the José Berríos trade. MIN returned him to TOR for cash on 2026-06-03.
- **Kay:** TOR lost him on a waiver claim to CHC on 2022-12-23.

**NYM side.** Stroman re-signed on 2020-11-11 ($18.9M for 2021 per Baseball-Reference), then left as a free agent after 2021.

**Open questions**
- MLB Pipeline Mets list version and date.
- The cash amount rests on one press report.

---

## H18 — 2021-07-30: Dodgers get Max Scherzer and Trea Turner from Nationals

**Confirmed assets.** Keibert Ruiz, Josiah Gray, Gerardo Carrillo and Donovan Casey went to WSH. **There was no cash:** the Dodgers took on all remaining salary ([MLBTR](https://www.mlbtraderumors.com/2021/07/dodgers-making-significant-progress-on-deal-to-acquire-max-scherzer-trea-turner.html)). No correction needed.

**Contracts**
- **Scherzer:** 2021 salary of $35M, all of it deferred (paid $15M per year, 2022–28). The payroll figure is $34,503,480 per Cot's and Baseball-Reference.
- **Turner:** $13M, acquired with $4,543,011 remaining (Cot's). Under control through 2022.

**Contemporaneous reaction** ([CBS Sports, 2021-07-30](https://www.cbssports.com/mlb/news/max-scherzer-trade-grades-dodgers-ready-to-defend-world-series-title-after-six-player-swap/))
- Dodgers: A. Nationals: A.
- "Teams simply aren't willing to give up value for a half-year rental anymore… Turner's year-plus of remaining team control is responsible for the package looking as good as it does."

**Later flips and outcomes**
- **Gray:** WSH designated him 2026-11-17; he elected free agency 2026-11-20.
- **Carrillo:** designated and outrighted in December 2022, left as a minor-league free agent 2023-11-06. He debuted with ARI on 2026-07-22.
- **Casey:** outrighted 2022-08-11, left as a free agent 2023-11-06.
- **Ruiz:** no transactions; still with WSH.
- **Scherzer and Turner** left LAD as free agents, signing with NYM (2021-12-01) and PHI (2022-12-08).

**Open questions**
- Gray's BA rank. The Nationals release says BA No. 59 overall and LAD No. 4. MLBTR says BA No. 56 and LAD No. 2. Both are dated 2021-07-30.
- Exact in-season version of the MLB Pipeline list behind Ruiz No. 41 and Gray No. 42.

---

## H19 — 2021-07-30: Mets get Javier Báez and Trevor Williams from Cubs

**Confirmed assets.** Báez, Williams and cash for Pete Crow-Armstrong. The cash amount is undisclosed (MLBTR). No correction needed.

**Contemporaneous reaction** ([CBS Sports, 2021-07-30](https://www.cbssports.com/mlb/news/javier-baez-mlb-trade-deadline-grades-mets-upgrade-at-steep-cost-while-cubs-get-a-for-rebuild-efforts/))
- Mets: C. Cubs: A.
- The Mets "gave up a legitimately good prospect for what amounts to two rental pieces."
- Crow-Armstrong was recovering from shoulder (labrum) surgery at the time.

**Later flips and outcomes**
- Crow-Armstrong has had no transactions with CHC; he debuted 2023-09-11.
- Báez left NYM as a free agent (signed with DET on 2021-12-01). Williams left after 2022 (signed with WSH).

**Open questions**
- Cash amount.
- Version and date of the MLB Pipeline Mets list (Crow-Armstrong No. 5; BA No. 6).

---

## H20 — 2021-07-26: Padres get Adam Frazier from Pirates

**Confirmed assets.** Frazier plus **$1.4M cash** for Tucupita Marcano, Michell Miliano and Jack Suwinski ([MLB.com](https://www.mlb.com/news/pirates-adam-frazier-trade); [MLBTR](https://www.mlbtraderumors.com/2021/07/padres-acquire-adam-frazier.html)). No correction needed.

**Contemporaneous reaction** ([MLBTR, 2021-07-26](https://www.mlbtraderumors.com/2021/07/padres-acquire-adam-frazier.html))
- "Pittsburgh fans expecting multiple top-100 type prospects may be disappointed by the return."
- It noted that Frazier's career line was "more solid than outstanding" (100 OPS+).

**Later flips and outcomes**
- **Frazier:** SD flipped him to SEA on 2021-11-27 for LHP Ray Kerr and OF Corey Rosier.
- **Marcano:** SD reclaimed him off waivers on 2023-11-02. MLB declared him permanently ineligible on 2024-06-04 for betting on baseball, including Pirates games in 2023 while he was injured ([CBS Sports](https://www.cbssports.com/mlb/news/mlb-gambling-scandal-padres-tucupita-marcano-banned-for-life-for-betting-on-baseball-games); Stats API "declared ineligible"). This matters for any outcome valuation.
- **Miliano:** elected free agency 2023-11-06.
- **Suwinski:** PIT designated him 2026-02-16; LAD claimed him 2026-02-21, and LAD later traded him to TB on 2026-08-03.

**Open questions**
- Marcano's BA rank: No. 8 per MLBTR, vs. BA's own same-day story, which said he was "set to rank" No. 7 in its midseason update.

---

## H21 — 2022-08-02: Padres get Juan Soto and Josh Bell from Nationals

**Confirmed assets.** MacKenzie Gore, CJ Abrams, Robert Hassell III, James Wood, Jarlin Susana and Luke Voit went to WSH. There was no cash.
- Voit was a late substitute after Eric Hosmer declined to waive his no-trade clause (MLB.com).
- No correction needed.

**Rankings notes**
- Gore and Abrams had graduated during the season. The CSV uses their 2022 preseason ranks: Abrams No. 9 overall (MLB Pipeline and BA) and Padres No. 1; Gore No. 86 and Padres No. 4.
- Hassell No. 21 and Wood No. 88 are from the current list at the trade, which was last updated 2022-07-06.

**Contracts (Cot's 2022-08-19 snapshot)**
- Soto: $17.1M, with $6,013,187 remaining. Free agent after 2024.
- Bell: $10M, with $3,516,484 remaining. Free agent after 2022.
- Voit: $5.45M, with two more years of control.

**Contemporaneous reaction** ([CBS Sports, 2022-08-03](https://www.cbssports.com/mlb/news/juan-soto-trade-grades-padres-get-a-for-landing-superstar-low-marks-for-nationals-despite-big-haul/))
- Padres: A. Nationals: D.
- "You've already lost if you find yourself trading a 23-year-old on a Hall-of-Fame track who has several more years of team control remaining."

**Later flips and outcomes**
- **Soto:** SD flipped him to NYY on 2023-12-07, with Trent Grisham, for Michael King, Kyle Higashioka, Randy Vásquez, Jhony Brito and Drew Thorpe.
- **Voit:** became a free agent 2022-11-18, at the non-tender deadline. The Stats API logs it as "elected free agency."
- **Gore:** WSH traded him to TEX on 2026-01-22 for 3B Gavin Fien, 1B Abimelec Ortiz, SS Devin Fitz-Gerald, RHP Alejandro Rosario and CF Yeremy Cabrera.
- **Hassell:** WSH designated him 2026-07-05 and outrighted him 2026-07-12. **They traded him to PIT for cash on 2026-07-16**, which confirms the flip cited in the task. He elected free agency 2026-11-02.
- Abrams, Wood and Susana have had no trades.

**Open questions**
- Exact publication dates of the 2022 preseason lists cited for Gore and Abrams.
- BA list dates. BA's Hassell No. 25 and Wood No. 62 were described as current in the 2022-08-02 Nationals release.

---

## H22 — 2022-08-01: Astros get Christian Vázquez from Red Sox

**Confirmed assets.** Wilyer Abreu and Enmanuel Valdez for Vázquez. There was no cash. No correction needed.
- Vázquez's $7M 2022 club option had been exercised. He was acquired with $2.5M remaining (Cot's 2022-08-13) and was a free agent after 2022.

**Contemporaneous reaction** ([FanGraphs, David Laurila, 2022-08-01](https://blogs.fangraphs.com/astros-acquire-christian-vazquez-from-red-sox-in-needed-catcher-upgrade/); quote extracted via an automated fetch, so check the wording)
- "The prospects the Red Sox are receiving in exchange represent a fair return, given that Vázquez is essentially a rental."

**Later flips and outcomes**
- **Valdez:** BOS designated him 2024-12-11 and traded him to PIT on 2024-12-15 for RHP Joe Vogatsky. He was later outrighted by PIT (2026-04-08) and elected free agency 2026-11-02.
- **Abreu:** still with BOS.

**Open questions**
- MLB Pipeline Astros list version. Valdez No. 29 and Abreu No. 30 come from MLB.com, published 00:39 ET on 8/2.

---

## H23 — 2022-08-01: Cardinals get José Quintana and Chris Stratton from Pirates

**Confirmed assets.** Johan Oviedo and Malcom Núñez for Quintana and Stratton. There was no cash. The Stats API gives effectiveDate 2022-08-02. No correction needed.

**Contemporaneous reaction** ([MLBTR, 2022-08-01](https://www.mlbtraderumors.com/2022/08/cardinals-finalizing-deal-for-jose-quintana.html))
- "It's an affordable gambit for the Cardinals" ($2M for Quintana, $2.7M for Stratton).
- For PIT, Oviedo is "controllable five years beyond the current season." Scouting reports give Núñez "little chance of sticking at third base."

**Later flips and outcomes**
- **Oviedo:** PIT traded him to BOS on 2025-12-04, with Tyler Samaniego and Adonys Guzman, for Jhostynxon Garcia and Jesus Travieso. BOS then traded him to ARI on 2026-11-20.
- **Núñez:** elected free agency 2025-11-06.
- **Stratton:** STL flipped him to TEX in H24 (2023-07-30).
- **Quintana:** left as a free agent.

**Open questions**
- Oviedo's exact 2022 salary (pre-arbitration).
- MLB Pipeline Cardinals list version (Núñez No. 10; BA No. 13).

---

## H24 — 2023-07-30: Rangers get Jordan Montgomery and Chris Stratton from Cardinals

**Confirmed assets, with correction**
- **Correction:** the Cardinals also sent **international signing bonus pool space** to Texas. Both clubs' releases list it ([Cardinals](https://www.mlb.com/press-release/press-release-cardinals-texas-rangers-announce-trade); [Rangers](https://www.mlb.com/press-release/press-release-rangers-acquire-lhp-jordan-montgomery-rhp-chris-stratton)). The amount is undisclosed.
- The rest of the list is correct: Tekoah Roby, Thomas Saggese and John King to STL.

**Contracts (Cot's 2023-09-07 snapshot)**
- Montgomery: $10M, with $3,387,097 remaining.
- Stratton: $2.8M, with $948,387 remaining.
- Both were free agents after 2023. King was under control through 2026 (MLBTR).

**Contemporaneous reaction** ([CBS Sports, 2023-07-31](https://www.cbssports.com/mlb/news/jordan-montgomery-trade-grades-rangers-earn-a-for-another-big-move-as-cardinals-acquire-prospects/))
- Rangers: A. Cardinals: B.
- "No one wakes up from a champagne hangover thinking about prospect rankings."

**Later flips and outcomes**
- **King:** elected free agency from STL 2025-11-21.
- Roby and Saggese have had no trades.
- Montgomery and Stratton left TEX as free agents.

**Open questions**
- Value of the bonus pool space.
- King's exact 2023 salary.

---

## H25 — 2023-08-01: Phillies get Michael Lorenzen from Tigers

**Confirmed assets.** Hao-Yu Lee for Lorenzen, one-for-one. There was no cash. No correction needed.
- Lorenzen was on a 1-year, $8.5M deal and a free agent after 2023, with no opt-outs.

**Contemporaneous reaction** ([FanGraphs, Davy Andrews, 2023-08-01](https://blogs.fangraphs.com/michael-lorenzen-heads-to-philadelphia-and-possibly-to-the-bullpen/); quote extracted via an automated fetch)
- "Lorenzen's versatility should prove a boon both down the stretch and in the postseason." Lee is "definitely a bat-first prospect."
- [BA, 2023-08-01](https://www.baseballamerica.com/?p=1277122): Lee was the Phillies' No. 8 prospect in BA's July 2023 update.

**Later flips and outcomes**
- **Lee:** no trades; he debuted with DET on 2026-04-17.
- **Lorenzen:** left PHI as a free agent.

**Open questions**
- MLB Pipeline Phillies list version (Lee No. 5).

---

## Cross-trade summary of unverified fields

- **Salaries not found:** Valera (2018), Meadows (2018), Gore, Abrams and Oviedo (2022), King (2023). All were pre-arbitration.
- **Amounts not found:** the H19 cash and the H24 bonus pool space.
- **Control years that are projections from service time**, not contemporaneous statements: Glasnow, Meadows, Gore, Abrams, Ruiz and Gray. For Ruiz and Gray, MLBTR said at the time they could not reach free agency before after 2027.
- **Org-list publication dates:** most MLB Pipeline team Top 30 dates are unverified. Those ranks come from team releases and MLB.com articles published on the trade day.
