import type { ReactNode } from "react";
import type { Verdict } from "../lib/model";

export function VerdictBadge({ v, compact = false }: { v: Verdict | string; compact?: boolean }) {
  const map: Record<string, { cls: string; icon: string; text: string }> = {
    "robustly favorable": { cls: "good", icon: "▲", text: "robustly favorable" },
    "favorable (assumption-sensitive)": { cls: "soft-good", icon: "△", text: "favorable, assumption-sensitive" },
    "roughly neutral": { cls: "neutral", icon: "●", text: "roughly neutral" },
    "unfavorable (assumption-sensitive)": { cls: "soft-bad", icon: "▽", text: "unfavorable, assumption-sensitive" },
    "robustly unfavorable": { cls: "bad", icon: "▼", text: "robustly unfavorable" },
  };
  const m = map[v] ?? map["roughly neutral"];
  return (
    <span className={`badge ${m.cls}`} title={m.text}>
      <span aria-hidden>{m.icon}</span>
      {compact ? m.text.split(",")[0] : m.text}
    </span>
  );
}

export function Stat({ label, value, sub }: { label: ReactNode; value: ReactNode; sub?: ReactNode }) {
  return (
    <div className="stat">
      <div className="label">{label}</div>
      <div className="value">{value}</div>
      {sub && <div className="sub">{sub}</div>}
    </div>
  );
}

export function Slider(props: {
  label: string; value: number; min: number; max: number; step: number;
  display: string; help?: string; onChange: (v: number) => void;
}) {
  const id = `s-${props.label.replace(/\W+/g, "-").toLowerCase()}`;
  return (
    <div className="control">
      <div className="head">
        <label htmlFor={id}>{props.label}</label>
        <span className="val">{props.display}</span>
      </div>
      <input id={id} type="range" min={props.min} max={props.max} step={props.step} value={props.value}
        onChange={(e) => props.onChange(Number(e.target.value))} />
      {props.help && <div className="help">{props.help}</div>}
    </div>
  );
}

export function Section({ kicker, title, children, aside }: { kicker?: string; title: ReactNode; children?: ReactNode; aside?: ReactNode }) {
  return (
    <section className="section">
      <div className="spread" style={{ marginBottom: 14 }}>
        <div>
          {kicker && <div className="kicker" style={{ marginBottom: 6 }}>{kicker}</div>}
          <h2>{title}</h2>
        </div>
        {aside}
      </div>
      {children}
    </section>
  );
}

export function ExtLink({ href, children }: { href: string; children: ReactNode }) {
  return (
    <a className="pill-link" href={href} target="_blank" rel="noreferrer">
      {children} ↗
    </a>
  );
}
