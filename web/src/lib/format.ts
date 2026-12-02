export const money = (x: number | null | undefined, digits = 0) => {
  if (x === null || x === undefined || Number.isNaN(x)) return "—";
  const sign = x > 0 ? "+" : x < 0 ? "−" : "";
  const abs = Math.abs(x);
  if (abs >= 1000) return `${sign}$${(abs / 1000).toFixed(1)}B`;
  return `${sign}$${abs.toFixed(digits)}M`;
};

export const moneyPlain = (x: number | null | undefined, digits = 1) => {
  if (x === null || x === undefined || Number.isNaN(x)) return "—";
  const abs = Math.abs(x);
  if (abs >= 1000) return `$${(abs / 1000).toFixed(1)}B`;
  return `${x < 0 ? "−" : ""}$${abs.toFixed(digits)}M`;
};

export const pct = (x: number | null | undefined, digits = 0) =>
  x === null || x === undefined || Number.isNaN(x) ? "—" : `${(100 * x).toFixed(digits)}%`;

export const pts = (x: number | null | undefined, digits = 1) =>
  x === null || x === undefined || Number.isNaN(x) ? "—" : `${x >= 0 ? "+" : "−"}${Math.abs(100 * x).toFixed(digits)} pts`;

export const num = (x: number | null | undefined, digits = 1) =>
  x === null || x === undefined || Number.isNaN(x) ? "—" : x.toFixed(digits);

export const signed = (x: number | null | undefined, digits = 1) =>
  x === null || x === undefined || Number.isNaN(x) ? "—" : `${x > 0 ? "+" : x < 0 ? "−" : ""}${Math.abs(x).toFixed(digits)}`;

export const rate3 = (x: number | string | null | undefined) => {
  if (x === null || x === undefined || x === "") return "—";
  const n = typeof x === "string" ? Number(x) : x;
  if (Number.isNaN(n)) return String(x);
  return n.toFixed(3).replace(/^0/, "");
};

export const date = (iso: string | null | undefined) => {
  if (!iso) return "—";
  const d = new Date(iso.length <= 10 ? `${iso}T12:00:00Z` : iso);
  return d.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "UTC" });
};

export const rankText = (top100?: number | null, oldRank?: number | null, newRank?: number | null) => {
  const parts: string[] = [];
  if (top100) parts.push(`MLB No. ${top100}`);
  if (oldRank) parts.push(`org No. ${oldRank}`);
  else if (newRank) parts.push(`new org No. ${newRank}`);
  return parts.length ? parts.join(" · ") : "unranked";
};

/** Axis tick for $M values: "−$200M", "$0M", "$50M". */
export const axisMoney = (v: number) => (v < 0 ? `−$${Math.abs(Math.round(v))}M` : `$${Math.round(v)}M`);
