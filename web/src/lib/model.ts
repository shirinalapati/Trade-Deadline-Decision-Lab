/**
 * TypeScript port of the Python valuation (src/tdl/valuation.py + evaluate.py).
 * Given user assumptions it recomputes every asset's surplus value and every club's
 * market and context-adjusted net value. scripts/parity.ts checks that the defaults
 * reproduce the Python pipeline's results.
 */
import type { Asset, Context, Meta, Scen, Trade } from "./types";

export interface Assumptions {
  /** multiplies every prospect tier value */
  prospectMult: number;
  /** multiplies the price of a win in every season (also scales prospect dollars) */
  dpwMult: number;
  /** nominal annual discount rate for future seasons */
  discount: number;
  /** central value of a postseason berth ($M); low/high bands are half / double */
  berth: number;
  /** multiplies every MLB projection (central case) */
  projMult: number;
  /** use leverage calibrated to contemporaneous ZiPS odds where available */
  zipsLeverage: boolean;
}

export const defaultAssumptions = (meta: Meta): Assumptions => ({
  prospectMult: 1,
  dpwMult: 1,
  discount: meta.discountRate,
  berth: meta.berthValue.central,
  projMult: 1,
  zipsLeverage: false,
});

export interface AssetValue {
  low: number; central: number; high: number;          // total surplus ($M)
  futLow: number; futCentral: number; futHigh: number;  // non-rest-of-season part
  rosWar: { low: number; central: number; high: number };
  rosSalary: number;
  byYear: { year: number; war: number; salary: number; surplus: number; guaranteed: boolean }[];
}

export interface SideValue {
  trade: string; team: string; role: string;
  recv: Asset[]; give: Asset[];
  leverage: number; pPlayoffs: number;
  rosIn: number; rosOut: number; dP: number;
  surplusIn: number; surplusOut: number; qo: number;
  market: { central: number; fav: number; unfav: number };
  context: { central: number; fav: number; unfav: number };
  nonRos: number;
  breakeven: number | null;
  verdict: Verdict;
}

export type Verdict =
  | "robustly favorable"
  | "robustly unfavorable"
  | "favorable (assumption-sensitive)"
  | "unfavorable (assumption-sensitive)"
  | "roughly neutral";

const dpw = (meta: Meta, yr: number, a: Assumptions) =>
  (meta.dollarsPerWar[String(yr)] ?? 11.2) * a.dpwMult;

function estimateSalary(meta: Meta, yr: number, war: number, status: string, last: number) {
  const min = meta.minSalary[String(yr)] ?? 0.8;
  if (status === "pre") return min;
  if (status.startsWith("arb")) {
    const k = Number(status.slice(3));
    const w = Math.max(war, 0);
    const raise = Math.min(Math.max(meta.arb.perWar * w, meta.arb.minRaise), meta.arb.maxRaise);
    if (k === 1 && last <= 1.0) return Math.max(meta.arb.firstBase + meta.arb.perWar * w, min);
    return Math.max(last + raise, min);
  }
  return Math.max(war, 0) * (meta.dollarsPerWar[String(yr)] ?? 11.2);
}

function mlbValue(meta: Meta, asset: Asset, season: number, rateMult: number, a: Assumptions) {
  const p = asset.proj!;
  const games = asset.gamesLeft ?? 0;
  const frac = games / meta.gamesPerSeason;
  const availGames = Math.max(games - (asset.gamesMissed ?? 0), 0);
  const rosWar = p.rateFull * rateMult * Math.min(p.availability, 1) * availGames / meta.gamesPerSeason;
  const salary = (asset.salary ?? 0) * (asset.salaryShare ?? 1);
  const rosSalary = salary * frac;
  const rosSurplus = rosWar * dpw(meta, season, a) - rosSalary;
  let last = salary;
  let fut = 0;
  const byYear: AssetValue["byYear"] = [];
  const years = Object.keys(asset.path ?? {}).map(Number).sort((x, y) => x - y);
  for (const yr of years) {
    const war = (asset.path![String(yr)] ?? 0) * rateMult;
    const known = asset.futureSalaries?.[String(yr)];
    const status = asset.futureStatus?.[String(yr)] ?? "arb3";
    const isKnown = known !== undefined && known !== null;
    const guaranteed = isKnown && status !== "opt";
    const sal = isKnown ? (known as number) : estimateSalary(meta, yr, war, status, last);
    last = sal;
    const disc = Math.pow(1 + a.discount, yr - season);
    let sur = (war * dpw(meta, yr, a) - sal) / disc;
    if (!guaranteed) sur = Math.max(sur, 0);
    fut += sur;
    byYear.push({ year: yr, war, salary: sal, surplus: sur, guaranteed });
  }
  return { rosWar, rosSalary, rosSurplus, fut, byYear, total: rosSurplus + fut };
}

function tierValue(meta: Meta, asset: Asset, season: number, sc: Scen, a: Assumptions) {
  const row = meta.tiers.find((t) => t.tier === asset.tier);
  if (!row) return 0;
  const key = `${asset.isPitcher ? "pit" : "hit"}_${sc}` as keyof typeof row;
  const base = Number(row[key]);
  const scale = (meta.dollarsPerWar[String(season)] ?? 11.2) * a.dpwMult / meta.tierDpwBasis;
  return base * scale * a.prospectMult;
}

export function valueAsset(meta: Meta, asset: Asset, season: number, a: Assumptions): AssetValue {
  if (asset.kind === "prospect") {
    const v = { low: tierValue(meta, asset, season, "low", a), central: tierValue(meta, asset, season, "central", a), high: tierValue(meta, asset, season, "high", a) };
    return { ...v, futLow: v.low, futCentral: v.central, futHigh: v.high, rosWar: { low: 0, central: 0, high: 0 }, rosSalary: 0, byYear: [] };
  }
  if (asset.kind === "fixed" || asset.kind === "cash") {
    const v = asset.fixed ?? 0;
    const lo = asset.kind === "fixed" ? 0 : v;
    const hi = asset.kind === "fixed" ? 2 * v : v;
    return { low: lo, central: v, high: hi, futLow: lo, futCentral: v, futHigh: hi, rosWar: { low: 0, central: 0, high: 0 }, rosSalary: 0, byYear: [] };
  }
  if (!asset.proj) {
    return { low: 0, central: 0, high: 0, futLow: 0, futCentral: 0, futHigh: 0, rosWar: { low: 0, central: 0, high: 0 }, rosSalary: 0, byYear: [] };
  }
  const band = meta.rateBand;
  const lo = mlbValue(meta, asset, season, a.projMult * (1 - band), a);
  const ce = mlbValue(meta, asset, season, a.projMult, a);
  const hi = mlbValue(meta, asset, season, a.projMult * (1 + band), a);
  return {
    low: lo.total, central: ce.total, high: hi.total,
    futLow: lo.fut, futCentral: ce.fut, futHigh: hi.fut,
    rosWar: { low: lo.rosWar, central: ce.rosWar, high: hi.rosWar },
    rosSalary: ce.rosSalary, byYear: ce.byYear,
  };
}

/** Robust = sign survives both bands AND the central effect exceeds $5M. */
export function verdictOf(central: number, fav: number, unfav: number): Verdict {
  if (unfav > 0 && central > 5) return "robustly favorable";
  if (fav < 0 && central < -5) return "robustly unfavorable";
  if (central > 5) return "favorable (assumption-sensitive)";
  if (central < -5) return "unfavorable (assumption-sensitive)";
  return "roughly neutral";
}

export interface Dataset {
  meta: Meta;
  trades: Trade[];
  assets: Asset[];
  contexts: Context[];
}

export function evaluateAll(d: Dataset, a: Assumptions) {
  const values = new Map<Asset, AssetValue>();
  for (const asset of d.assets) {
    const t = d.trades.find((x) => x.id === asset.trade)!;
    values.set(asset, valueAsset(d.meta, asset, Number(t.date.slice(0, 4)), a));
  }
  const berth = { low: a.berth / 2, central: a.berth, high: a.berth * 2 };
  const sides: SideValue[] = [];
  for (const t of d.trades) {
    const ta = d.assets.filter((x) => x.trade === t.id);
    const teams = Array.from(new Set(ta.flatMap((x) => [x.to, x.from]))).sort();
    for (const team of teams) {
      const recv = ta.filter((x) => x.to === team);
      const give = ta.filter((x) => x.from === team);
      const ctx = d.contexts.find((c) => c.trade === t.id && c.team === team);
      const L = (a.zipsLeverage && ctx?.leverageZips != null ? ctx.leverageZips : ctx?.leverage) ?? 0;
      const qo = team === t.provider ? t.qo : { low: 0, central: 0, high: 0 };
      const v = (x: Asset) => values.get(x)!;
      const sum = (xs: Asset[], f: (y: AssetValue) => number) => xs.reduce((s, x) => s + f(v(x)), 0);
      const market = {
        central: sum(recv, (y) => y.central) - sum(give, (y) => y.central) - qo.central,
        fav: sum(recv, (y) => y.high) - sum(give, (y) => y.low) - qo.low,
        unfav: sum(recv, (y) => y.low) - sum(give, (y) => y.high) - qo.high,
      };
      const comp = (inS: Scen, outS: Scen) => {
        const futKey = (s: Scen) => (s === "low" ? "futLow" : s === "high" ? "futHigh" : "futCentral") as "futLow" | "futHigh" | "futCentral";
        const aIn = sum(recv, (y) => y[futKey(inS)] - y.rosSalary);
        const aOut = sum(give, (y) => y[futKey(outS)] - y.rosSalary);
        const rIn = sum(recv, (y) => y.rosWar[inS]);
        const rOut = sum(give, (y) => y.rosWar[outS]);
        return { A: aIn - aOut, d: rIn - rOut };
      };
      const c = comp("central", "central");
      const f = comp("high", "low");
      const u = comp("low", "high");
      c.A -= qo.central; f.A -= qo.low; u.A -= qo.high;
      const vFav = f.d * L > 0 ? berth.high : berth.low;
      const vUnf = u.d * L > 0 ? berth.low : berth.high;
      const context = { central: c.A + c.d * L * berth.central, fav: f.A + f.d * L * vFav, unfav: u.A + u.d * L * vUnf };
      const dP = c.d * L;
      const role = team === t.acquirer ? t.acquirerRole : team === t.provider ? t.providerRole : "other";
      sides.push({
        trade: t.id, team, role, recv, give, leverage: L, pPlayoffs: ctx?.pPlayoffs ?? 0,
        rosIn: sum(recv, (y) => y.rosWar.central), rosOut: sum(give, (y) => y.rosWar.central), dP,
        surplusIn: sum(recv, (y) => y.central), surplusOut: sum(give, (y) => y.central), qo: qo.central,
        market, context, nonRos: c.A,
        breakeven: Math.abs(dP) > 1e-4 ? -c.A / dP : null,
        verdict: verdictOf(context.central, context.fav, context.unfav),
      });
    }
  }
  return { values, sides };
}
