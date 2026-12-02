# 2026 Trade Deadline: QO rules, team tax and revenue-sharing status, playoff odds, projections

Compiled 2026-11-30. The "at the time" fields use only material public on or before **2026-08-04**. Anything published later is tagged **[POST-DEADLINE]**. It is included only to settle rules or amounts, and is never used as the "at the time" value.

Companion table: `contracts_2026.csv`, in the same folder. It has 35 rows: every MLB-level or 40-man player in T01–T18.

---

## 0. Method and conventions

- **Sources used**
  - **Cot's Baseball Contracts.** The live site sits behind an Anubis bot challenge, so I read Wayback Machine captures of each team page from 2026-05-13 to 2026-08-04. The capture dates are in the CSV. Cot's service time is stated "through 2025 season".
  - **MLB Trade Rumors**, fetched directly.
  - **MLB.com**, fetched directly.
  - **FanGraphs**, through Wayback captures. Direct requests get a Cloudflare 403.
  - **MLB Stats API transactions**: the user's `tx_jun_aug.json`, used for IL, option and activation status on the trade dates.
  - **Not reachable**: Spotrac (403) and Baseball-Reference (Cloudflare).
- **How the remaining 2026 money is prorated**
  - Formula: salary × (days from the trade date to 2026-09-27, counting both ends) / 186. The season ran Mar 26 to Sep 27.
  - Days used: Aug 3 = 56, Aug 2 = 57, Aug 1 = 58, Jul 26 = 64.
  - MLBTR's published "remaining" figures differ by about ±1 day plus rounding. Its figure is given in the CSV notes wherever it published one.
  - Signing bonuses already paid are not counted.
- **Trade dates.** I used the dates in your list. The MLB API dates T04 as 2026-08-03 (announced 8/2) and T08 as 2026-08-02 (announced the evening of 8/1).
- **2026 MLB minimum salary: $780,000.** MLBTR restated it on 11/23/26 ("this year's $780K minimum") **[POST-DEADLINE]**. It is the 2022 CBA schedule.

---

## 1. Qualifying offer: rules and amounts

**Eligibility rules.** From MLBTR, 2026-06-09: https://www.mlbtraderumors.com/2026/06/mlbtr-estimates-2026-27-qualifying-offer-at-23-1mm.html
- The player must be a pending free agent.
- He must have spent the entire just-finished season with one club. Anyone traded in-season is ineligible.
- He must never have received a QO before.
- Clubs have until 5 days after the World Series to make the offer. Players normally get about 10 days to decide (12 in 2025-26).
- MLB.com said the expiring CBA (expires Dec 1, 2026) "shouldn't have any bearing on this year's QO process"; the rules were already locked in under the 2022-26 CBA. **[POST-DEADLINE, 2026-08-08]** https://www.mlb.com/milb/news/2026-trade-deadline-impact-on-qualifying-offer-free-agents

**Amount**

| Item | Value | Source / date |
|---|---|---|
| 2026-27 QO (official) | **$23.15MM** | MLBTR 2026-10-11 **[POST-DEADLINE]** https://www.mlbtraderumors.com/2026/10/each-teams-draft-compensation-for-losing-a-qualifying-offer-rejecting-free-agent.html ; AP (Ronald Blum) 2026-11-02 **[POST-DEADLINE]** https://www.news4jax.com/sports/2026/11/02/bednar-suzuki-arozarena-among-8-receiving-2315-million-qualifying-offers/ |
| Change vs. 2025-26 | +5.1% from $22.025MM. Highest since the system began (2012). | AP figure as summarized by Bleacher Report; the 11/2 AP story itself does not give the percentage. **[POST-DEADLINE]** |
| Pre-deadline public expectation | **~$23.1MM** (Ethan Hullihen's calculation, a 4.9% rise) | MLBTR 2026-06-09 (link above) |
| Prior values | 2025-26 $22.025MM; 2024-25 $21.05MM; 2023-24 $20.325MM | MLBTR 2026-06-09 |
| 2026-27 recipients (8, on Nov 2) | Bednar (NYY), Suzuki (CHC), Arozarena (SEA), Bauers (MIL), T. Rogers (BAL), Jeffers (MIN), B. Lowe (PIT), Morejon (SD). Decision deadline Nov 17. None of the players traded in T01–T18 was eligible. | AP 2026-11-02 **[POST-DEADLINE]** |

**Compensation pick if a QO'd player signs elsewhere.** Rules from MLBTR 2026-07-22 and 2026-10-11.

| Losing team's status | Pick |
|---|---|
| Revenue-sharing recipient, not over the CBT | After Round 1, before Competitive Balance Round A, if the player signs for **>$50MM** guaranteed. Otherwise after Competitive Balance Round B (usually about picks 70–75). |
| Neither recipient nor CBT payor | After Competitive Balance Round B, whatever the contract size. |
| CBT payor (that season) | After Round 4. |

- MLBTR 7/22 put a dollar gap on this for Detroit. The end-of-Round-1 slot was worth about $3.2MM in 2026. The first post-Round-4 comp pick (2026) was worth $569K.
- **[POST-DEADLINE]** Corroboration of the Orioles' recipient status: Trevor Rogers (kept by BAL) rejected the QO and signed with CHC for 5 years/$120MM. BAL received a pick after Round 1 (MLBTR 2026-11-24).

---

## 2. Team revenue-sharing and CBT status, 2026

**Category lists.** MLBTR's 2026-10-11 lists **[POST-DEADLINE]** are based on how clubs were classed the prior winter. MLB's official classifications come in early December. The pre-deadline 2025-10-19 MLBTR list (https://www.mlbtraderumors.com/2025/10/each-teams-draft-compensation-for-losing-a-qualifying-offer-rejecting-free-agent.html) puts WSH, SF, BAL and DET in the same non-tax categories.

- **Revenue-sharing recipients:** A's, Brewers, Cardinals, D-backs, Guardians, Mariners, Marlins, Orioles, Pirates, Rays, Reds, Rockies, Royals, Tigers, Twins.
- **Neither recipient nor payor:** Angels, Astros, Giants, Nationals, Rangers, White Sox.
- **2026 CBT payors:** Blue Jays, Braves, Cubs, Dodgers, Mets, Padres, Phillies, Red Sox, Yankees.

| Team (role) | Category | Pre-deadline CBT position (source, date) |
|---|---|---|
| **Tigers** (seller: Skubal, Mize, Rogers) | Revenue-sharing recipient (MLBTR 7/22/26) | About **$1.643MM over** the $244MM threshold (MLBTR 7/22). About **$1MM over** after the Jake Rogers deal (MLBTR 7/30). The Skubal trade "pretty much guarantees Detroit will stay under" (MLBTR 8/2). Detroit is absent from the final 2026 payor list (10/11) **[POST-DEADLINE]**. |
| **Nationals** (Griffin, García, Mead) | Neither | Fourth-lowest payroll (MLBTR 7/22). |
| **Mets** (Peralta, Holmes, Taylor) | CBT payor, top tier | CBT payroll **$380,594,134** (MLBTR 7/21). MLBTR 8/2: a Peralta QO would yield a pick after Round 4. |
| **Giants** (Arraez, Ray, Miller, Ramos, Kilian) | Neither | "More than $20MM shy of the luxury tax threshold" (MLBTR 8/3, Ray post). |
| **Blue Jays** (Gausman, Varsho) | CBT payor | CBT payroll **$320.677MM**, est. $44.4MM tax (MLBTR 8/3, Soriano post). |
| **Orioles** (Ward, Rutschman, Rogers) | Revenue-sharing recipient | Well under. Opening Day payroll $160.9MM (Cot's). |
| Mariners / Marlins / Rays / Guardians | Recipients | n/a |
| Angels / Astros / White Sox | Neither | HOU CBT $235.77MM, about $7.5MM under (MLBTR 8/3). CWS payroll $89.4MM (MLBTR 7/23). |
| Dodgers | Payor, repeat, 110% rate on new money | CBT about $417MM (MLBTR 8/2). |
| Yankees | Payor, above the $304MM top tier, 6th straight year | MLBTR 8/2. |
| Phillies | Payor | About $321.4MM after Arraez/Kilian (MLBTR 8/3). |
| Padres | Payor | About $261.28MM before Mize/Ray; over the $264MM second tier after them (MLBTR 8/3). |
| Cubs | Payor | About $252.36MM (MLBTR 8/2). |
| Red Sox | Payor (MLBTR 10/11) **[POST-DEADLINE]** | No pre-deadline figure captured. |

---

## 3. QO relevance for each traded pending free agent

| Player (orig. team) | QO-eligible if kept? | Why | Comp pick if kept, QO'd, and he signed elsewhere | Key sources |
|---|---|---|---|---|
| Tarik Skubal (DET) | **Yes** | Pending FA, never QO'd, with DET all year. The trade made him ineligible. | DET was about $1MM over the CBT, so **after Round 4** if it stayed over. If DET got under, **after Round 1** (he would clear $50MM easily). **[POST-DEADLINE]** He signed with the Mets for 9 years/$450MM (11/25). | MLBTR 7/22, 7/30, 8/2; MLBTR 11/2 |
| Casey Mize (DET) | **Yes** ("near-lock to receive and reject a QO", MLBTR 7/28) | Pending FA, never QO'd | If DET under the CBT: **after Comp Round B**, or after Round 1 only if he signed ≥$50MM. If over: **after Round 4**. MLB.com (Beck, 8/3) simplified this as a pick "had he ... signed elsewhere for more than $50 million." | MLBTR 7/28; MLB.com 8/3 |
| Foster Griffin (WSH) | **Yes** (a "candidate for the qualifying offer", MLBTR 7/28) | Pending FA under his 1-year deal, never QO'd | **After Comp Round B** (WSH is neither recipient nor payor) | MLBTR 7/28; MLB.com 8/8 **[POST-DEADLINE]** |
| Freddy Peralta (NYM) | **Yes** | Pending FA. With NYM all 2026 (traded to them 1/21/26). | **After Round 4** (NYM pays the tax). **[POST-DEADLINE]** He signed with BAL for 5 years/$125MM. | MLBTR 8/2 |
| Clay Holmes (NYM) | **Only if he opted out** | The Yankees did not QO him after 2024 (MLB.com 8/8). He could opt out of $12MM for 2027, and did **[POST-DEADLINE]**. | After Round 4 | MLB.com 8/8; MLBTR 11/2 |
| Tyrone Taylor (NYM) | Technically yes, but not realistic | Pending FA, no prior QO in his Cot's history | After Round 4 | Cot's |
| Luis Arraez (SF) | **Yes** | MLBTR 7/28 referred to the Giants' would-be QO comp pick. The trade made him ineligible (MLB.com 8/8; MLBTR 11/2). | **After Comp Round B** | MLBTR 7/28, 8/3 |
| Daulton Varsho (TOR) | **Yes** | Pending FA, never QO'd | **After Round 4** (TOR pays the tax) | MLB.com 8/8 |
| Taylor Ward (BAL) | **Yes** (a QO candidate "if the O's hold them", MLBTR 7/28) | Pending FA, never QO'd. Traded to BAL in the offseason (11/18/25), so he was with them all season. | **After Comp Round B** (after Round 1 only if ≥$50MM; MLBTR predicted 1 year/$12MM) | MLBTR 7/28 |
| Kevin Gausman (TOR) | **No** | Accepted SF's $18.9MM QO in Nov 2020 | n/a | Cot's; MLBTR 6/9 |
| Robbie Ray (SF) | **No** | Rejected Toronto's QO after 2021 | n/a | MLB.com 8/8; MLBTR 11/2 |
| Jake Rogers (BAL) | **No** | Not with one club all season (DET, then BAL on 7/30) | n/a | MLBTR 7/30 |

The other MLB players in these deals were not pending free agents: Rutschman, García Jr., Castillo, Domínguez, Soriano, Hicks, Ramos, Mayer, Early, Mead, Miller and others. Their QO status is N/A.

---

## 4. Contemporaneous playoff odds

### 4a. FanGraphs Playoff Odds: archived snapshots from before the deadline

Sources:
- 8/1 run: `https://web.archive.org/web/20260801141453/https://www.fangraphs.com/standings/playoff-odds/fg/div`. Data timestamp 2026-08-01 14:12 UTC (records through 7/31).
- 8/2 run: `https://web.archive.org/web/20260802195842/https://www.fangraphs.com/standings/playoff-odds/fg/div`. Data timestamp 2026-08-02 19:52 UTC (records through 8/1).

My inference: the 8/2 run appears to include the Skubal trade (announced about 16:05 UTC on 8/2). Detroit won on 8/1 but its odds still fell from 27.3% to 20.1%, while the Dodgers' World Series odds rose from 25.8% to 30.4%.

| Team | Record (8/1 run) | Playoff % 8/1 | Div % 8/1 | Record (8/2 run) | Playoff % 8/2 | Div % 8/2 | WS % 8/2 |
|---|---|---|---|---|---|---|---|
| Tigers (DET) | 52-58 | 27.3 | 16.3 | 53-58 | 20.1 | 12.3 | 1.1 |
| Red Sox (BOS) | 58-51 | 76.9 | 6.9 | 59-51 | 82.2 | 8.1 | 4.5 |
| Orioles (BAL) | 54-56 | 26.5 | 0.6 | 54-57 | 23.2 | 0.3 | 1.1 |
| Nationals (WSN) | 55-56 | 6.0 | 0.1 | 55-57 | 4.0 | 0.1 | 0.0 |
| Guardians (CLE) | 56-55 | 41.9 | 26.6 | 56-56 | 40.6 | 26.8 | 1.9 |
| White Sox (CHW) | 58-51 | 50.4 | 35.7 | 58-52 | 52.0 | 39.5 | 1.6 |
| Cubs (CHC) | 62-48 | 92.0 | 10.9 | 63-48 | 93.1 | 11.7 | 4.5 |
| Padres (SDP) | 56-54 | 24.1 | 0.0 | 57-54 | 24.5 | 0.0 | 0.6 |
| Blue Jays (TOR) | 51-59 | 7.9 | 0.0 | 52-59 | 9.1 | 0.0 | 0.4 |
| Mets (NYM) | 47-64 | 0.5 | 0.0 | 47-65 | 0.2 | 0.0 | 0.0 |
| Rays (TBR) | 64-45 | 98.3 | 49.6 | 65-45 | 99.0 | 59.1 | 6.8 |
| Dodgers (LAD) | 69-41 | 100.0 | 99.8 | 69-42 | 100.0 | 99.9 | 30.4 |
| Mariners (SEA) | 53-58 | 40.9 | 28.7 | 54-58 | 47.2 | 33.0 | 4.9 |
| Yankees (NYY) | 62-48 | 98.2 | 42.9 | 62-49 | 97.6 | 32.4 | 10.4 |
| Giants (SFG) | 47-63 | 0.3 | 0.0 | 47-64 | 0.1 | 0.0 | 0.0 |
| Phillies (PHI) | 57-53 | 68.4 | 8.8 | 58-53 | 69.7 | 8.0 | 4.5 |
| Astros (HOU) | 56-55 | 45.7 | 33.2 | 57-55 | 50.9 | 36.8 | 2.9 |
| Marlins (MIA) | 56-55 | 19.7 | 1.0 | 57-55 | 20.3 | 0.7 | 0.4 |
| Angels (LAA) | 42-68 | 0.0 | 0.0 | 42-69 | 0.0 | 0.0 | 0.0 |

A third capture was taken at 2026-08-02 21:55 UTC (`.../playoff-odds/fg/lg`). It includes some 8/2 day games, for example DET 20.5%, BOS 81.7%, CHW 57.2%, TBR 98.6%. I found no archived FanGraphs odds data from 8/3 or 8/4: the odds-graph pages captured then load their data client-side, so the captures contain no numbers.

### 4b. Odds quoted by MLBTR before the deadline (FanGraphs and Baseball Prospectus PECOTA)

| Team | Figure | Source (date) |
|---|---|---|
| Rays | FanGraphs 98.4%; PECOTA 99.6% | MLBTR "Rays Interested In Zach Neto" (2026-07-28) |
| Blue Jays | FanGraphs 7.1%; PECOTA 9.1% | MLBTR "Phillies Interested In Daulton Varsho" (2026-07-30) |
| Red Sox | FanGraphs 62.4% (at 52-49); 9.4% on June 24 | MLBTR Trade Deadline Outlook: BOS (2026-07-23) |
| Padres | FanGraphs 9.2% (51-53) | MLBTR Outlook: SD (2026-07-25) |
| Nationals | FanGraphs 3.6% (48-49) | MLBTR Outlook: WSH (2026-07-15) |
| Mets | FanGraphs 3.2% (36-51) | MLBTR Outlook: NYM (2026-07-03) |
| Tigers | "hovering around 30% in recent days" (no system named) | MLBTR Skubal trade post (2026-08-02) |
| Cubs / Orioles / Guardians / White Sox / Dodgers | Nothing quoted before the deadline beyond the FanGraphs snapshots above. The MLBTR Cubs outlook (7/16) is paywalled. | n/a |

### 4c. ZiPS view of the deadline (FanGraphs, Dan Szymborski, published 2026-08-04 18:05 UTC)

Source: https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2026-edition/ (Wayback capture 2026-08-04 21:40 UTC).

"Before" means the same simulation with every deal since the 7/26 Early-for-Mead swap unwound.

| Team | Playoff % after | Before | Diff | WS % after | Before |
|---|---|---|---|---|---|
| Guardians | 50.1 | 33.3 | +16.8 | 4.0 | 2.2 |
| Padres | 43.5 | 34.9 | +8.6 | 2.0 | 1.5 |
| White Sox | 52.9 | 45.4 | +7.5 | 1.5 | 1.5 |
| Phillies | 82.4 | 76.8 | +5.6 | 8.5 | 7.8 |
| Red Sox | 96.2 | 91.7 | +4.5 | 10.4 | 8.7 |
| Mariners | 50.8 | 47.2 | +3.6 | 4.5 | 4.9 |
| Cubs | 96.2 | 92.8 | +3.4 | 7.7 | 6.0 |
| Astros | 62.0 | 58.9 | +3.1 | 4.2 | 4.6 |
| Yankees | 97.3 | 94.9 | +2.4 | 11.8 | 11.0 |
| Rays | 95.9 | 93.5 | +2.4 | 2.9 | 3.1 |
| Dodgers | 100.0 | 100.0 | 0.0 | 23.1 | 19.8 |
| Giants | 0.0 | 0.2 | -0.2 | 0.0 | 0.0 |
| Nationals | 0.1 | 0.4 | -0.3 | 0.0 | 0.0 |
| Mets | 0.0 | 0.4 | -0.4 | 0.0 | 0.0 |
| Blue Jays | 18.5 | 24.0 | -5.5 | 0.8 | 1.8 |
| Marlins | 12.4 | 21.0 | -8.6 | 0.2 | 0.6 |
| Orioles | 16.2 | 33.7 | -17.5 | 0.4 | 2.3 |
| Tigers | 9.9 | 32.2 | -22.3 | 0.3 | 3.2 |

ZiPS's playoff percentages are not the same as FanGraphs' depth-chart odds in 4a. They use a different method and were run on a different date. Do not mix the two series.

---

## 5. Rest-of-season player projections

- **Not found.** I found no contemporaneous ZiPS, Steamer or PECOTA rest-of-season projection quoted for Skubal, Rutschman, Griffin, García Jr., Early, Castillo or Holmes. I checked about 115 MLBTR posts from 7/1 to 8/4, all relevant MLB.com trade articles, and the archived FanGraphs deadline pieces from 8/3 and 8/4. FanGraphs projection pages are blocked to direct fetches and were not archived for those dates.
- The closest contemporaneous projection language is ZiPS on Castillo (FanGraphs, 8/4): "with Luis Castillo the 2026 version, not the 2022 one, the improvements amount to little more than added depth" for Chicago. The team-level ZiPS effects are in 4c.

---

## 6. Underlying-metric commentary from the time

**Foster Griffin**
- **MLBTR, 7/22 (Charlie Wright).** 2.68 ERA in 20 starts. "Griffin has outperformed his xERA by more than a run, but still has a respectable 3.61 xFIP and a 3.68 SIERA." https://www.mlbtraderumors.com/2026/07/nationals-reportedly-considering-keeping-foster-griffin.html
- **MLBTR, 7/26 (Mark Polishuk).** 2.76 ERA over 124 IP, 22.6% K, 45.5% GB, 5.6% BB. "Strong chase rate that somewhat offsets his middling strikeout and whiff rates." Also cites a 3.75 SIERA, 82.9% strand rate and .249 BABIP as signs "Griffin isn't pitching quite as well as his bottom-line numbers imply." https://www.mlbtraderumors.com/2026/07/rays-phillies-monitoring-foster-griffin.html
- **MLBTR, 8/3.** "While his walk rate is elite, Griffin's under-the-hood numbers are mostly average, and he has benefited from a .256 BABIP." 22.1% K and 5.7% BB over 129 1/3 IP.
- **MLB.com, 8/3.** 91.5 mph average fastball; succeeds by limiting walks (5.7%) and getting grounders.
- **ERA conflict:** MLB.com gives a 3.06 ERA and MLBTR's 8/3 post gives 3.15, both over 129 1/3 IP.

**Luis García Jr.**
- **MLBTR, 7/28.** His underlying approach "hasn't dramatically changed... He's swinging a little harder and getting a few more balls in the air". Extremely aggressive and rarely walks. First year as a full-time 1B, with league-average defense.
- **MLBTR, 8/2.** Hitting .283/.313/.560 with 23 HR in 374 PA. "Doesn't walk much and he is only productive against right-handed pitching, but his Statcast page is otherwise basically a sea of red." He had a 91 wRC+ in 2025 and was a non-tender candidate.
- **MLB.com tracker, 8/4.** .560 SLG, third in MLB.

**Adley Rutschman**
- **MLBTR, 8/3.** Since his 6/27/24 hand injury: .221/.306/.364 and 94 wRC+ in 944 PA.
- **MLB.com tracker, 8/4.** 115 OPS+ in 2026; 6.2 fWAR since the start of 2024.
- **MLB.com, Red Sox side, 8/3.** .799 OPS as a left-handed hitter vs .705 as a right-handed hitter in 2026.
- No Statcast expected-stats (xwOBA etc.) commentary on him was found.

**Other underlying-metric notes from the time**
- **Mize:** 2.70 ERA; xFIP and SIERA "about a run higher"; 3.08 xERA; 24.9% K (MLBTR 7/31).
- **Holmes:** 2.39 ERA / 3.21 FIP before the injury; sinker about 93 mph and 58% zone rate in rehab outings (FanGraphs 8/4).
- **Castillo:** 95.3 mph four-seamer, career-low 97 Stuff+, 19.4% K, 10.9% SwStr (MLBTR 8/1).
- **Soriano:** 13% SwStr, 31.8% chase (MLBTR 8/3).
- **Hicks:** 10.9% whiff (98th percentile), 9.5% K; below-average bat speed and EV (MLB.com tracker, MLBTR 8/3).
- **Kilian:** SIERA 3.42, xERA 3.33 (MLBTR 8/3).
- **Hoppe:** 2.88 FIP, 3.13 SIERA (MLBTR 8/3).
- **Ramos:** 13.7% barrel rate, 88th percentile (MLB.com tracker).
- **Erik Miller:** 15.7% BB (1st percentile), 31.7% K (95th percentile) (MLB.com tracker).
- **Arrighetti:** early 1.34 ERA against a 4.92 SIERA and 5.11 xFIP (MLBTR 7/25).

---

## 7. Notable contract wrinkles

- **Clay Holmes** could opt out of $12MM for 2027 (Cot's: 25 $13M, 26 $13M, 27 $12M). The Cubs were on the hook for about $15.9MM if he stayed. **[POST-DEADLINE]** He opted out.
- **Luis Castillo**
  - $22.75MM for 2027 is guaranteed.
  - $25MM 2028 vesting option: 180 IP in 2027 **and** an independent surgeon must clear him. A $5MM conditional club option applies instead after a long Tommy John-type IL stint.
  - Cot's lists a **$1M assignment bonus on any trade after 2025**. None of the trade coverage mentions it.
  - Cash in T08 went **from the White Sox to the Mariners**, "to account for Domínguez" (MLB.com, Daniel Kramer). That matches the API text, which lists cash among Seattle's assets. The White Sox also took all of Castillo's remaining money (about $30MM).
- **Seranthony Domínguez:** $7M for 2026 plus a $1M signing bonus, $10M for 2027, and a $12M 2028 mutual option with a $2M buyout.
- **Robbie Ray:** a $1M assignment bonus is triggered by each trade. The clubs reportedly split his remaining salary, although the API trade text lists no cash.
- **Kevin Gausman:** could block trades to 8 clubs (CWS, PIT, MIL, DET, SEA, NYM, ATH, CIN). The Cubs were not on the list.
- **Luis Arraez:** $12MM total, made up of a $10MM salary and a $2MM signing bonus. No no-trade clause.
- **Foster Griffin:** $5.5MM plus up to $1MM in performance bonuses (terms not public). He had only 1.034 years of MLB service, yet every outlet treated him as a pending free agent and QO candidate. That implies a contract clause guaranteeing free agency; I could not verify one.
- **Freddy Peralta:** his 2026 salary was the $8MM club option, with no buyout, from his 2020 Brewers extension.

---

## 8. Discrepancies and open questions

1. **Taylor Ward's 2026 salary.** MLB.com (1/9/26), Cot's and the MLBTR Top-50 all say $12.175MM. MLBTR's trade post says "$12.715MM", which looks like a typo. The CSV uses $12.175MM.
2. **Liam Hicks's control.** The MLB.com tracker says "under club control through the 2031 season". Cot's (1.000 service entering 2026) and MLBTR ("four and a half seasons") point to free agency after **2030**.
3. **Spencer Arrighetti's control.** MLBTR and MLB.com said on 8/3 that he was controlled through 2029. MLBTR's 10/2/26 arbitration list **[POST-DEADLINE]** shows 2.166 service after 2026, which makes him a Super Two (estimated cutoff 2.133). That means 4 arbitration years and free agency no earlier than after **2030**.
4. **Domínguez's remaining money.** MLBTR says about $15.2MM. The salary-only proration is about $14.18MM. The roughly $1M gap looks like the signing bonus.
5. **Undisclosed cash.**
   - T02: Baltimore to Boston, plus a PTBNL-or-cash going to Baltimore.
   - T08: White Sox to Mariners.
   - T16: Toronto to Houston.
   - T13: reported salary split between San Francisco and San Diego, with no cash in the API text.
6. **2026 pre-arbitration salaries not public.** River Ryan, Will Dion, Yovanny Cruz, Curtis Mead, Gage Workman, Spencer Arrighetti, Alex Hoppe and Miguel Mendez. Cot's lists only "1 year (2026)" for them, and Spotrac blocked access.
7. **Nolan Jones** was outrighted off the 40-man in March and is on an expiring $2M contract. His post-2026 status is unverified.
8. **Detroit's tax position if it had kept Skubal.** It was about $1MM over as of 7/30, so the comp-pick tier (after Round 1 or after Round 4) would have depended on other salary moves.
9. **Free-agency years for pre-arbitration players** are projections that assume full service accrual. They are marked "(est.)" in the CSV.

---

## 9. Main source index

| Source | URL | Published |
|---|---|---|
| MLBTR Skubal trade | https://www.mlbtraderumors.com/2026/08/dodgers-to-acquire-tarik-skubal.html | 2026-08-02 |
| MLBTR Tigers / luxury tax / comp pick | https://www.mlbtraderumors.com/2026/07/tigers-trade-rumors-tarik-skubal-luxury-tax-compensation-pick.html | 2026-07-22 |
| MLBTR Top 50 deadline candidates | https://www.mlbtraderumors.com/2026/07/top-50-deadline-trade-candidates.html | 2026-07-28 |
| MLBTR trade posts (Rutschman, Griffin, García, Mayer/Miller, Holmes/Taylor, Castillo, Soriano, Peralta, Gausman, Mize, Ray, Hicks, Arraez/Kilian, Varsho/Arrighetti, Ramos, Ward) | URLs listed per row in the CSV | 2026-08-01 to 08-03 |
| MLBTR QO estimate | https://www.mlbtraderumors.com/2026/06/mlbtr-estimates-2026-27-qualifying-offer-at-23-1mm.html | 2026-06-09 |
| MLBTR comp categories (2025-26) | https://www.mlbtraderumors.com/2025/10/each-teams-draft-compensation-for-losing-a-qualifying-offer-rejecting-free-agent.html | 2025-10-19 |
| MLBTR comp categories (2026-27) | https://www.mlbtraderumors.com/2026/10/each-teams-draft-compensation-for-losing-a-qualifying-offer-rejecting-free-agent.html | 2026-10-11 **[POST-DEADLINE]** |
| MLBTR 2027 arbitration projections | https://www.mlbtraderumors.com/2026/10/projected-arbitration-salaries-for-2027.html | 2026-10-02 **[POST-DEADLINE]** |
| MLBTR Top 50 free agents | https://www.mlbtraderumors.com/2026/11/2026-27-top-50-free-agents-with-predictions.html | 2026-11-02 **[POST-DEADLINE]** |
| MLB.com Orioles arbitration settlements | https://www.mlb.com/news/gunnar-henderson-taylor-ward-avoid-arbitration-with-orioles-for-2026 | 2026-01-09 |
| MLB.com deadline deal tracker | https://www.mlb.com/news/mlb-trade-deadline-2026-deal-tracker | 2026-08-04 |
| MLB.com Castillo (Mariners side; cash direction) | https://www.mlb.com/news/luis-castillo-traded-from-mariners-to-white-sox | 2026-08-02 UTC |
| MLB.com QO deadline impact | https://www.mlb.com/milb/news/2026-trade-deadline-impact-on-qualifying-offer-free-agents | 2026-08-08 **[POST-DEADLINE]** |
| FanGraphs ZiPS deadline | https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2026-edition/ | 2026-08-04 |
| FanGraphs Cubs pitching (Holmes) | https://blogs.fangraphs.com/the-cubs-pitching-staff-is-no-longer-held-together-with-chewing-gum/ | 2026-08-04 |
| FanGraphs Playoff Odds (Wayback) | https://web.archive.org/web/20260801141453/https://www.fangraphs.com/standings/playoff-odds/fg/div ; https://web.archive.org/web/20260802195842/https://www.fangraphs.com/standings/playoff-odds/fg/div | captures 2026-08-01, 2026-08-02 |
| Cot's team pages (Wayback) | per-row in the CSV | captures 2026-05-13 to 2026-08-04 |
| AP QO recipients | https://www.news4jax.com/sports/2026/11/02/bednar-suzuki-arozarena-among-8-receiving-2315-million-qualifying-offers/ | 2026-11-02 **[POST-DEADLINE]** |

Raw downloads (HTML and extracted text) are in `downloads_C/`. The extraction scripts are in `scripts_C/`.
