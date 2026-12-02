import { useMemo } from "react";
import { KeepLink as Link } from "../lib/nav";
import { ContributionBars } from "../components/Charts";
import { VerdictBadge } from "../components/UI";
import { useAssumptions } from "../lib/assumptions";
import { clubs, teamName, tradeById } from "../lib/data";
import { money, num, signed } from "../lib/format";

export default function Clubs() {
  const { result } = useAssumptions();
  const ledger = useMemo(() => {
    const by = new Map<string, typeof result.sides>();
    result.sides.forEach((s) => by.set(s.team, [...(by.get(s.team) ?? []), s]));
    return Array.from(by.entries()).map(([team, ss]) => {
      const info = clubs.find((c) => c.team === team);
      return {
        team, sides: ss,
        net: ss.reduce((x, s) => x + s.context.central, 0),
        lo: ss.reduce((x, s) => x + s.context.unfav, 0),
        hi: ss.reduce((x, s) => x + s.context.fav, 0),
        ros: ss.reduce((x, s) => x + s.rosIn - s.rosOut, 0),
        zips: info?.zips ?? null,
      };
    }).sort((p, q) => q.net - p.net);
  }, [result]);

  return (
    <div className="stack-lg">
      <section className="stack">
        <div className="kicker">club ledgers</div>
        <h1>Each club's deadline, added up</h1>
        <p className="lede">
          The sum of a club's context-adjusted net value across every evaluated trade it made, next to how many
          rest-of-season wins it added or shed — and, where available, how FanGraphs' ZiPS saw its playoff odds move.
          Only the 26 evaluated trades count; smaller moves are not included.
        </p>
      </section>
      <div className="card">
        <h3 style={{ marginBottom: 10 }}>Net value by club ($M; bar = central, line = sum of unfavourable to favourable cases)</h3>
        <ContributionBars
          rows={ledger.map((c) => ({
            label: teamName(c.team), sub: `${c.sides.length} trade${c.sides.length > 1 ? "s" : ""}`,
            central: c.net, low: c.lo, high: c.hi,
            tip: (<span><b>{teamName(c.team)}</b><br />net {money(c.net, 1)} · ROS WAR {signed(c.ros, 2)}</span>),
          }))}
          fmt={(v) => money(v)}
        />
      </div>
      <div className="table-wrap">
        <table className="t">
          <thead>
            <tr><th>Club</th><th className="num">Net ($M)</th><th className="num">ROS WAR</th><th className="num hide-sm">ZiPS playoff odds</th><th>Trades</th></tr>
          </thead>
          <tbody>
            {ledger.map((c) => (
              <tr key={c.team}>
                <td><b>{teamName(c.team)}</b></td>
                <td className={`num ${c.net >= 0 ? "pos" : "neg"}`}>{money(c.net, 1)}</td>
                <td className="num">{signed(c.ros, 2)}</td>
                <td className="num hide-sm">{c.zips ? `${num(c.zips.playoff_before, 0)}% → ${num(c.zips.playoff_after, 0)}%` : "—"}</td>
                <td>
                  <div className="stack" style={{ gap: 4 }}>
                    {c.sides.map((s) => {
                      const t = tradeById(s.trade)!;
                      return (
                        <div key={s.trade} className="row" style={{ gap: 8 }}>
                          <Link to={`/trades/${s.trade}`} className="pill-link small">{t.headline}</Link>
                          <span className="role">{s.role}</span>
                          <VerdictBadge v={s.verdict} compact />
                        </div>
                      );
                    })}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
