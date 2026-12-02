# Historical deadline trades: contemporaneous asset notes (set A)

Compiled 2026-11-30. Goes with `hist_assets_A.csv` (61 rows: 21 MLB, 35 prospect, 1 PTBNL, 4 cash/bonus-pool). These notes collect only pre-trade information plus reaction published within about a week of each trade. They do not evaluate the trades. Anything published after a trade is marked **POST-TRADE**.

## Method and conventions

- **Asset lists.** Each trade was checked against the MLB Stats API transaction feed (`typeCode TR`) for its date, e.g. `https://statsapi.mlb.com/api/v1/transactions?startDate=2016-08-01&endDate=2016-08-01&sportId=1`, and against both teams' MLB.com press releases.
- **Rankings.** MLB Pipeline lists are used first. Publication dates of the midseason re-ranks come from MLB.com's launch articles:
  - 2014 midseason Top 100 and team Top 20s: **2014-07-27** (Callis, https://www.mlb.com/news/change-is-the-name-of-the-game-in-mlbcoms-latest-top-100-prospects-list/c-86397474). This is before H01 and H02.
  - 2015 midseason Top 100 and team Top 30s: **2015-07-28** (Mayo, https://www.mlb.com/news/2015-midseason-top-100-prospects-rankings/c-139221278). This is after H03 (7/26) and before H04 and H05 (7/30).
  - 2016 midseason: **2016-07-28** (Callis, https://www.mlb.com/news/midseason-re-rank-of-top-100-prospects-list-c192073062; the Indians piece says "On Thursday, MLB Pipeline released its midseason re-rank"). This is after H06 (7/25) and before H07–H10.
  - 2017 midseason: **2017-07-25** (Mayo, https://www.mlb.com/news/yoan-moncada-tops-2017-midseason-prospect-list-c244152682). This is after H11 (7/13) and before H12 and H13.
- **When no midseason list existed yet** (H03, H06, H11), I used the rank shown at trade time, as quoted by same-day MLB.com articles. That rank is the preseason list after in-season graduations, so it can be a lower number than the preseason rank as first published. The CSV labels these "list as displayed at trade".
- **Wayback captures of MLB.com's prospect feed** (`/gen/players/prospects/YYYY/playerProspects.json`) confirm the pre-trade lists:
  - 2014-03-13
  - 2015-04-04 and 2015-05-11
  - 2016-05-04
  - 2017-05-26 (data last updated 2017-05-25)
  - 2017-07-28 (data last updated 2017-07-27, so pre-trade for H12 and H13)

  Captures made after a trade (2014-11-06, 2015-08-10) are used only as corroboration and are labeled as such.
- **Baseball America** blocks automated fetches (403). Every BA rank here is therefore second-hand, quoted by a team release or MLBTR, and is given in the CSV notes column.
- **Contracts.** Salaries come from Baseball-Reference salary tables, which also give service time entering each season, plus MLBTR and MLB.com statements made on the trade day. `control_through_season` is the last season of club control as of the trade.
- **FanGraphs** blocks curl (Cloudflare), so its quotes were pulled with a web-fetch tool. Four were re-checked word for word (H04, H06, H09, H12).
- **Later flips** come from the Stats API per-player feed (`https://statsapi.mlb.com/api/v1/transactions?playerId=<MLBAM id>`). They are kept apart from the pre-trade fields: in the CSV they are prefixed "POST-TRADE FLIP".

---

## H01. 2014-07-31: Orioles get LHP Andrew Miller from Red Sox for LHP Eduardo Rodríguez

**Asset list:** Confirmed, no correction. Sources: Stats API, the Orioles release (https://www.mlb.com/news/orioles-acquire-andrew-miller-from-boston-in-exchange-for-eduardo-rodriguez/c-87285560) and the Red Sox release (https://www.mlb.com/news/red-sox-acquire-lhp-eduardo-rodriguez-from-baltimore-orioles/c-87285274).

**Key pre-trade facts:**
- Miller: $1.9M salary, pending free agent.
- Rodríguez, MLB Pipeline: No. 3 in the Orioles system on the 2014 midseason update. Not in the 7/27/14 Top 100. That absence is inferred from the list article's team table: the Orioles had only 2 Top-100 players.
- Rodríguez, other lists: BA 2014 preseason Top 100 No. 65 (BA Orioles No. 3); MLB.com 2014 preseason No. 68.

**Contemporaneous reaction:**
- FanGraphs, Paul Swydan, 2014-07-31, "Orioles Land Andrew Miller from busy Red Sox": "This time though, they may have dealt away a bit more of their future than they would have preferred." https://blogs.fangraphs.com/instagraphs/orioles-land-andrew-miller-from-busy-red-sox/
- MLBTR, Jeff Todd, 2014-07-31: "Rodriguez represents a significant return for Boston on Miller, who emerged as the most sought-after left-handed reliever but is set to reach free agency at year's end." https://www.mlbtraderumors.com/2014/07/orioles-to-acquire-andrew-miller.html

**Later flips (POST-TRADE):**
- Rodríguez was never traded by Boston.
- Miller left Baltimore as a free agent after 2014, signed with the Yankees, and was traded again in H07.

**Open questions:**
- The Top-100 "NR" for Rodríguez is an inference, not a direct read of the list.
- The exact publication date of BA's 2014 Top 100 is unverified.

---

## H02. 2014-07-31: Three-team trade (Tigers get Price; Rays get Smyly, Adames, Franklin; Mariners get A. Jackson)

**Asset list:** Confirmed as given, no correction. The Stats API records all five moves. In the Stats API, the Smyly and Jackson moves are effective 2014-08-01. Rays release: https://www.mlb.com/news/rays-acquire-smyly-franklin-adames-in-three-team-trade/c-87305462

**Key pre-trade facts:**
- Price: $14M salary, one arbitration year left (FA after 2015).
- Jackson: $6M salary, final arbitration year 2015.
- Smyly: $520K, pre-arb, controllable through 2018.
- Franklin: $510,200, pre-arb, rookie-ineligible. His control-through year (2020) is an estimate.
- Adames: No. 3 on MLB.com's July 2014 Tigers list; BA preseason Tigers No. 30. The Tigers had no Top-100 players.

**Contemporaneous reaction:**
- FanGraphs, Dave Cameron, 2014-07-31, "Tigers See the A's Jon Lester, Raise Them David Price": "Like the A's, the Tigers are in win-now mode, and this is a trade that makes them better for 2014." https://blogs.fangraphs.com/tigers-see-the-as-jon-lester-raise-them-raise-david-price/
- FanGraphs, Jeff Sullivan, 2014-07-31, on Seattle's side: "The Mariners have dropped out of playoff position, but Jackson's a big improvement, and Franklin had no role." https://blogs.fangraphs.com/in-austin-jackson-mariners-land-decent-player-and-massive-upgrade/
- MLBTR, Jeff Todd, 2014-07-31: "The return for the Rays is not particularly splashy, but delivers obvious value." https://www.mlbtraderumors.com/2014/07/tigers-to-acquire-david-price.html

**Later flips (POST-TRADE):**
- Price: Detroit traded him to Toronto on 2015-07-30 (this is H04).
- Smyly: Tampa Bay traded him to Seattle on 2017-01-11 for Mallex Smith, Ryan Yarbrough and Carlos Vargas.
- Adames: Tampa Bay traded him with Trevor Richards to Milwaukee on 2021-05-21 for J.P. Feyereisen (acquired by the Yankees in H07) and Drew Rasmussen.
- Jackson: Seattle traded him with cash to the Cubs on 2015-08-31.

**Open questions:**
- Exact publication date of MLB.com's midseason Tigers list. The Tigers article says "earlier this month" (July 2014).
- Franklin's control-through year is an estimate based on service time.

---

## H03. 2015-07-26: Royals get RHP Johnny Cueto from Reds for LHPs Brandon Finnegan, John Lamb, Cody Reed

**Asset list correction:** The Reds also sent **cash** to Kansas City. The Royals release says "Johnny Cueto and cash considerations" (https://www.mlb.com/news/royals-acquire-rhp-johnny-cueto-from-cincinnati-for-three-pitchers/c-138843402), and the Stats API agrees. The amount was not disclosed; reports said it offset part of the roughly $4.3M left on Cueto's salary.

**Context:** An earlier version of the deal fell apart the night before over a Royals player's medicals (MLB.com; MLBTR). MLB Pipeline's midseason re-rank came out two days after this trade, so preseason MLB.com lists apply.

**Key pre-trade facts:**
- Cueto: $10M salary, pure rental.
- Finnegan: MLB.com preseason No. 76 overall and Royals No. 4; BA preseason No. 55. The 7/28 MLB.com list shows him as having graduated (exhausted rookie status).
- Reed: MLB.com Royals No. 26.
- Lamb: not on the Royals Top 30.

**Contemporaneous reaction:**
- FanGraphs, Jeff Sullivan, 2015-07-26, "Royals Add Johnny Cueto, Relief for Relievers": "This is a big upgrade, and though the Royals had to pay for it, they feel like they know what they're paying for." https://blogs.fangraphs.com/royals-add-johnny-cueto-relief-for-relievers/
- Reds GM Walt Jocketty (MLB.com, 2015-07-26): "Finnegan was the key guy for us ... we see him as a starter." https://www.mlb.com/news/reds-land-3-young-arms-in-exchange-for-cueto/c-138853756

**Later flips (POST-TRADE):** Cincinnati traded Lamb to Tampa Bay for cash on 2016-11-02, which is minor. Finnegan and Reed had no material flips.

**Open questions:**
- The cash amount.
- Lamb's BA 2015 organization rank.
- How to classify Finnegan: he had graduated by the 7/28 list but was optioned to Triple-A at the time of the trade.

---

## H04. 2015-07-30: Blue Jays get LHP David Price from Tigers for LHPs Daniel Norris, Matt Boyd, Jairo Labourt

**Asset list:** Confirmed, no correction. No money changed hands: Toronto took on the rest of the $19.75M salary (MLBTR, citing Joel Sherman).

**Key pre-trade facts:**
- Norris: MLB Pipeline midseason No. 25 overall and Blue Jays No. 1. Preseason he was No. 17; BA had him No. 18 both preseason and midseason.
- Boyd: Blue Jays No. 11 and Labourt: Blue Jays No. 19. Both ranks come from MLBTR citing MLB.com's latest list.

**Contemporaneous reaction:**
- FanGraphs, Dave Cameron, 2015-07-30, "Blue Jays Push Chips to Middle, Acquire David Price": "Price's potential impact, though, makes this a deal worth doing." https://blogs.fangraphs.com/blue-jays-push-chips-to-middle-acquire-david-price/
- Jon Morosi tweet, embedded in CBS Detroit on 2015-07-30: "#Tigers give up 2 months of David Price for (potentially) 40 percent of their 2016 rotation. Good trade for both teams." https://www.cbsnews.com/detroit/news/report-tigers-trade-david-price-to-the-toronto-blue-jays/
- Tigers GM Dave Dombrowski: "we're rebooting, not rebuilding" (MLB.com). https://www.mlb.com/news/tigers-trade-david-price-to-blue-jays/c-139743084

**Later flips (POST-TRADE):** Detroit traded Norris to Milwaukee on 2021-07-30 for Reese Olson, which is minor. Price left Toronto as a free agent after 2015.

**Open questions:** The Boyd and Labourt organization ranks come through MLBTR's citation of MLB.com, not from an MLB.com page directly. The CBS "No. 25" for Norris matches a capture of MLB.com's own feed made after the trade.

---

## H05. 2015-07-30: Astros get OF Carlos Gómez and RHP Mike Fiers from Brewers for OF Brett Phillips, OF Domingo Santana, LHP Josh Hader, RHP Adrian Houser

**Asset list correction:** The Brewers also sent Houston **international bonus slot No. 76 of the 2015-16 pool**, valued at $287,500 by MLBTR. Sources: the Astros release (https://www.mlb.com/news/astros-acquire-gomez-fiers-from-brewers/c-139824700) and MLBTR. The Stats API records it as "Other Considerations".

**Context:** A Gómez trade to the Mets fell through the night before over his hip and medicals.

**Key pre-trade facts:**
- Gómez: $8M in 2015 and $9M in 2016, then free agency.
- Fiers: pre-arb (1.085 service years), controllable through 2019.
- Phillips: MLB Pipeline midseason No. 39 overall and Astros No. 2; BA midseason Top 50 No. 21.
- Santana: No. 87 overall and Astros No. 7.
- Hader: Astros No. 14.
- Houser: Astros No. 21.

**Contemporaneous reaction:**
- FanGraphs, Jeff Sullivan, 2015-07-30, "Astros Acquire Acceptably Healthy Carlos Gomez": "This is the Astros, who are good now, plugging in one of baseball's best center fielders" and "The Brewers had a trade fall through, and then they made a better one." https://blogs.fangraphs.com/astros-acquire-acceptably-healthy-carlos-gomez/
- MLBTR, Steve Adams, 2015-07-30: "From the Brewers' perspective, Phillips is the clear prize of the deal." https://www.mlbtraderumors.com/2015/07/carlos-gomez-astros-trade-fiers.html

**Later flips (POST-TRADE):**
- Phillips: Milwaukee traded him with Jorge López to Kansas City on 2018-07-27 for Mike Moustakas.
- Santana: Milwaukee traded him to Seattle on 2018-12-21 for Ben Gamel and Noah Zavolas.
- Hader: Milwaukee traded him to San Diego on 2022-08-01 for Taylor Rogers, Dinelson Lamet, Esteury Ruiz and Robert Gasser.
- Houser: Milwaukee traded him with Tyrone Taylor to the Mets on 2023-12-20 for Coleman Crow.

**Open questions:** None material.

---

## H06. 2016-07-25: Cubs get LHP Aroldis Chapman from Yankees for SS Gleyber Torres, OF Billy McKinney, RHP Adam Warren, OF Rashad Crawford

**Asset list:** Confirmed, no correction. MLB Pipeline's 2016 midseason re-rank came out three days later (7/28), so these are ranks as shown on the trade day.

**Key pre-trade facts:**
- Chapman: $11.325M salary (one-year deal in his final arbitration year), about $4.33M remaining; free agent after 2016.
- Torres: MLB Pipeline No. 24 overall and Cubs No. 1; BA midseason No. 27.
- McKinney: No. 75 overall and Cubs No. 5.
- Warren: $1.7M salary, controllable through 2018.
- Crawford: not ranked.

**Contemporaneous reaction:**
- FanGraphs, August Fagerstrom, 2016-07-25, "The Cubs, Chapman, and the New Price for an Elite Reliever": "You could say the Cubs already lost this trade." https://blogs.fangraphs.com/the-cubs-chapman-and-the-new-price-for-an-elite-reliever/
- Yankees GM Brian Cashman (MLB.com, 2016-07-25): "This is an easy call, and this was the right call." https://www.mlb.com/news/yankees-trade-aroldis-chapman-to-cubs-c191624446
- MLBTR, Steve Adams, 2016-07-25, calls it a four-player package that is "a steep price to pay" for a pending free agent. https://www.mlbtraderumors.com/2016/07/yankees-trade-aroldis-chapman-cubs.html

**Later flips (POST-TRADE):**
- McKinney: the Yankees traded him with Brandon Drury to Toronto on 2018-07-26 for J.A. Happ.
- Warren: the Yankees traded him to Seattle on 2018-07-30 for future considerations.
- Chapman left the Cubs as a free agent and re-signed with the Yankees. Torres was not traded by New York.

**Open questions:** MLBTR's line that Warren returned "with two and a half years of service time" conflicts with Baseball-Reference, which shows 3.036 years entering 2016. It probably meant years of remaining control.

---

## H07. 2016-07-31: Indians get LHP Andrew Miller from Yankees for OF Clint Frazier, LHP Justus Sheffield, RHP Ben Heller, RHP J.P. Feyereisen

**Asset list:** Confirmed, no correction. Yankees release: https://www.mlb.com/press-release/yankees-acquire-four-players-from-cleveland-indians-192801412

**Key pre-trade facts:**
- Miller: $9M a year for 2016–18; Cleveland took on the whole contract.
- Frazier: MLB Pipeline midseason No. 24 overall and Indians No. 1; BA midseason No. 21.
- Sheffield: MLB No. 95 and Indians No. 5; BA No. 69.
- Heller: Indians No. 30.
- Feyereisen: no rank found.

**Contemporaneous reaction:**
- FanGraphs, Eric Longenhagen, 2016-07-31, "Scouting the Yankees' Return for Andrew Miller": "I'm optimistic about Frazier's chance to become an above-average regular in New York." He gave Frazier a 55 FV and Sheffield a 50 FV, and projected Heller and Feyereisen as middle relievers. https://blogs.fangraphs.com/scouting-the-yankees-return-for-andrew-miller/
- MLBTR, Steve Adams, 2016-07-31: "the price that looks to have been paid is unequivocally steep, as Frazier is widely regarded as one of the top 25 or so best prospects in the game." https://www.mlbtraderumors.com/2016/07/indians-to-acquire-andrew-miller.html

**Later flips (POST-TRADE):**
- Sheffield: the Yankees traded him with Erik Swanson and Dom Thompson-Williams to Seattle on 2018-11-19 for James Paxton, with Sheffield as the headliner.
- Feyereisen: the Yankees traded him to Milwaukee on 2019-09-01 for cash and Brenny Escanio. Milwaukee then sent him to Tampa Bay in the 2021-05-21 Willy Adames trade, which links back to H02.

**Open questions:** Feyereisen's rank on MLB.com's 2016 midseason Indians list is unverified. He was not on the preseason Top 30 and is probably unranked.

---

## H08. 2016-08-01: Dodgers get LHP Rich Hill and OF Josh Reddick from A's for RHPs Frankie Montas, Jharel Cotton, Grant Holmes

**Asset list:** Confirmed, no correction. No cash is reported in either release or in the Stats API.

**Key pre-trade facts:**
- Hill: $6M one-year deal, on the DL with a blister at the trade.
- Reddick: $6.575M in his final arbitration year. Both were free agents after 2016.
- MLB Pipeline midseason Dodgers ranks: Holmes No. 5 (No. 82 overall; BA midseason No. 60), Montas No. 8 (BA midseason No. 82), Cotton No. 13.

**Contemporaneous reaction:**
- FanGraphs, Jeff Sullivan, 2016-08-01, "Dodgers Trade for American League's Best Starter*": "The Dodgers look like a title contender even without Clayton Kershaw." https://blogs.fangraphs.com/dodgers-trade-for-american-leagues-best-starter/
- MLBTR, Jeff Todd, 2016-08-01: "There's an argument to be made that the Dodgers pulled in the two best pure rental pieces on the market." https://www.mlbtraderumors.com/2016/08/dodgers-acquire-josh-reddick-rich-hill.html

**Later flips (POST-TRADE):**
- Montas: Oakland traded him with Lou Trivino to the Yankees on 2022-08-01 for Ken Waldichuk, JP Sears, Luis Medina and Cooper Bowman.
- Cotton: Oakland traded him to the Cubs for cash on 2019-11-23.

**Open questions:** None material.

---

## H09. 2016-08-01: Rangers get C Jonathan Lucroy and RHP Jeremy Jeffress from Brewers for OF Lewis Brinson, RHP Luis Ortiz, PTBNL (OF Ryan Cordell)

**Asset list:** Confirmed. The PTBNL, **Ryan Cordell, was named on 2016-09-05**. Sources: the Stats API ("PTBN in the August 1 trade"), the Rangers release (https://www.mlb.com/press-release/rangers-send-inf-of-ryan-cordell-to-brewers-to-complete-aug-1-trade-199683108) and MLB.com (https://www.mlb.com/news/brewers-acquire-ryan-cordell-to-complete-trade-c199673748).

**Context:** Lucroy used his no-trade list to veto a deal to Cleveland on 7/30. Texas was not on the list.

**Key pre-trade facts:**
- Lucroy: $4M salary plus a $5.25M club option for 2017.
- Jeffress: $519,100, pre-arb, controllable through 2019.
- Brinson: MLB Pipeline midseason No. 21 overall and Rangers No. 2; BA midseason No. 30.
- Ortiz: No. 63 overall and Rangers No. 3; BA midseason No. 74.
- Cordell: BA midseason Rangers No. 9.

**Contemporaneous reaction:**
- FanGraphs, Jeff Sullivan, 2016-08-01, "Rangers Put Finishing Touches On Title-Contending Roster": "Even without the PTBNL, it feels like an even swap." https://blogs.fangraphs.com/rangers-put-finishing-touches-on-title-contending-roster/
- MLBTR, Jeff Todd and Tim Dierkes, 2016-08-01: Brinson is "universally regarded among the top 30 prospects in the game," and Ortiz is "generally regarded as a top 60 prospect." https://www.mlbtraderumors.com/2016/08/rangers-to-acquire-jonathan-lucroy-2.html

**Later flips (POST-TRADE):**
- Lucroy: Texas traded him to Colorado on 2017-07-30 for a PTBNL.
- Jeffress: Texas traded him back to Milwaukee on 2017-07-31 for Tayler Scott.
- **Brinson:** Milwaukee traded him with Isan Díaz, Monte Harrison and Jordan Yamamoto to Miami on 2018-01-25 for Christian Yelich, with Brinson as the headliner.
- Ortiz: Milwaukee traded him with Jonathan Villar and Jean Carmona to Baltimore on 2018-07-31 for Jonathan Schoop.
- Cordell: Milwaukee traded him to the White Sox on 2017-07-26 for Anthony Swarzak.

**Open questions:** Cordell's rank on MLB.com's 7/28/16 Rangers list is not directly verified. MLB.com said he "moved up to No. 6 ... after the departure of Brinson and Ortiz," which is a post-trade list. The BA midseason No. 9 used in the CSV is pre-trade.

---

## H10. 2016-07-30: Nationals get RHP Mark Melancon from Pirates for LHP Felipe Rivero (later Vázquez) and LHP Taylor Hearn

**Asset list correction (reported only):** The Pirates sent about **$500K cash** to Washington. MLBTR cites Jon Heyman for the amount and Chelsea Janes for the cash. Neither team release nor the Stats API record mentions it, so it is marked partial.

**Key pre-trade facts:**
- Melancon: $9.65M in his final arbitration year, free agent after 2016.
- Rivero: $516,100, pre-arb, controllable through 2021.
- Hearn: MLB Pipeline midseason Nationals No. 27.

**Contemporaneous reaction:**
- FanGraphs, August Fagerstrom, 2016-07-30, "Nationals Acquire Elite Reliever for Relative Bargain": "It's a trade that makes sense for both teams, as they all should." https://blogs.fangraphs.com/nationals-acquire-elite-reliever-for-relative-bargain/
- MLBTR, Jeff Todd, 2016-07-30, on Rivero: "it's not out of the question that he could be every bit as good as Melancon right off the bat." https://www.mlbtraderumors.com/2016/07/nationals-to-acquire-mark-melancon.html
- Nationals GM Mike Rizzo (MLB.com, 2016-07-30): "There's not a lot of relievers at [Melancon's] level, so it's supply and demand." https://www.mlb.com/news/nationals-trade-for-mark-melancon-from-pirates-c192634870

**Later flips (POST-TRADE):**
- Hearn: Pittsburgh traded him with a PTBNL to Texas on 2018-07-31 for Keone Kela.
- Rivero was never traded by Pittsburgh. Melancon left Washington as a free agent.

**Open questions:** Whether the roughly $500K cash was officially part of the deal.

---

## H11. 2017-07-13: Cubs get LHP José Quintana from White Sox for OF Eloy Jiménez, RHP Dylan Cease, IF Matt Rose, IF Bryant Flete

**Asset list:** Confirmed, no correction. Rose is listed as 1B/IF. MLB Pipeline's 2017 midseason re-rank came out 12 days later (7/25), so these are ranks as shown on the trade day.

**Key pre-trade facts:**
- Quintana: $7M in 2017 and $8.85M in 2018, plus club options for 2019 ($10.5M) and 2020 ($11.5M) with a $1M buyout each, per the 2014 White Sox release. He was under control through 2020.
- Jiménez: MLB Pipeline No. 8 overall and Cubs No. 1; BA midseason No. 5.
- Cease: No. 63 overall and Cubs No. 2.
- Rose and Flete: not on the Cubs Top 30.

**Contemporaneous reaction:**
- FanGraphs, Dave Cameron, 2017-07-13, "Cubs and White Sox Pull off Jose Quintana Blockbuster": "But they needed another good pitcher, and now they have one they can keep around for a few more years." https://blogs.fangraphs.com/instagraphs/cubs-and-white-sox-pull-off-jose-quintana-blockbuster/
- Cubs president Theo Epstein (MLB.com, 2017-07-13): "This deal had zero-percent chance of happening without both Eloy and Cease in it." https://www.mlb.com/news/cubs-acquire-pitcher-jose-quintana-c241969850
- MLBTR, Jeff Todd, 2017-07-13: "Today's big intra-city swap sets an important market marker for those talks." https://www.mlbtraderumors.com/2017/07/cubs-acquire-jose-quintana.html

**Later flips (POST-TRADE):**
- Cease: the White Sox traded him to San Diego on 2024-03-13 for Drew Thorpe, Jairo Iriarte, Samuel Zavala and Steven Wilson.
- Jiménez: the White Sox traded him with cash to Baltimore on 2024-07-30 for Trey McGough.
- Quintana was never traded by the Cubs.

**Open questions:** Sources disagree on the 2020 option. The 2014 contract release says $11.5M. MLB.com in 2017 said $10.5M for both 2019 and 2020. MLBTR in 2017 said $11MM. Baseball-Reference lists his 2020 salary as $10.5M.

---

## H12. 2017-07-31: Yankees get RHP Sonny Gray from A's for SS Jorge Mateo, OF Dustin Fowler, RHP James Kaprielian

**Asset list correction:** The A's also sent **$1.5M in international bonus pool money** to New York. Sources: the A's release (https://www.mlb.com/press-release/a-s-trade-rhp-sonny-gray-to-the-yankees-for-three-players-245566932) and the Yankees release. The Stats API records it as "Future Considerations".

**Key pre-trade facts:**
- Gray: $3.575M in his first arbitration year, arbitration-eligible in 2018 and 2019, free agent after 2019.
- MLB Pipeline midseason Yankees ranks: Fowler No. 4, Mateo No. 8, Kaprielian No. 12.
- Top 100: Fowler was No. 78 according to the 7/27 capture of MLB.com's feed. Mateo dropped off the midseason Top 100 after being No. 47 preseason. Kaprielian was not ranked (No. 58 preseason).
- Fowler was on the MLB injured list (knee) and Kaprielian was recovering from Tommy John surgery.

**Contemporaneous reaction:**
- FanGraphs, Dave Cameron, 2017-07-31, "Yankees Land Sonny Gray; A's Get Serious Upside": "But there's a lot of upside here for the A's, and this package looks far better than the rumored packages this morning." https://blogs.fangraphs.com/instagraphs/yankees-land-sonny-gray-as-get-serious-upside/
- A's executive Billy Beane (MLB.com, 2017-07-31): "We felt like in Sonny we had what they wanted and needed, not just this year and going forward." https://www.mlb.com/news/a-s-acquire-three-prospects-for-sonny-gray-c245569046

**Later flips (POST-TRADE):**
- Gray: the Yankees traded him with Reiver Sanmartin to Cincinnati on 2019-01-21 for Shed Long Jr. and future considerations.
- Mateo: Oakland traded him to San Diego for a PTBNL (the Stats API dates it 2020-06-30).
- Fowler: Oakland traded him to Pittsburgh for cash on 2021-02-24.

**Open questions:**
- Jane Lee's MLB.com article says Gray was "under club control through 2018." That contradicts Bryan Hoch's article, MLBTR and Baseball-Reference, all of which point to 2019. The CSV uses 2019.
- Fowler's Top-100 rank comes only from the pre-trade capture of MLB.com's feed; no trade-day article states it.

---

## H13. 2017-07-31: Dodgers get RHP Yu Darvish from Rangers for 2B/OF Willie Calhoun, RHP A.J. Alexy, SS Brendon Davis

**Asset list:** Confirmed. The only note is spelling: the Dodgers release spells Davis's first name "Brandon", while the Stats API, the Rangers release and MLBTR use "Brendon".

**Key pre-trade facts:**
- Darvish: $11M in the final year of his 6-year, $56M deal; pure rental.
- MLB Pipeline midseason: Calhoun No. 69 overall and Dodgers No. 4; Alexy Dodgers No. 17; Davis Dodgers No. 27.

**Contemporaneous reaction:**
- FanGraphs, Dave Cameron, 2017-07-31, "Dodgers Add Yu Darvish, Look Absurdly Good Now": "But man, this team was already loaded, and now they have another one of the best starting pitchers in baseball." https://blogs.fangraphs.com/instagraphs/dodgers-add-yu-darvish-look-absurdly-good-now/
- MLBTR reader poll, 2017-08-01: 42% graded the Rangers' side a B (27% an A), and 56% graded the Dodgers' side an A. https://www.mlbtraderumors.com/2017/08/mlbtr-poll-grading-the-yu-darvish-trade.html

**Later flips (POST-TRADE):** None material by Texas. Alexy was later traded by Washington in 2023, which is not relevant. Darvish left the Dodgers as a free agent.

**Open questions:** Trade-day sources say Calhoun was No. 69, Alexy No. 17 and Davis No. 27. The 7/27 capture of MLB.com's feed showed No. 70, No. 18 and No. 28, a one-place shift between 7/27 and 7/31. The CSV uses the trade-day values.
