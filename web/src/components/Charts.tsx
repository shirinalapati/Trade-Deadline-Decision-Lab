import { useMemo, useRef, useState, type ReactNode } from "react";
import { useKeepNavigate } from "../lib/nav";

/* --------------------------------------------------------------------------------------
   Tooltip
-------------------------------------------------------------------------------------- */
export function useTip() {
  const [tip, setTip] = useState<{ x: number; y: number; content: ReactNode } | null>(null);
  const show = (e: { clientX: number; clientY: number }, content: ReactNode) =>
    setTip({ x: e.clientX, y: e.clientY, content });
  const hide = () => setTip(null);
  const el = tip ? (
    <div className="tip" style={{ left: Math.min(tip.x + 14, window.innerWidth - 300), top: tip.y + 14 }}>
      {tip.content}
    </div>
  ) : null;
  return { el, show, hide };
}

const niceTicks = (lo: number, hi: number, n = 5) => {
  const span = hi - lo || 1;
  const step0 = span / n;
  const mag = Math.pow(10, Math.floor(Math.log10(step0)));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => span / s <= n) ?? 10 * mag;
  const out: number[] = [];
  for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(Number(v.toFixed(10)));
  return out;
};

const COLORS: Record<string, string> = {
  accent: "var(--accent)",
  teal: "var(--teal)",
  muted: "var(--mark-muted)",
  good: "var(--good)",
  bad: "var(--bad)",
};

/* --------------------------------------------------------------------------------------
   Scatter (with optional slope guides) — hover for details, click to navigate
-------------------------------------------------------------------------------------- */
export interface ScatterPoint {
  id: string;
  x: number;
  y: number;
  label?: string;
  color?: keyof typeof COLORS;
  size?: number;
  tip: ReactNode;
  href?: string;
  showLabel?: boolean;
}

export function Scatter(props: {
  points: ScatterPoint[];
  xLabel: string;
  yLabel: string;
  xFmt?: (v: number) => string;
  yFmt?: (v: number) => string;
  xDomain?: [number, number];
  yDomain?: [number, number];
  slopes?: { slope: number; label: string }[];
  zeroY?: boolean;
  height?: number;
}) {
  const nav = useKeepNavigate();
  const tip = useTip();
  const W = 760, H = props.height ?? 430, m = { l: 62, r: 20, t: 16, b: 48 };
  const xs = props.points.map((p) => p.x), ys = props.points.map((p) => p.y);
  const [x0, x1] = props.xDomain ?? [Math.min(0, ...xs), Math.max(...xs) * 1.1 || 1];
  const [y0, y1] = props.yDomain ?? [Math.min(0, ...ys) * 1.1, Math.max(...ys) * 1.12 || 1];
  const sx = (v: number) => m.l + ((v - x0) / (x1 - x0)) * (W - m.l - m.r);
  const sy = (v: number) => H - m.b - ((v - y0) / (y1 - y0)) * (H - m.t - m.b);
  const xt = niceTicks(x0, x1), yt = niceTicks(y0, y1);
  const fx = props.xFmt ?? ((v: number) => String(v));
  const fy = props.yFmt ?? ((v: number) => String(v));
  const ordered = [...props.points].sort((a, b) => (a.color === "muted" ? -1 : 1) - (b.color === "muted" ? -1 : 1));
  return (
    <div style={{ position: "relative" }}>
      <svg className="chart" viewBox={`0 0 ${W} ${H}`} role="img" aria-label={`${props.yLabel} by ${props.xLabel}`}>
        <g className="grid">
          {yt.map((v) => <line key={`y${v}`} x1={m.l} x2={W - m.r} y1={sy(v)} y2={sy(v)} />)}
          {xt.map((v) => <line key={`x${v}`} y1={m.t} y2={H - m.b} x1={sx(v)} x2={sx(v)} />)}
        </g>
        {props.slopes?.map((sl) => {
          const xStart = Math.max(0, x0);
          const xEnd = Math.min(x1, sl.slope > 0 ? y1 / sl.slope : x1);
          const xl = xStart + 0.7 * (xEnd - xStart);
          return (
            <g key={sl.label}>
              <line x1={sx(xStart)} y1={sy(sl.slope * xStart)} x2={sx(xEnd)} y2={sy(sl.slope * xEnd)}
                stroke="var(--line)" strokeWidth={1.2} />
              <text x={sx(xl) + 6} y={sy(sl.slope * xl) + 14} className="lbl-muted halo">{sl.label}</text>
            </g>
          );
        })}
        {props.zeroY && y0 < 0 && <line className="zero" x1={m.l} x2={W - m.r} y1={sy(0)} y2={sy(0)} />}
        <line className="baseline" x1={m.l} x2={W - m.r} y1={H - m.b} y2={H - m.b} />
        {xt.map((v) => <text key={`xt${v}`} x={sx(v)} y={H - m.b + 18} textAnchor="middle">{fx(v)}</text>)}
        {yt.map((v) => <text key={`yt${v}`} x={m.l - 8} y={sy(v) + 4} textAnchor="end">{fy(v)}</text>)}
        <text className="axis-label" x={(m.l + W - m.r) / 2} y={H - 8} textAnchor="middle">{props.xLabel}</text>
        <text className="axis-label" transform={`translate(14 ${(m.t + H - m.b) / 2}) rotate(-90)`} textAnchor="middle">{props.yLabel}</text>
        {ordered.map((p) => {
          const r = p.size ?? (p.color === "muted" || !p.color ? 5 : 7);
          const cx = sx(p.x), cy = sy(p.y);
          return (
            <g key={p.id} style={{ cursor: p.href ? "pointer" : "default" }}
              onMouseMove={(e) => tip.show(e, p.tip)} onMouseLeave={tip.hide}
              onClick={() => p.href && nav(p.href)}>
              <circle cx={cx} cy={cy} r={Math.max(r + 8, 13)} fill="transparent" />
              <circle cx={cx} cy={cy} r={r} fill={COLORS[p.color ?? "muted"]} stroke="var(--bg-elev)" strokeWidth={2} />
            </g>
          );
        })}
        {placeLabels(props.points, sx, sy, W, H, m).map((l) => (
          <text key={`l-${l.id}`} x={l.x} y={l.y} textAnchor={l.anchor} className={`${l.strong ? "lbl" : "lbl-muted"} halo`}
            style={{ pointerEvents: "none" }}>{l.text}</text>
        ))}
      </svg>
      {tip.el}
    </div>
  );
}


/** Greedy label placement: highlighted points first; each label tries right, left, above,
 *  below and is dropped if it would overlap another label or a point. */
function placeLabels(points: ScatterPoint[], sx: (v: number) => number, sy: (v: number) => number,
  W: number, H: number, m: { l: number; r: number; t: number; b: number }) {
  type Box = { x0: number; y0: number; x1: number; y1: number };
  const boxes: Box[] = [];
  const dots: Box[] = points.map((p) => ({ x0: sx(p.x) - 6, y0: sy(p.y) - 6, x1: sx(p.x) + 6, y1: sy(p.y) + 6 }));
  const hit = (b: Box, list: Box[]) => list.some((o) => b.x0 < o.x1 && b.x1 > o.x0 && b.y0 < o.y1 && b.y1 > o.y0);
  const want = points.filter((p) => p.showLabel && p.label)
    .sort((a, b) => Number(b.color !== "muted" && !!b.color) - Number(a.color !== "muted" && !!a.color));
  const out: { id: string; x: number; y: number; anchor: "start" | "end" | "middle"; text: string; strong: boolean }[] = [];
  for (const p of want) {
    const strong = !!p.color && p.color !== "muted";
    const w = (p.label!.length) * (strong ? 7 : 6.2), h = 13;
    const cx = sx(p.x), cy = sy(p.y);
    const opts: { x: number; y: number; anchor: "start" | "end" | "middle"; box: Box }[] = [
      { x: cx + 10, y: cy + 4, anchor: "start", box: { x0: cx + 9, y0: cy - 8, x1: cx + 11 + w, y1: cy + 5 } },
      { x: cx - 10, y: cy + 4, anchor: "end", box: { x0: cx - 11 - w, y0: cy - 8, x1: cx - 9, y1: cy + 5 } },
      { x: cx, y: cy - 11, anchor: "middle", box: { x0: cx - w / 2, y0: cy - 11 - h, x1: cx + w / 2, y1: cy - 9 } },
      { x: cx, y: cy + 20, anchor: "middle", box: { x0: cx - w / 2, y0: cy + 9, x1: cx + w / 2, y1: cy + 9 + h } },
    ];
    const own = dots[points.indexOf(p)];
    const others = dots.filter((d) => d !== own);
    const ok = opts.find((o) => o.box.x0 >= m.l && o.box.x1 <= W - m.r + 4 && o.box.y0 >= 0 && o.box.y1 <= H - m.b
      && !hit(o.box, boxes) && !hit(o.box, others));
    if (ok) {
      boxes.push(ok.box);
      out.push({ id: p.id, x: ok.x, y: ok.y, anchor: ok.anchor, text: p.label!, strong });
    }
  }
  return out;
}

/* --------------------------------------------------------------------------------------
   Dumbbell: expected vs realized per row
-------------------------------------------------------------------------------------- */
export function Dumbbell(props: {
  rows: { id: string; label: string; a: number; b: number; highlight?: boolean; tip: ReactNode; href?: string }[];
  xLabel: string; aLabel: string; bLabel: string; fmt?: (v: number) => string;
}) {
  const nav = useKeepNavigate();
  const tip = useTip();
  const rows = useMemo(() => [...props.rows].sort((p, q) => q.b - p.b), [props.rows]);
  const W = 760, rowH = 24, m = { l: 230, r: 20, t: 10, b: 42 };
  const H = m.t + m.b + rows.length * rowH;
  const vals = rows.flatMap((r) => [r.a, r.b]);
  const x0 = Math.min(0, ...vals) * 1.05, x1 = Math.max(0, ...vals) * 1.05 || 1;
  const sx = (v: number) => m.l + ((v - x0) / (x1 - x0)) * (W - m.l - m.r);
  const xt = niceTicks(x0, x1, 6);
  const f = props.fmt ?? ((v: number) => String(Math.round(v)));
  return (
    <div>
      <div className="legend" style={{ marginBottom: 8 }}>
        <span><i style={{ background: "transparent", border: "2px solid var(--muted)" }} />{props.aLabel}</span>
        <span><i style={{ background: "var(--muted)" }} />{props.bLabel}</span>
        <span><i style={{ background: "var(--accent)" }} />highlighted</span>
      </div>
      <svg className="chart" viewBox={`0 0 ${W} ${H}`} role="img" aria-label={props.xLabel}>
        <g className="grid">{xt.map((v) => <line key={v} x1={sx(v)} x2={sx(v)} y1={m.t} y2={H - m.b} />)}</g>
        <line className="zero" x1={sx(0)} x2={sx(0)} y1={m.t} y2={H - m.b} />
        {xt.map((v) => <text key={`t${v}`} x={sx(v)} y={H - m.b + 16} textAnchor="middle">{f(v)}</text>)}
        <text className="axis-label" x={(m.l + W - m.r) / 2} y={H - 6} textAnchor="middle">{props.xLabel}</text>
        {rows.map((r, i) => {
          const y = m.t + i * rowH + rowH / 2;
          const col = r.highlight ? "var(--accent)" : "var(--mark-muted)";
          return (
            <g key={r.id} style={{ cursor: r.href ? "pointer" : "default" }}
              onMouseMove={(e) => tip.show(e, r.tip)} onMouseLeave={tip.hide} onClick={() => r.href && nav(r.href)}>
              <rect x={0} y={y - rowH / 2} width={W} height={rowH} fill="transparent" />
              <text x={m.l - 10} y={y + 4} textAnchor="end" className={r.highlight ? "lbl" : undefined} style={{ fontSize: 11.5 }}>{r.label}</text>
              <line x1={sx(r.a)} x2={sx(r.b)} y1={y} y2={y} stroke={col} strokeWidth={2} strokeLinecap="round" />
              <circle cx={sx(r.a)} cy={y} r={4.5} fill="var(--bg-elev)" stroke={r.highlight ? "var(--accent)" : "var(--muted)"} strokeWidth={1.8} />
              <circle cx={sx(r.b)} cy={y} r={5} fill={r.highlight ? "var(--accent)" : "var(--muted)"} stroke="var(--bg-elev)" strokeWidth={1.5} />
            </g>
          );
        })}
      </svg>
      {tip.el}
    </div>
  );
}

/* --------------------------------------------------------------------------------------
   Diverging contribution bars with low–high whiskers (what each side gave / got)
-------------------------------------------------------------------------------------- */
export function ContributionBars(props: {
  rows: { label: string; sub?: string; central: number; low: number; high: number; tip?: ReactNode }[];
  fmt: (v: number) => string;
}) {
  const tip = useTip();
  const vals = props.rows.flatMap((r) => [r.low, r.high, r.central, 0]);
  const lo = Math.min(...vals), hi = Math.max(...vals);
  const span = hi - lo || 1;
  const pos = (v: number) => ((v - lo) / span) * 100;
  return (
    <div>
      {props.rows.map((r) => {
        const z = pos(0), c = pos(r.central);
        const left = Math.min(z, c), width = Math.abs(c - z);
        const color = r.central >= 0 ? "var(--teal)" : "var(--accent)";
        return (
          <div key={r.label} className="bars-row" onMouseMove={(e) => r.tip && tip.show(e, r.tip)} onMouseLeave={tip.hide}>
            <div style={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }} title={r.label}>
              {r.label}{r.sub && <span className="faint xs"> · {r.sub}</span>}
            </div>
            <div style={{ position: "relative", height: 18 }}>
              <div style={{ position: "absolute", left: `${z}%`, top: -2, bottom: -2, width: 1, background: "var(--muted)" }} />
              <div style={{ position: "absolute", left: `${pos(Math.min(r.low, r.high))}%`, width: `${Math.abs(pos(r.high) - pos(r.low))}%`, top: 8, height: 2, background: "var(--line)" }} />
              <div style={{ position: "absolute", left: `${left}%`, width: `${Math.max(width, 0.4)}%`, top: 3, height: 12, background: color, borderRadius: r.central >= 0 ? "0 4px 4px 0" : "4px 0 0 4px" }} />
            </div>
            <div className="mono" style={{ textAlign: "right" }}>{props.fmt(r.central)}</div>
          </div>
        );
      })}
      {tip.el}
    </div>
  );
}

/* --------------------------------------------------------------------------------------
   Dot plot for sensitivity scenarios
-------------------------------------------------------------------------------------- */
export function DotPlot(props: { rows: { label: string; value: number; base?: boolean }[]; fmt: (v: number) => string; xLabel: string }) {
  const tip = useTip();
  const ref = useRef<SVGSVGElement>(null);
  const W = 560, rowH = 22, m = { l: 210, r: 24, t: 8, b: 40 };
  const H = m.t + m.b + props.rows.length * rowH;
  const vals = props.rows.map((r) => r.value);
  const lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
  const pad = (hi - lo) * 0.08 || 5;
  const x0 = lo - pad, x1 = hi + pad;
  const sx = (v: number) => m.l + ((v - x0) / (x1 - x0)) * (W - m.l - m.r);
  const xt = niceTicks(x0, x1, 5);
  return (
    <div>
      <svg ref={ref} className="chart" viewBox={`0 0 ${W} ${H}`} role="img" aria-label={props.xLabel}>
        <g className="grid">{xt.map((v) => <line key={v} x1={sx(v)} x2={sx(v)} y1={m.t} y2={H - m.b} />)}</g>
        <line className="zero" x1={sx(0)} x2={sx(0)} y1={m.t} y2={H - m.b} />
        {xt.map((v) => <text key={`t${v}`} x={sx(v)} y={H - m.b + 16} textAnchor="middle">{props.fmt(v)}</text>)}
        <text className="axis-label" x={(m.l + W - m.r) / 2} y={H - 6} textAnchor="middle">{props.xLabel}</text>
        {props.rows.map((r, i) => {
          const y = m.t + i * rowH + rowH / 2;
          return (
            <g key={r.label} onMouseMove={(e) => tip.show(e, <span><b>{r.label}</b><br />{props.fmt(r.value)}</span>)} onMouseLeave={tip.hide}>
              <rect x={0} y={y - rowH / 2} width={W} height={rowH} fill="transparent" />
              <text x={m.l - 10} y={y + 4} textAnchor="end" className={r.base ? "lbl" : undefined} style={{ fontSize: 11.5 }}>{r.label}</text>
              <circle cx={sx(r.value)} cy={y} r={r.base ? 6 : 4.5} fill={r.base ? "var(--accent)" : "var(--muted)"} stroke="var(--bg-elev)" strokeWidth={1.5} />
            </g>
          );
        })}
      </svg>
      {tip.el}
    </div>
  );
}
