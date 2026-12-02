/**
 * Parity test: the in-browser model (src/lib/model.ts) at default assumptions must
 * reproduce the Python pipeline's trade-side values (src/data/sides.json).
 * Run: npm run parity
 */
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { defaultAssumptions, evaluateAll } from "../src/lib/model";
import type { Asset, Context, Meta, PySide, Trade } from "../src/lib/types";

const here = dirname(fileURLToPath(import.meta.url));
const load = <T>(f: string): T => JSON.parse(readFileSync(join(here, "..", "src", "data", f), "utf8")) as T;

const meta = load<Meta>("meta.json");
const trades = load<Trade[]>("trades.json");
const assets = load<Asset[]>("assets.json");
const contexts = load<Context[]>("contexts.json");
const py = load<PySide[]>("sides.json");

const { sides } = evaluateAll({ meta, trades, assets, contexts }, defaultAssumptions(meta));
const tol = 0.05; // $M (JSON values are rounded to 4 decimals)
let worst = 0;
let failures = 0;
for (const p of py) {
  const s = sides.find((x) => x.trade === p.trade_id && x.team === p.team);
  if (!s) {
    console.error(`missing side ${p.trade_id} ${p.team}`);
    failures++;
    continue;
  }
  const pairs: [string, number, number][] = [
    ["market_net", s.market.central, p.market_net],
    ["market_fav", s.market.fav, p.market_fav],
    ["market_unfav", s.market.unfav, p.market_unfav],
    ["context_net", s.context.central, p.context_net],
    ["context_fav", s.context.fav, p.context_fav],
    ["context_unfav", s.context.unfav, p.context_unfav],
  ];
  for (const [k, js, pv] of pairs) {
    const d = Math.abs(js - pv);
    worst = Math.max(worst, d);
    if (d > tol) {
      console.error(`${p.trade_id} ${p.team} ${k}: ts=${js.toFixed(3)} py=${pv.toFixed(3)} diff=${d.toFixed(3)}`);
      failures++;
    }
  }
  if (s.verdict !== p.verdict) {
    console.error(`${p.trade_id} ${p.team} verdict: ts=${s.verdict} py=${p.verdict}`);
    failures++;
  }
}
console.log(`checked ${py.length} trade sides; worst abs diff $${worst.toFixed(4)}M; failures ${failures}`);
process.exit(failures ? 1 : 0);
