import { ExtLink, Section } from "../components/UI";
import { contexts, meta, teamName } from "../lib/data";
import { num, pct } from "../lib/format";
import { REPO_URL } from "../App";

export default function Method() {
  const validation = contexts
    .filter((c, i, arr) => (c.zips || c.fangraphs) && arr.findIndex((x) => x.team === c.team) === i)
    .sort((a, b) => b.pPlayoffs - a.pPlayoffs);
  return (
    <div className="stack-lg prose">
      <section className="stack">
        <div className="kicker">method</div>
        <h1>How the lab values a deadline decision</h1>
        <p className="lede">
          A transparent framework, not a black box. Every input is public, every number is reproducible from the
          repository, and anything published after the deadline is kept out of the decision analysis.
        </p>
        <p><ExtLink href={REPO_URL}>Code, data provenance and the full research report on GitHub</ExtLink></p>
      </section>

      <Section kicker="1" title="Deadline-day information only">
        <ul>
          <li>Trades and player IDs come from MLB's official transaction records (all 199 player assets matched).</li>
          <li>Performance before a trade uses Baseball-Reference WAR split by team stint, so the pre-trade stint is known and the post-trade stint is excluded.</li>
          <li>Statcast indicators (wOBA, xwOBA, barrels, hard-hit, ground-ball rate) use only pitches thrown before the trade date.</li>
          <li>Standings are rebuilt from games completed before the trade date and match MLB's official standings exactly.</li>
          <li>Prospect ranks come from MLB Pipeline coverage published by the night of the deadline ({meta.exAnteCutoff.slice(0, 10)}).</li>
          <li>Post-deadline results appear only in clearly labelled retrospective panels.</li>
        </ul>
      </Section>

      <Section kicker="2" title="Expected major league value (simplified, Marcel-style)">
        <p>
          Two prior seasons plus the trade season to date, weighted 5/4/3 (hitters) or 3/2/1 (pitchers) and regressed toward
          league average. Each pitcher-season blends runs-allowed WAR 50/50 with a FIP-adjusted version; each hitter-season
          (2015+) blends results with an xwOBA-adjusted version. Availability comes from recent playing-time pace; aging adds
          0.2 WAR a year before 27 and subtracts 0.4 after 30 (scaled down for relievers). It is a labelled substitute for
          archived ZiPS/Steamer projections, which are not openly available for historical dates.
        </p>
      </Section>

      <Section kicker="3" title="Contracts and control">
        <p>
          Surplus value = projected WAR × the price of a win − salary, discounted {pct(meta.discountRate)} a year. The price of a
          win is ${meta.dollarsPerWar["2026"]}M in 2026 (FanGraphs, Feb 2026), smoothed back to ${meta.dollarsPerWar["2014"]}M in 2014.
          Arbitration salaries step up from the prior salary (+${meta.arb.perWar}M per projected WAR, raises between
          ${meta.arb.minRaise}M and ${meta.arb.maxRaise}M). Pre-arbitration years, arbitration years and club options carry a
          non-tender floor (never negative). A rental's value ends with the season, and the club trading it forfeits its
          qualifying-offer alternative, which is valued explicitly.
        </p>
      </Section>

      <Section kicker="4" title="Prospects: tiers and ranges, not invented point values">
        <div className="table-wrap">
          <table className="t">
            <thead><tr><th>Tier</th><th>Definition</th><th className="num">Hitter (low / central / high)</th><th className="num">Pitcher (low / central / high)</th></tr></thead>
            <tbody>
              {meta.tiers.map((t) => (
                <tr key={t.tier}>
                  <td className="mono">{t.tier}</td><td>{t.label}</td>
                  <td className="num">${t.hit_low} / ${t.hit_central} / ${t.hit_high}M</td>
                  <td className="num">${t.pit_low} / ${t.pit_central} / ${t.pit_high}M</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="small muted" style={{ marginTop: 10 }}>
          Central values follow FanGraphs' July 2026 prospect valuation (Clemens), mapped from rank to Future Value with the
          2026 grade distribution; low/high come from Edwards (FanGraphs, 2018) and Creagh &amp; DiMiceli (The Point of
          Pittsburgh, 2018). Tiers use the trading club's organization rank (the market's view at the time) when available.
        </p>
      </Section>

      <Section kicker="5" title="Contending context: the value of a rest-of-season win">
        <p>
          A Monte Carlo simulation replays each club's remaining schedule from the trade date (regressed run-differential
          strength, the correct playoff format for each season). Leverage is the playoff probability one extra win adds.
          Rest-of-season WAR is then valued at leverage × the value of a postseason berth (${meta.berthValue.central}M central),
          and each trade reports the berth value at which it would break even.
        </p>
        <div className="table-wrap" style={{ marginTop: 12 }}>
          <table className="t">
            <thead><tr><th>Club</th><th className="num">Simulation</th><th className="num">FanGraphs (snapshot before trade)</th><th className="num">ZiPS (before moves)</th></tr></thead>
            <tbody>
              {validation.map((c) => (
                <tr key={c.team}>
                  <td>{teamName(c.team)}</td>
                  <td className="num">{pct(c.pPlayoffs)}</td>
                  <td className="num">{c.fangraphsUsed ? `${num(c.fangraphsUsed.playoff, 1)}% (${c.fangraphsUsed.date})` : "—"}</td>
                  <td className="num">{c.zips ? `${num(c.zips.playoff_before, 1)}%` : "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="small muted" style={{ marginTop: 8 }}>
          The standings-only simulation agrees closely with both sources for the featured clubs but misses where rosters
          projected differently from run differentials (e.g., Washington, Baltimore, the White Sox). The assumptions page can
          switch to leverage calibrated to ZiPS.
        </p>
      </Section>

      <Section kicker="6" title="Historical analogs and the backtest">
        <p>
          Twenty-five deadline trades from 2014–2023 were valued the same way ex ante and compared with realized value
          through 2026. Analogs for each 2026 trade are the nearest neighbours on control, projection, age, position, both
          clubs' odds, package size and injury status, with a stability check under random weight changes. Rank agreement
          between expected and realized value is weak, so history is used to frame uncertainty, not to forecast.
        </p>
      </Section>

      <Section kicker="7" title="Limitations">
        <ul>
          <li>Projections ignore pitch characteristics, scouting and medical information (the clearest historical miss: Tyler Glasnow in 2018).</li>
          <li>The playoff simulation has no roster or projection information.</li>
          <li>Organization ranks mean different things in deep and thin systems.</li>
          <li>Relievers are priced at the same $/WAR as starters, which likely understates their market price.</li>
          <li>Realized value ignores later flips and uses Baseball-Reference WAR.</li>
          <li>A small, hand-picked historical sample cannot validate a model.</li>
        </ul>
      </Section>

      <Section kicker="sources" title="Principal sources">
        <ul className="small">
          <li><ExtLink href="https://statsapi.mlb.com/api/v1/">MLB Stats API</ExtLink> — transactions, standings, schedules, player stats</li>
          <li><ExtLink href="https://www.baseball-reference.com/data/war_daily_bat.txt">Baseball-Reference WAR files</ExtLink> — WAR and salary by team stint</li>
          <li><ExtLink href="https://baseballsavant.mlb.com/statcast_search">Baseball Savant</ExtLink> — Statcast pitch data</li>
          <li><ExtLink href="https://www.mlb.com/news/mlb-trade-deadline-2026-deal-tracker">MLB.com 2026 deal tracker</ExtLink> and trade-day coverage; <ExtLink href="https://www.mlb.com/milb/news/ranking-the-prospects-traded-at-the-2026-deadline-mlb">MLB Pipeline's ranking of traded prospects</ExtLink></li>
          <li><ExtLink href="https://blogs.fangraphs.com/zipsing-up-the-trade-deadline-2026-edition/">FanGraphs: ZiPSing Up the Trade Deadline (2026)</ExtLink></li>
          <li><ExtLink href="https://blogs.fangraphs.com/introducing-an-updated-method-for-prospect-valuation/">FanGraphs: updated prospect valuation (2026)</ExtLink>; <ExtLink href="https://blogs.fangraphs.com/what-are-teams-paying-for-a-win-in-free-agency-2026-edition/">price of a win (2026)</ExtLink></li>
          <li><ExtLink href="https://sabr.org/journal/article/estimating-the-dollar-value-of-players/">Gennaro (SABR, 2009): value of a postseason berth</ExtLink></li>
        </ul>
      </Section>
    </div>
  );
}
