import { useMemo } from "react";
import { useKeepNavigate } from "../lib/nav";
import { Slider, Stat, VerdictBadge } from "../components/UI";
import { DEFAULTS, useAssumptions } from "../lib/assumptions";
import { dataset, teamName, tradeById } from "../lib/data";
import { money, moneyPlain, pct } from "../lib/format";
import { evaluateAll } from "../lib/model";

export default function Assumptions() {
  const { a, set, reset, isDefault, result } = useAssumptions();
  const nav = useKeepNavigate();
  const base = useMemo(() => evaluateAll(dataset, DEFAULTS), []);
  const rows = useMemo(
    () => result.sides.map((s) => {
      const b = base.sides.find((x) => x.trade === s.trade && x.team === s.team)!;
      return { s, b, changed: s.verdict !== b.verdict };
    }).sort((p, q) => q.s.context.central - p.s.context.central),
    [result, base],
  );
  const changed = rows.filter((r) => r.changed).length;
  const count = (k: string) => result.sides.filter((s) => s.verdict === k).length;

  return (
    <div className="stack-lg">
      <section className="stack">
        <div className="kicker">assumptions lab</div>
        <h1>Change the assumptions; watch every verdict move</h1>
        <p className="lede">
          Every value on this site is recomputed in your browser from the same ingredients as the research pipeline:
          projection paths, contracts, prospect tiers and each club's playoff leverage on its trade date. Settings are
          stored in the URL, so a configuration can be shared as a link.
        </p>
      </section>

      <div className="grid g2" style={{ alignItems: "start" }}>
        <div className="card stack">
          <Slider label="Prospect values" value={a.prospectMult} min={0.25} max={2} step={0.05}
            display={`×${a.prospectMult.toFixed(2)}`}
            help="Scales every tier value (central tiers follow FanGraphs' 2026 prospect valuation). Lower if you think prospects are overrated." onChange={(v) => set({ prospectMult: v })} />
          <Slider label="Price of a win ($/WAR)" value={a.dpwMult} min={0.6} max={1.4} step={0.05}
            display={`×${a.dpwMult.toFixed(2)} (${moneyPlain(11.2 * a.dpwMult, 1)} in 2026)`}
            help="Free-agent price of one win; scales MLB surplus and prospect dollars together." onChange={(v) => set({ dpwMult: v })} />
          <Slider label="Value of a postseason berth" value={a.berth} min={0} max={400} step={10}
            display={moneyPlain(a.berth, 0)}
            help="What one playoff appearance is worth to a club (revenue + title equity). Rest-of-season wins are valued at playoff leverage × this." onChange={(v) => set({ berth: v })} />
          <Slider label="Projection multiplier" value={a.projMult} min={0.5} max={1.5} step={0.05}
            display={`×${a.projMult.toFixed(2)}`}
            help="Scales every MLB projection (the ±30% bands move with it)." onChange={(v) => set({ projMult: v })} />
          <Slider label="Discount rate" value={a.discount} min={0} max={0.2} step={0.01}
            display={pct(a.discount)}
            help="Nominal annual rate on future seasons (the price of a win also grows ~3% a year)." onChange={(v) => set({ discount: v })} />
          <div className="control">
            <div className="head"><label>Playoff leverage source</label></div>
            <div className="seg" role="group">
              <button className={!a.zipsLeverage ? "on" : ""} onClick={() => set({ zipsLeverage: false })}>standings simulation</button>
              <button className={a.zipsLeverage ? "on" : ""} onClick={() => set({ zipsLeverage: true })}>calibrated to ZiPS</button>
            </div>
            <div className="help">ZiPS calibration shifts each listed club's strength until simulated odds match FanGraphs' ZiPS deadline projections (10 clubs).</div>
          </div>
          <div className="row">
            <button className="btn" onClick={reset} disabled={isDefault}>reset to defaults</button>
            {!isDefault && <span className="small muted">{changed} verdict{changed === 1 ? "" : "s"} changed vs. default</span>}
          </div>
        </div>

        <div className="stack">
          <div className="grid g2">
            <div className="card flat"><Stat label="Robustly favorable" value={`▲ ${count("robustly favorable")}`} /></div>
            <div className="card flat"><Stat label="Robustly unfavorable" value={`▼ ${count("robustly unfavorable")}`} /></div>
            <div className="card flat"><Stat label="Assumption-sensitive" value={count("favorable (assumption-sensitive)") + count("unfavorable (assumption-sensitive)")} /></div>
            <div className="card flat"><Stat label="Roughly neutral" value={count("roughly neutral")} /></div>
          </div>
          <div className="notice">
            Detroit's Skubal sale turns negative only if prospects are worth a quarter of their published values <i>and</i> a
            postseason berth is worth $400M at the same time. Boston's Rutschman purchase stays negative in every
            combination tested, even then, and even with every projection raised 50%.
          </div>
        </div>
      </div>

      <div className="table-wrap">
        <table className="t">
          <thead>
            <tr><th>Club · trade</th><th>Role</th><th className="num">Context net</th><th className="num hide-sm">Range</th><th>Verdict</th><th className="hide-sm">Default</th></tr>
          </thead>
          <tbody>
            {rows.map(({ s, b, changed: ch }) => {
              const t = tradeById(s.trade)!;
              return (
                <tr key={`${s.trade}-${s.team}`} className="click" onClick={() => nav(`/trades/${s.trade}`)}>
                  <td><b>{teamName(s.team)}</b><div className="muted xs">{t.headline} ({s.trade})</div></td>
                  <td className="role">{s.role}</td>
                  <td className={`num ${s.context.central >= 0 ? "pos" : "neg"}`}>{money(s.context.central, 1)}</td>
                  <td className="num hide-sm faint">{money(s.context.unfav)} … {money(s.context.fav)}</td>
                  <td><VerdictBadge v={s.verdict} compact />{ch && <span className="xs" style={{ color: "var(--accent)", marginLeft: 6 }}>changed</span>}</td>
                  <td className="hide-sm"><VerdictBadge v={b.verdict} compact /></td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
