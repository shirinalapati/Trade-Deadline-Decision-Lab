import { createContext, useContext, useMemo, type ReactNode } from "react";
import { useSearchParams } from "react-router-dom";
import { dataset, meta } from "./data";
import { defaultAssumptions, evaluateAll, type Assumptions } from "./model";

type Ctx = {
  a: Assumptions;
  set: (patch: Partial<Assumptions>) => void;
  reset: () => void;
  isDefault: boolean;
  result: ReturnType<typeof evaluateAll>;
};

const AssumptionCtx = createContext<Ctx | null>(null);
const DEF = defaultAssumptions(meta);

const KEYS: Record<keyof Assumptions, string> = {
  prospectMult: "pm", dpwMult: "dw", discount: "dr", berth: "bv", projMult: "pj", zipsLeverage: "zl",
};

function fromParams(p: URLSearchParams): Assumptions {
  const g = (k: keyof Assumptions) => p.get(KEYS[k]);
  const n = (k: keyof Assumptions, def: number) => {
    const v = g(k);
    const x = v === null ? NaN : Number(v);
    return Number.isFinite(x) ? x : def;
  };
  return {
    prospectMult: n("prospectMult", DEF.prospectMult),
    dpwMult: n("dpwMult", DEF.dpwMult),
    discount: n("discount", DEF.discount),
    berth: n("berth", DEF.berth),
    projMult: n("projMult", DEF.projMult),
    zipsLeverage: g("zipsLeverage") === "1",
  };
}

/** Assumptions live in the URL so any configuration can be shared as a link. */
export function AssumptionProvider({ children }: { children: ReactNode }) {
  const [params, setParams] = useSearchParams();
  const a = useMemo(() => fromParams(params), [params]);
  const result = useMemo(() => evaluateAll(dataset, a), [a]);
  const isDefault = (Object.keys(DEF) as (keyof Assumptions)[]).every((k) => a[k] === DEF[k]);
  const set = (patch: Partial<Assumptions>) => {
    const next = { ...a, ...patch };
    const p = new URLSearchParams(params);
    (Object.keys(KEYS) as (keyof Assumptions)[]).forEach((k) => {
      const v = next[k];
      const isDef = v === DEF[k];
      if (isDef) p.delete(KEYS[k]);
      else p.set(KEYS[k], typeof v === "boolean" ? (v ? "1" : "0") : String(v));
    });
    setParams(p, { replace: true });
  };
  const reset = () => {
    const p = new URLSearchParams(params);
    Object.values(KEYS).forEach((k) => p.delete(k));
    setParams(p, { replace: true });
  };
  return (
    <AssumptionCtx.Provider value={{ a, set, reset, isDefault, result }}>{children}</AssumptionCtx.Provider>
  );
}

export function useAssumptions() {
  const c = useContext(AssumptionCtx);
  if (!c) throw new Error("useAssumptions outside provider");
  return c;
}

export const DEFAULTS = DEF;
