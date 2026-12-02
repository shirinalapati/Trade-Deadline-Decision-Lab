import { Fragment, useState } from "react";
import { Dumbbell } from "../components/Charts";
import { Section, Stat } from "../components/UI";
import { analogs, backtest, history, teamName } from "../lib/data";
import { axisMoney, money, num, pct } from "../lib/format";

export default function History() {
  const [open, setOpen] = useState<string | null>(null);
  const featuredAnalogs = new Set(analogs.filter((r) => r.target === "T01" || r.target === "T02").map((r) => r.analog));
  const rows = history.map((h) => {
    const b = h.sides.find((s) => s.team === h.acquirer)!;
    return {
      id: h.id, label: `${h.date.slice(0, 4)} ${h.acquirer} · ${h.headline}`, a: b.market_net, b: b.real_net,
      highlight: featuredAnalogs.has(h.id),
      tip: (
        <span>
          <b>{h.headline}</b> ({teamName(h.provider)} → {teamName(h.acquirer)}, {h.date})<br />
          buyer expected {money(b.market_net)} → realized {money(b.real_net)}<br />
          WAR received / given: {num(b.real_war_in, 1)} / {num(b.real_war_out, 1)}<br />
          {h.categories}
        </span>
      ),
    };
  });
  const s = backtest.summary;
  return (
    <div className="stack-lg">
      <section className="stack">
        <div className="kicker">25 historical deadline trades · 2014–2023</div>
        <h1>What similar decisions produced</h1>
        <p className="lede">
          Each historical trade was valued exactly like the 2026 trades, using only what was known at the time, then
          compared with what the players actually produced for their new clubs through 2026. The sample was chosen to
          span trade types, so treat this as a structured retrospective, not a forecasting test.
        </p>
      </section>

      <div className="grid g4">
        <div className="card flat"><Stat label="Rank agreement (buyers)" value={`ρ = ${num(s.buyers_market.spearman, 2)}`} sub={`90% CI ${num(s.buyers_market.rho_90ci_low, 2)} to ${num(s.buyers_market.rho_90ci_high, 2)}`} /></div>
        <div className="card flat"><Stat label="Sign agreement" value={pct(s.buyers_market.sign_agreement)} sub={`naive "buyers lose" rule: ${pct(s.naive_sign_agreement_buyers_always_lose)}`} /></div>
        <div className="card flat"><Stat label="Mean buyer net" value={`${money(s.mean_exante_buyers)} → ${money(s.mean_expost_buyers)}`} sub="expected → realized" /></div>
        <div className="card flat"><Stat label="Leave-one-out ρ" value={`${num(s.loo_spearman_min, 2)} to ${num(s.loo_spearman_max, 2)}`} sub="no single trade drives the result" /></div>
      </div>

      <Section kicker="expected vs realized" title="Buyer's net value at the deadline and through 2026">
        <div className="card">
          <Dumbbell rows={rows} xLabel="net value to the acquiring club ($M surplus; >0 = acquirer came out ahead)" aLabel="expected at the deadline" bLabel="realized through 2026" fmt={axisMoney} />
          <p className="muted xs" style={{ marginTop: 8 }}>Highlighted rows are the nearest analogs to the lab's two featured 2026 decisions. Realized value counts WAR produced for the acquiring club only and ignores later flips (e.g., Lewis Brinson to the Yelich trade).</p>
        </div>
      </Section>

      <Section kicker="what this means" title="Lessons, with their limits">
        <div className="grid g3">
          <div className="card flat stack"><h3>Not a forecaster</h3><p className="muted small">Ex ante value sorts outcomes only weakly. The median realized prospect value is $0 while the top few return $50–145M — variance swamps expected value.</p></div>
          <div className="card flat stack"><h3>Secondary pieces matter</h3><p className="muted small">Several of the biggest seller wins came from players outside the Top 100 (Abreu, Hader, Boyd, Montas, Adames). Returns with several credible bets give sellers more chances.</p></div>
          <div className="card flat stack"><h3>Titles don't settle value</h3><p className="muted small">Champions appear on both sides of the ledger: the 2016 Cubs lost value on Chapman; the 2017 Astros gained on Verlander. Decision quality and outcome are different questions.</p></div>
        </div>
      </Section>

      <Section kicker="prospect tiers" title="Assumed vs realized value by tier (67 prospects)">
        <div className="table-wrap">
          <table className="t">
            <thead><tr><th>Tier</th><th className="num">n</th><th className="num">Mean assumed</th><th className="num">Mean realized</th><th className="num">Median realized</th><th className="num">Realized ÷ assumed</th><th className="num hide-sm">Leave-one-out range</th></tr></thead>
            <tbody>
              {backtest.calibration.map((c) => (
                <tr key={c.tier}>
                  <td className="mono">{c.tier}</td><td className="num">{c.n_prospects}</td>
                  <td className="num">${num(c.mean_assumed, 1)}M</td><td className="num">${num(c.mean_realized, 1)}M</td>
                  <td className="num">${num(c.median_realized, 1)}M</td><td className="num">{num(c.realized_to_assumed, 2)}</td>
                  <td className="num hide-sm">{num(c.loo_ratio_min, 2)} – {num(c.loo_ratio_max, 2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="muted xs" style={{ marginTop: 8 }}>Top-100 tiers are roughly calibrated; lower tiers realized more than assumed, driven by a few famous hits in a sample that over-represents famous trades. The tiers are therefore not recalibrated.</p>
      </Section>

      <Section kicker="the sample" title="All 25 trades">
        <div className="table-wrap">
          <table className="t">
            <thead><tr><th>Trade</th><th className="num">Buyer odds</th><th className="num">Expected</th><th className="num">Realized</th><th className="hide-sm">Illustrates</th></tr></thead>
            <tbody>
              {history.map((h) => {
                const b = h.sides.find((x) => x.team === h.acquirer)!;
                return (
                  <Fragment key={h.id}>
                    <tr className="click" onClick={() => setOpen(open === h.id ? null : h.id)}>
                      <td><b>{h.date.slice(0, 4)} {h.headline}</b><div className="muted xs">{teamName(h.provider)} → {teamName(h.acquirer)}</div></td>
                      <td className="num">{pct(b.p_playoffs)}</td>
                      <td className="num">{money(b.market_net)}</td>
                      <td className={`num ${b.real_net >= 0 ? "pos" : "neg"}`}>{money(b.real_net)}</td>
                      <td className="hide-sm xs muted">{h.categories}</td>
                    </tr>
                    {open === h.id && (
                      <tr>
                        <td colSpan={5}>
                          <div className="table-wrap">
                            <table className="t">
                              <thead><tr><th>Player</th><th>To</th><th>Pre-trade rank / tier</th><th className="num">Assumed</th><th className="num">WAR for new club</th><th className="num">Realized surplus</th></tr></thead>
                              <tbody>
                                {h.assets.filter((x) => x.kind !== "cash" && x.kind !== "fixed").map((x) => (
                                  <tr key={x.player}>
                                    <td>{x.player}</td><td>{teamName(x.to)}</td>
                                    <td className="small">{x.kind === "prospect" ? `${x.tier ?? ""}${x.top100 ? ` · MLB No. ${x.top100}` : ""}${x.orgRank ? ` · org No. ${x.orgRank}` : ""}` : "MLB player"}</td>
                                    <td className="num">{x.assumed != null ? `$${num(x.assumed, 1)}M` : "—"}</td>
                                    <td className="num">{num(x.realWar, 1)}</td>
                                    <td className="num">{money(x.realSurplus, 1)}</td>
                                  </tr>
                                ))}
                              </tbody>
                            </table>
                          </div>
                          {h.notes && <p className="xs muted" style={{ marginTop: 6 }}>{h.notes}</p>}
                        </td>
                      </tr>
                    )}
                  </Fragment>
                );
              })}
            </tbody>
          </table>
        </div>
      </Section>
    </div>
  );
}
