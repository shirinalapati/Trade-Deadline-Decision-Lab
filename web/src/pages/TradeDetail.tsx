import { useState } from "react";
import { useParams } from "react-router-dom";
import { KeepLink as Link } from "../lib/nav";
import { ContributionBars, DotPlot } from "../components/Charts";
import { ExtLink, Section, Stat, VerdictBadge } from "../components/UI";
import { useAssumptions } from "../lib/assumptions";
import { analogs, contextFor, historyById, sensitivity, teamName, tradeById } from "../lib/data";
import { explainSide } from "../lib/explain";
import { date, money, moneyPlain, num, pct, rankText, rate3 } from "../lib/format";
import type { AssetValue, SideValue } from "../lib/model";
import type { Asset } from "../lib/types";

function ContextBlock({ s }: { s: SideValue }) {
  const c = contextFor(s.trade, s.team);
  if (!c) return null;
  return (
    <div className="grid g3">
      <Stat label="Record entering the day" value={`${c.W}-${c.L}`} />
      <Stat label="Playoff odds" value={pct(c.pPlayoffs)}
        sub={[
          c.fangraphsUsed ? `FanGraphs (${c.fangraphsUsed.date}) ${num(c.fangraphsUsed.playoff, 0)}%` : null,
          c.zips ? `ZiPS ${num(c.zips.playoff_before, 0)}%` : null,
        ].filter(Boolean).join(" · ") || "simulated"} />
      <Stat label="Value of one extra win" value={`${num(c.leverage * 100, 1)} pts`} sub="added playoff probability" />
    </div>
  );
}

function assetSub(x: Asset) {
  if (x.kind === "prospect") return x.top100 ? `MLB No. ${x.top100}` : x.orgRankOld ? `org No. ${x.orgRankOld}` : x.orgRankNew ? `org No. ${x.orgRankNew}` : "unranked";
  if (x.kind === "mlb") return `${x.pos} thru ${x.controlThrough}${x.ilAtTrade ? ", IL" : ""}`;
  return x.kind === "cash" ? "cash" : "other";
}

function SidePanel({ s, vals }: { s: SideValue; vals: Map<Asset, AssetValue> }) {
  const { a } = useAssumptions();
  const rows = [
    ...s.recv.map((x) => ({ x, sign: 1 })),
    ...s.give.map((x) => ({ x, sign: -1 })),
  ].map(({ x, sign }) => {
    const v = vals.get(x)!;
    return {
      label: `${sign > 0 ? "＋" : "−"} ${x.player}`,
      sub: assetSub(x),
      central: sign * v.central,
      low: sign * (sign > 0 ? v.low : v.high),
      high: sign * (sign > 0 ? v.high : v.low),
      tip: (
        <span>
          <b>{x.player}</b> ({sign > 0 ? "received" : "given"})<br />
          central {moneyPlain(v.central, 1)} · range {moneyPlain(v.low, 1)}–{moneyPlain(v.high, 1)}<br />
          {x.kind === "mlb" && <>rest-of-season WAR {num(v.rosWar.central, 2)}</>}
        </span>
      ),
    };
  });
  if (s.qo) rows.push({ label: "− forgone qualifying offer", sub: "comp-pick alternative", central: -s.qo, low: -s.qo, high: -s.qo, tip: <span>Trading a pending free agent forfeits the QO compensation alternative.</span> });
  return (
    <div className="card stack">
      <div className="spread">
        <div>
          <div className="role">{s.role}</div>
          <h2 style={{ fontSize: 24 }}>{teamName(s.team)}</h2>
        </div>
        <VerdictBadge v={s.verdict} />
      </div>
      <ContextBlock s={s} />
      <div className="divider" />
      <div className="grid g2">
        <Stat label="Context-adjusted net" value={<span className={s.context.central >= 0 ? "pos" : "neg"}>{money(s.context.central, 1)}</span>}
          sub={`unfavourable ${money(s.context.unfav)} · favourable ${money(s.context.fav)}`} />
        <Stat label="Market-value net" value={money(s.market.central, 1)} sub="every win at the market price" />
      </div>
      <div>
        <h3 style={{ marginBottom: 8 }}>What moved, valued ($M surplus; bar = central, line = range)</h3>
        <ContributionBars rows={rows} fmt={(v) => money(v, 1)} />
      </div>
      <div className="card sunk">
        <h3 style={{ marginBottom: 6 }}>Why</h3>
        <ul className="small" style={{ margin: 0, paddingLeft: 18 }}>
          {explainSide(s, a.berth).map((t) => <li key={t}>{t}</li>)}
        </ul>
      </div>
    </div>
  );
}

function PlayerCard({ x, v }: { x: Asset; v: AssetValue }) {
  const p = x.proj;
  const line = x.preTradeLine ?? {};
  const sc = x.statcast ?? {};
  const isP = p && (p.role === "SP" || p.role === "RP");
  return (
    <div className="card flat stack">
      <div className="spread">
        <div>
          <h3>{x.player}</h3>
          <div className="muted xs">{teamName(x.from)} → {teamName(x.to)} · {x.pos}{p ? ` · age ${num(p.age, 0)}` : ""}</div>
        </div>
        <span className="chip">{moneyPlain(v.central, 1)}</span>
      </div>
      {x.injury && <div className="notice xs">Injury at trade: {x.injury}</div>}
      {p && (
        <div className="grid g3">
          <Stat label="Projected WAR / season" value={num(p.warPerSeason, 1)} sub={`availability ${pct(p.availability)}`} />
          <Stat label="Rest-of-season WAR" value={num(v.rosWar.central, 2)} sub={`${x.gamesLeft} games left${x.gamesMissed ? `, ${x.gamesMissed} on IL` : ""}`} />
          <Stat label="Salary 2026" value={moneyPlain(x.salary, 2)} sub={x.salaryShare !== 1 ? `buyer pays ${pct(x.salaryShare)}` : `control through ${x.controlThrough}`} />
        </div>
      )}
      {isP ? (
        <div className="small mono muted">
          pre-trade: {line.IP ?? "—"} IP · ERA {line.ERA ?? "—"} · FIP {line.FIP ?? "—"} · K {pct(Number(line["K%"]), 1)} · BB {pct(Number(line["BB%"]), 1)}
          {sc.xwOBA != null && <> · wOBA/xwOBA allowed {rate3(sc.wOBA)} / {rate3(sc.xwOBA)}</>}
        </div>
      ) : (
        <div className="small mono muted">
          pre-trade: {line.PA ?? "—"} PA · {line.AVG ?? "—"}/{line.OBP ?? "—"}/{line.SLG ?? "—"} · {line.HR ?? "—"} HR
          {sc.xwOBA != null && <> · wOBA/xwOBA {rate3(sc.wOBA)} / {rate3(sc.xwOBA)}</>}
        </div>
      )}
      {v.byYear.length > 0 && (
        <div className="table-wrap">
          <table className="t">
            <thead><tr><th>Season</th><th className="num">WAR</th><th className="num">Salary</th><th className="num">Surplus (disc.)</th><th>Basis</th></tr></thead>
            <tbody>
              {v.byYear.map((y) => (
                <tr key={y.year}>
                  <td className="mono">{y.year}</td>
                  <td className="num">{num(y.war, 2)}</td>
                  <td className="num">{moneyPlain(y.salary, 2)}</td>
                  <td className="num">{moneyPlain(y.surplus, 1)}</td>
                  <td className="xs muted">{y.guaranteed ? "contracted" : x.futureStatus?.[String(y.year)] ?? "estimate"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {x.contractSource && <div className="faint xs">Contract: {x.contractSource}</div>}
    </div>
  );
}

export default function TradeDetail() {
  const { id = "T01" } = useParams();
  const { result } = useAssumptions();
  const [showRetro, setShowRetro] = useState(false);
  const t = tradeById(id);
  if (!t) return <p>Trade not found. <Link to="/trades">Back to all trades</Link>.</p>;
  const sides = result.sides.filter((s) => s.trade === id);
  const acq = sides.find((s) => s.team === t.acquirer)!;
  const pro = sides.find((s) => s.team === t.provider)!;
  const tAssets = [...acq.recv, ...acq.give];
  const mlbAssets = tAssets.filter((x) => x.kind === "mlb");
  const prospects = tAssets.filter((x) => x.kind === "prospect");
  const sens = sensitivity.filter((r) => r.trade_id === id);
  const an = analogs.filter((r) => r.target === id);

  return (
    <div className="stack-lg">
      <section className="stack">
        <Link to="/trades" className="small muted">← all trades</Link>
        <div className="kicker">{date(t.date)} · {t.type}</div>
        <h1>{teamName(t.acquirer)} acquire {t.headline} from the {teamName(t.provider)}</h1>
        {t.notes && <p className="lede">{t.notes}</p>}
      </section>

      <div className="grid g2">
        <SidePanel s={acq} vals={result.values} />
        <SidePanel s={pro} vals={result.values} />
      </div>

      {mlbAssets.length > 0 && (
        <Section kicker="major leaguers" title="Projections, contracts and underlying indicators (pre-trade only)">
          <div className="grid g2">
            {mlbAssets.map((x) => <PlayerCard key={x.player} x={x} v={result.values.get(x)!} />)}
          </div>
          <p className="muted xs" style={{ marginTop: 10 }}>
            Projections blend three seasons of Baseball-Reference WAR (pitchers mixed 50/50 with FIP-based value, hitters with
            xwOBA-based value), regressed to the league average. Statcast figures use only pitches thrown before the trade date.
          </p>
        </Section>
      )}

      {prospects.length > 0 && (
        <Section kicker="prospects" title="Ranked as of the deadline">
          <div className="table-wrap">
            <table className="t">
              <thead><tr><th>Prospect</th><th>To</th><th>Rank at the time</th><th>Tier</th><th className="num">Value (low–high)</th></tr></thead>
              <tbody>
                {prospects.map((x) => {
                  const v = result.values.get(x)!;
                  return (
                    <tr key={x.player}>
                      <td><b>{x.player}</b><div className="faint xs">{x.pos}{x.isPitcher ? " (pitcher)" : ""}</div></td>
                      <td className="small">{teamName(x.to)}</td>
                      <td className="small">{rankText(x.top100, x.orgRankOld, x.orgRankNew)}<div className="faint xs">{x.rankSource}</div></td>
                      <td className="mono small">{x.tier}</td>
                      <td className="num">{moneyPlain(v.central, 1)} <span className="faint xs">({moneyPlain(v.low, 0)}–{moneyPlain(v.high, 0)})</span></td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </Section>
      )}

      {sens.length > 0 && (
        <Section kicker="sensitivity" title="Does any single assumption flip the verdict?">
          <div className="grid g2">
            {[acq, pro].map((s) => {
              const rows = sens.filter((r) => r.team === s.team).map((r) => ({ label: r.scenario, value: r.context_net, base: r.scenario === "Base case" }));
              return (
                <div className="card" key={s.team}>
                  <h3 style={{ marginBottom: 8 }}>{teamName(s.team)}</h3>
                  <DotPlot rows={rows} fmt={(v) => money(v)} xLabel="context-adjusted net ($M), default model" />
                </div>
              );
            })}
          </div>
          <p className="muted xs" style={{ marginTop: 8 }}>Precomputed with the Python pipeline at default settings (one assumption changed at a time). Use the assumptions page to combine changes.</p>
        </Section>
      )}

      {an.length > 0 && (
        <Section kicker="history" title="Nearest historical deadline trades">
          <div className="table-wrap">
            <table className="t">
              <thead><tr><th>Analog</th><th className="num">Distance</th><th className="num hide-sm">Stability</th><th>Largest difference</th><th className="num">Buyer net: expected → realized</th><th className="num">Seller realized</th></tr></thead>
              <tbody>
                {an.map((r) => {
                  const h = historyById(r.analog);
                  return (
                    <tr key={r.analog}>
                      <td><b>{h?.date.slice(0, 4)} {r.analog_headline}</b><div className="muted xs">{teamName(r.analog_seller)} → {teamName(r.analog_buyer)} · {h?.categories}</div></td>
                      <td className="num">{num(r.distance, 2)}</td>
                      <td className="num hide-sm">{pct(r.share_in_top_k)}</td>
                      <td className="small mono">{r.largest_gap}</td>
                      <td className="num">{money(r.analog_buyer_exante)} → <span className={r.analog_buyer_expost >= 0 ? "pos" : "neg"}>{money(r.analog_buyer_expost)}</span></td>
                      <td className={`num ${r.analog_seller_expost >= 0 ? "pos" : "neg"}`}>{money(r.analog_seller_expost)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
          <p className="muted xs" style={{ marginTop: 8 }}>
            Analogs are matched on control, projection, age, position, both clubs' playoff odds, package size and injury
            status. Distances above ~3 mean no close twin exists. History frames the range of outcomes; it does not forecast this trade.
          </p>
        </Section>
      )}

      <Section kicker="sources" title="Contemporaneous coverage">
        <ul className="small">
          {t.sources.map((s) => (
            <li key={s.url}><ExtLink href={s.url}>{s.title}</ExtLink> <span className="faint xs">· published {s.published ? date(s.published) : "—"}</span></li>
          ))}
        </ul>
        {t.qo.note && <p className="muted xs">Qualifying-offer note: {t.qo.note}</p>}
      </Section>

      <section className="retro stack">
        <div className="spread">
          <div>
            <div className="kicker">retrospective · after the deadline</div>
            <h3>What actually happened (not used in any verdict)</h3>
          </div>
          <button className="btn" onClick={() => setShowRetro((v) => !v)}>{showRetro ? "hide" : "show"}</button>
        </div>
        {showRetro && (
          <div className="stack">
            <div className="table-wrap">
              <table className="t">
                <thead><tr><th>Player</th><th>New club</th><th className="num">bWAR after the trade (2026)</th></tr></thead>
                <tbody>
                  {tAssets.filter((x) => x.retro && x.kind !== "cash" && x.kind !== "fixed").map((x) => (
                    <tr key={x.player}><td>{x.player}</td><td>{teamName(x.to)}</td><td className="num">{num(x.retro!.war, 2)}</td></tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div className="small muted">
              {[acq, pro].map((s) => {
                const c = contextFor(s.trade, s.team);
                return c?.outcome ? (
                  <div key={s.team}>{teamName(s.team)}: finished {c.outcome.finalW}-{c.outcome.finalL}, {c.outcome.madePlayoffs ? `made the playoffs by ${num(c.outcome.margin, 1)} games` : `missed the playoffs by ${num(-c.outcome.margin, 1)} games`}.</div>
                ) : null;
              })}
            </div>
          </div>
        )}
      </section>
    </div>
  );
}
