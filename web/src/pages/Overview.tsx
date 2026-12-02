import { KeepLink as Link } from "../lib/nav";
import { Scatter } from "../components/Charts";
import { ExtLink, Section, Stat, VerdictBadge } from "../components/UI";
import { useAssumptions } from "../lib/assumptions";
import { FEATURED, assets, contexts, history, teamName, trades, tradeById } from "../lib/data";
import { explainSide } from "../lib/explain";
import { axisMoney, money, moneyPlain, num, pct } from "../lib/format";
import type { SideValue } from "../lib/model";
import { REPO_URL } from "../App";

function FeaturedCard({ s, label }: { s: SideValue; label: string }) {
  const { a } = useAssumptions();
  const t = tradeById(s.trade)!;
  const counter = t.acquirer === s.team ? t.provider : t.acquirer;
  return (
    <Link to={`/trades/${s.trade}`} className="card trade-card stack" style={{ textDecoration: "none" }}>
      <div className="spread">
        <span className="kicker">{label}</span>
        <VerdictBadge v={s.verdict} />
      </div>
      <h2 style={{ fontSize: 24 }}>
        {teamName(s.team)} {s.role === "seller" ? "trade" : "acquire"} {t.headline}
      </h2>
      <div className="muted small">
        {s.role === "seller" ? `to the ${teamName(counter)}` : `from the ${teamName(counter)}`} · {t.type}
      </div>
      <div className="grid g3">
        <Stat label="Context-adjusted net" value={<span className={s.context.central >= 0 ? "pos" : "neg"}>{money(s.context.central)}</span>} sub={`case range ${money(s.context.unfav)} to ${money(s.context.fav)}`} />
        <Stat label="Playoff odds on deadline day" value={pct(s.pPlayoffs)} sub={`one win = ${num(s.leverage * 100, 1)} pts`} />
        <Stat label="Break-even berth value" value={s.breakeven && s.breakeven > 0 ? moneyPlain(s.breakeven, 0) : "none"} sub={`assumed ${moneyPlain(a.berth, 0)}`} />
      </div>
      <ul className="small" style={{ margin: 0, paddingLeft: 18, color: "var(--muted)" }}>
        {explainSide(s, a.berth).slice(0, 3).map((x) => <li key={x}>{x}</li>)}
      </ul>
      <span className="small" style={{ color: "var(--accent)" }}>open the full breakdown →</span>
    </Link>
  );
}

export default function Overview() {
  const { result, a, isDefault } = useAssumptions();
  const side = (trade: string, team: string) => result.sides.find((s) => s.trade === trade && s.team === team)!;
  const favorable = side(FEATURED.favorable.trade, FEATURED.favorable.team);
  const unfavorable = side(FEATURED.unfavorable.trade, FEATURED.unfavorable.team);
  const buyers = result.sides.filter((s) => s.team === tradeById(s.trade)!.acquirer);
  const clubsN = new Set(result.sides.map((s) => s.team)).size;
  const robustFav = result.sides.filter((s) => s.verdict === "robustly favorable").length;
  const robustUnf = result.sides.filter((s) => s.verdict === "robustly unfavorable").length;

  const priceRows = buyers.filter((s) => s.rosIn - s.rosOut > 0.1).map((s) => {
    const t = tradeById(s.trade)!;
    const d = s.rosIn - s.rosOut;
    const cost = -s.nonRos;
    const hl = s.trade === FEATURED.unfavorable.trade ? "accent" : "muted";
    return {
      id: s.trade, x: d, y: cost, color: hl as "accent" | "muted",
      label: `${s.team} · ${t.headline.split(" ").slice(-1)[0]}`,
      showLabel: ["T02", "T01", "T08", "T14", "T07"].includes(s.trade),
      href: `/trades/${s.trade}`,
      tip: (
        <span>
          <b>{teamName(s.team)} acquire {t.headline}</b><br />
          rest-of-season WAR added: {num(d, 2)}<br />
          net long-term cost: {moneyPlain(cost, 1)}<br />
          per rest-of-season win: {moneyPlain(cost / d, 0)}<br />
          playoff odds: {pct(s.pPlayoffs)}
        </span>
      ),
    };
  });

  const levRows = contexts
    .filter((c, i, arr) => arr.findIndex((x) => x.team === c.team) === i)
    .map((c) => ({
      id: c.team, x: c.pPlayoffs, y: c.leverage * 100,
      color: (c.team === "DET" ? "teal" : c.team === "BOS" ? "accent" : "muted") as "teal" | "accent" | "muted",
      label: c.team, showLabel: true,
      tip: (
        <span>
          <b>{teamName(c.team)}</b> ({c.W}-{c.L} on {trades.find((t) => t.id === c.trade)?.date})<br />
          simulated playoff odds: {pct(c.pPlayoffs)}<br />
          one extra win: +{num(c.leverage * 100, 1)} pts
          {c.fangraphsUsed && <><br />FanGraphs ({c.fangraphsUsed.date}): {num(c.fangraphsUsed.playoff, 1)}%</>}
          {c.zips && <><br />ZiPS before deadline: {num(c.zips.playoff_before, 1)}%</>}
        </span>
      ),
    }));

  return (
    <div className="stack-lg">
      <section className="stack" style={{ paddingTop: 10 }}>
        <div className="kicker">2026 MLB trade deadline · decision analysis</div>
        <h1>Which deadline deals made sense on deadline day?</h1>
        <p className="lede">
          {trades.length} of the biggest trades at the August 3, 2026 deadline, evaluated with only the information
          available at the time — then set against {history.length} comparable deadline deals from 2014–2023 whose
          outcomes are known. Every number recomputes as you change the assumptions.
        </p>
        <div className="row">
          <Link className="btn primary" to="/trades">explore all trades</Link>
          <Link className="btn" to="/assumptions">change the assumptions</Link>
          <ExtLink href={REPO_URL}>code & research report</ExtLink>
        </div>
        {!isDefault && (
          <div className="notice">
            You are viewing custom assumptions (prospect values ×{a.prospectMult}, $/WAR ×{a.dpwMult}, berth {moneyPlain(a.berth, 0)}).{" "}
            <Link to="/assumptions">Review or reset</Link>.
          </div>
        )}
      </section>

      <div className="grid g4">
        <div className="card flat"><Stat label="Trades evaluated" value={trades.length} sub="all 25 of MLB.com's top deals + 1" /></div>
        <div className="card flat"><Stat label="Clubs involved" value={clubsN} sub={`${assets.length} players, prospects and cash items`} /></div>
        <div className="card flat"><Stat label="Robust verdicts" value={`${robustFav} ▲ · ${robustUnf} ▼`} sub="sign holds in favourable and unfavourable cases" /></div>
        <div className="card flat"><Stat label="Historical analogs" value={history.length} sub="2014–2023, realized through 2026" /></div>
      </div>

      <Section kicker="the two clearest calls" title="One sale that held up under every assumption, one purchase that never did">
        <div className="grid g2">
          <FeaturedCard s={favorable} label="clearest favorable call" />
          <FeaturedCard s={unfavorable} label="clearest unfavorable call" />
        </div>
        <p className="muted small" style={{ marginTop: 12 }}>
          The two verdicts mirror each other: a rest-of-season win is worth most to a club on the playoff bubble and
          least to a club that is already in. Detroit (a bubble team) sold anyway because two Top-100 prospects were
          worth far more than ~1.4 wins; Boston (already near-certain) paid a Skubal-sized package for ~0.4 net wins.
        </p>
      </Section>

      <Section kicker="the price of a rest-of-season win" title="What 2026 buyers paid for wins they could use this season">
        <div className="card">
          <Scatter
            points={priceRows}
            xLabel="Rest-of-season WAR added by the buyer (net of MLB players sent away)"
            yLabel="Net long-term cost ($M of surplus)"
            yFmt={axisMoney}
            xFmt={(v) => v.toFixed(1)}
            slopes={[{ slope: 25, label: "$25M per win" }, { slope: 50, label: "$50M per win" }, { slope: 100, label: "$100M per win" }]}
            zeroY
          />
          <div className="legend" style={{ marginTop: 8 }}>
            <span><i style={{ background: "var(--accent)" }} />Boston · Rutschman</span>
            <span><i style={{ background: "var(--mark-muted)" }} />other buyers (hover for detail; click to open)</span>
          </div>
        </div>
      </Section>

      <Section kicker="contending context" title="A win was worth most to clubs on the bubble">
        <div className="card">
          <Scatter
            points={levRows}
            xLabel="Simulated playoff probability on the trade date"
            yLabel="Playoff probability added by one extra win (pts)"
            xFmt={(v) => `${Math.round(v * 100)}%`}
            yFmt={(v) => v.toFixed(0)}
            xDomain={[-0.02, 1.04]}
            height={380}
          />
          <p className="muted small" style={{ marginTop: 8 }}>
            Detroit (teal) sat near the top of the curve; Boston (magenta) near the bottom. The simulator uses standings and
            run differential only; it matches FanGraphs and ZiPS closely for these two clubs and is cross-checked for all
            others on the <Link to="/method">method</Link> page.
          </p>
        </div>
      </Section>

      <Section kicker="how to read the lab" title="Three rules behind every number">
        <div className="grid g3">
          <div className="card flat stack">
            <h3>Deadline-day information only</h3>
            <p className="muted small">Pre-trade WAR stints, pitches before the trade date, standings entering the day, and prospect ranks published by deadline night. Anything later appears only in clearly marked retrospectives.</p>
          </div>
          <div className="card flat stack">
            <h3>Market value vs. contending context</h3>
            <p className="muted small">Each side is valued at the market price of a win, then again with rest-of-season wins priced by that club's playoff leverage — and the berth value that would flip the verdict is shown instead of assumed.</p>
          </div>
          <div className="card flat stack">
            <h3>Ranges, not points</h3>
            <p className="muted small">Prospects are valued in tiers with published low/central/high ranges; projections carry ±30% bands. A verdict is “robust” only if its sign survives both the favourable and unfavourable case.</p>
          </div>
        </div>
      </Section>
    </div>
  );
}
