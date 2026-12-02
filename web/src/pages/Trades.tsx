import { useMemo, useState } from "react";
import { useKeepNavigate } from "../lib/nav";
import { VerdictBadge } from "../components/UI";
import { useAssumptions } from "../lib/assumptions";
import { teamName, trades } from "../lib/data";
import { date, money } from "../lib/format";

type SortKey = "date" | "buyer" | "seller" | "gap";

export default function Trades() {
  const { result } = useAssumptions();
  const nav = useKeepNavigate();
  const [club, setClub] = useState("all");
  const [verdict, setVerdict] = useState("all");
  const [sort, setSort] = useState<SortKey>("gap");

  const rows = useMemo(() => {
    const r = trades.map((t) => {
      const buyer = result.sides.find((s) => s.trade === t.id && s.team === t.acquirer)!;
      const seller = result.sides.find((s) => s.trade === t.id && s.team === t.provider)!;
      return { t, buyer, seller };
    });
    const filtered = r.filter(({ t, buyer, seller }) =>
      (club === "all" || t.acquirer === club || t.provider === club) &&
      (verdict === "all" || buyer.verdict.includes(verdict) || seller.verdict.includes(verdict)),
    );
    const key = {
      date: (x: (typeof r)[number]) => x.t.date + x.t.id,
      buyer: (x: (typeof r)[number]) => -x.buyer.context.central,
      seller: (x: (typeof r)[number]) => -x.seller.context.central,
      gap: (x: (typeof r)[number]) => -Math.abs(x.buyer.context.central - x.seller.context.central),
    }[sort];
    return filtered.sort((p, q) => (key(p) < key(q) ? -1 : key(p) > key(q) ? 1 : 0));
  }, [result, club, verdict, sort]);

  const clubs = Array.from(new Set(trades.flatMap((t) => [t.acquirer, t.provider]))).sort();

  return (
    <div className="stack-lg">
      <section className="stack">
        <div className="kicker">all evaluated trades</div>
        <h1>{trades.length} deadline trades, both sides</h1>
        <p className="lede">
          Net values are context-adjusted surplus ($M) for each club under the current assumptions. Click a row for
          the full breakdown: assets, projections, contracts, playoff context, analogs and sources.
        </p>
      </section>
      <div className="row">
        <select className="sel" value={club} onChange={(e) => setClub(e.target.value)} aria-label="Filter by club">
          <option value="all">all clubs</option>
          {clubs.map((c) => <option key={c} value={c}>{teamName(c)}</option>)}
        </select>
        <select className="sel" value={verdict} onChange={(e) => setVerdict(e.target.value)} aria-label="Filter by verdict">
          <option value="all">all verdicts</option>
          <option value="robustly">robust verdicts only</option>
          <option value="unfavorable">any unfavorable side</option>
          <option value="neutral">roughly neutral</option>
        </select>
        <div className="seg" role="group" aria-label="Sort">
          {(["gap", "buyer", "seller", "date"] as SortKey[]).map((k) => (
            <button key={k} className={sort === k ? "on" : ""} onClick={() => setSort(k)}>
              {{ gap: "biggest gap", buyer: "best for buyer", seller: "best for seller", date: "date" }[k]}
            </button>
          ))}
        </div>
      </div>
      <div className="table-wrap">
        <table className="t">
          <thead>
            <tr>
              <th>Trade</th>
              <th className="hide-sm">Date</th>
              <th>Buyer</th>
              <th className="num">Buyer net</th>
              <th>Seller</th>
              <th className="num">Seller net</th>
            </tr>
          </thead>
          <tbody>
            {rows.map(({ t, buyer, seller }) => (
              <tr key={t.id} className="click" onClick={() => nav(`/trades/${t.id}`)}>
                <td>
                  <div style={{ fontWeight: 600 }}>{t.headline}</div>
                  <div className="muted xs">{t.type}</div>
                </td>
                <td className="hide-sm mono small">{date(t.date)}</td>
                <td>
                  <div className="small">{teamName(t.acquirer)}</div>
                  <VerdictBadge v={buyer.verdict} compact />
                </td>
                <td className={`num ${buyer.context.central >= 0 ? "pos" : "neg"}`}>{money(buyer.context.central)}</td>
                <td>
                  <div className="small">{teamName(t.provider)}</div>
                  <VerdictBadge v={seller.verdict} compact />
                </td>
                <td className={`num ${seller.context.central >= 0 ? "pos" : "neg"}`}>{money(seller.context.central)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="muted small">
        Buyers usually look negative in surplus terms — the deadline premium a contender pays because a win is worth
        more to it. Judge a buyer against its own playoff leverage and against other buyers, not against zero alone.
      </p>
    </div>
  );
}
