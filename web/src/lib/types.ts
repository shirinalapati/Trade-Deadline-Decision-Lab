export type Scen = "low" | "central" | "high";

export interface TierRow {
  tier: string;
  label: string;
  hit_low: number; hit_central: number; hit_high: number;
  pit_low: number; pit_central: number; pit_high: number;
  source_notes: string;
}

export interface Meta {
  generated: string;
  deadline: string;
  exAnteCutoff: string;
  dollarsPerWar: Record<string, number>;
  tierDpwBasis: number;
  minSalary: Record<string, number>;
  arb: { firstBase: number; perWar: number; minRaise: number; maxRaise: number };
  discountRate: number;
  berthValue: { low: number; central: number; high: number };
  rateBand: number;
  gamesPerSeason: number;
  tiers: TierRow[];
}

export interface Source { url: string; title: string; published: string | null; author?: string }

export interface Trade {
  id: string;
  date: string;
  dateOfficial: string;
  acquirer: string;
  provider: string;
  headline: string;
  type: string;
  acquirerRole: string;
  providerRole: string;
  notes: string | null;
  qo: { low: number; central: number; high: number; note: string | null };
  sources: Source[];
}

export interface Projection {
  role: "H" | "SP" | "RP";
  age: number;
  rateFull: number;
  availability: number;
  warPerSeason: number;
  seasons: Record<string, Record<string, number>>;
}

export interface Asset {
  trade: string;
  player: string;
  id: number | null;
  from: string;
  to: string;
  kind: "mlb" | "prospect" | "fixed" | "cash";
  pos: string;
  isPitcher: boolean;
  value: { low: number; central: number; high: number };
  notes: string | null;
  injury: string | null;
  ilAtTrade: boolean;
  tier?: string;
  top100?: number | null;
  orgRankOld?: number | null;
  orgRankNew?: number | null;
  rankSource?: string | null;
  fixed?: number | null;
  proj?: Projection | null;
  path?: Record<string, number>;
  gamesLeft?: number;
  gamesMissed?: number;
  salary?: number;
  salaryShare?: number;
  controlThrough?: number;
  futureSalaries?: Record<string, number>;
  futureStatus?: Record<string, string>;
  contractSource?: string | null;
  preTradeLine?: Record<string, number | string | null>;
  statcast?: Record<string, number | null>;
  rosWar?: number;
  totalWar?: number;
  retro?: { war: number; surplus: number };
}

export interface OddsZips {
  div_after: number; div_before: number; playoff_after: number; playoff_before: number;
  playoff_change: number; ws_after: number; ws_before: number; ws_change: number;
}

export interface OddsFG {
  record_aug1_run: string; playoff_pct_aug1: number; div_pct_aug1: number;
  record_aug2_run: string; playoff_pct_aug2: number; div_pct_aug2: number; ws_pct_aug2: number;
}

export interface Context {
  trade: string;
  team: string;
  role: string;
  W: number;
  L: number;
  pPlayoffs: number;
  pDivision: number;
  leverage: number;
  leverageZips: number | null;
  zips: OddsZips | null;
  fangraphs: OddsFG | null;
  fangraphsUsed: { date: string; playoff: number } | null;
  outcome: { madePlayoffs: boolean; margin: number; finalW: number; finalL: number } | null;
}

export interface PySide {
  trade_id: string; team: string; role: string;
  market_net: number; market_fav: number; market_unfav: number;
  context_net: number; context_fav: number; context_unfav: number;
  breakeven_berth_value: number | null; dP_playoffs: number;
  ros_war_in: number; ros_war_out: number; surplus_in: number; surplus_out: number;
  qo_forgone: number; verdict: string;
}

export interface SensRow { scenario: string; trade_id: string; team: string; role: string; market_net: number; context_net: number }

export interface AnalogRow {
  target: string; analog: string; distance: number; pos_target: string; pos_analog: string;
  largest_gap: string; share_in_top_k: number; analog_headline: string; analog_buyer: string;
  analog_seller: string; analog_buyer_exante: number; analog_buyer_expost: number;
  analog_seller_expost: number; analog_buyer_made_playoffs: boolean;
}

export interface Club {
  team: string; name: string; trades: string[]; roles: string[]; contextNet: number;
  marketNet: number; rosWarChange: number; zips: OddsZips | null; fangraphs: OddsFG | null;
}

export interface HistSide {
  team: string; role: string; p_playoffs: number; market_net: number; context_net: number;
  real_net: number; real_war_in: number; real_war_out: number; made_playoffs: boolean;
}

export interface HistAsset {
  player: string; from: string; to: string; kind: string; tier: string | null;
  top100: number | null; orgRank: number | null; assumed: number | null;
  realWar: number | null; realSurplus: number | null; talentWar: number | null;
}

export interface HistTrade {
  id: string; date: string; acquirer: string; provider: string; headline: string; type: string;
  categories: string; notes: string | null; sides: HistSide[]; assets: HistAsset[];
}

export interface Backtest {
  summary: {
    buyers_market: { n: number; spearman: number; p_value: number; rho_90ci_low: number; rho_90ci_high: number; sign_agreement: number };
    buyers_context: { n: number; spearman: number; rho_90ci_low: number; rho_90ci_high: number; sign_agreement: number };
    sellers_market: { n: number; spearman: number; rho_90ci_low: number; rho_90ci_high: number; sign_agreement: number };
    naive_sign_agreement_buyers_always_lose: number;
    mean_exante_buyers: number; mean_expost_buyers: number;
    mean_exante_sellers: number; mean_expost_sellers: number;
    loo_spearman_min: number; loo_spearman_max: number;
  };
  loo: { left_out: string; spearman: number }[];
  calibration: {
    tier: string; n_prospects: number; n_trades: number; mean_assumed: number; mean_realized: number;
    median_realized: number; share_positive: number; realized_to_assumed: number;
    loo_ratio_min: number; loo_ratio_max: number; mean_horizon_yrs: number;
  }[];
}
