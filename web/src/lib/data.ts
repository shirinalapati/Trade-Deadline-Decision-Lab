import metaJson from "../data/meta.json";
import tradesJson from "../data/trades.json";
import assetsJson from "../data/assets.json";
import contextsJson from "../data/contexts.json";
import sidesJson from "../data/sides.json";
import sensitivityJson from "../data/sensitivity.json";
import analogsJson from "../data/analogs.json";
import clubsJson from "../data/clubs.json";
import historyJson from "../data/history.json";
import backtestJson from "../data/backtest.json";
import type {
  AnalogRow, Asset, Backtest, Club, Context, HistTrade, Meta, PySide, SensRow, Trade,
} from "./types";

export const meta = metaJson as unknown as Meta;
export const trades = tradesJson as unknown as Trade[];
export const assets = assetsJson as unknown as Asset[];
export const contexts = contextsJson as unknown as Context[];
export const pySides = sidesJson as unknown as PySide[];
export const sensitivity = sensitivityJson as unknown as SensRow[];
export const analogs = analogsJson as unknown as AnalogRow[];
export const clubs = clubsJson as unknown as Club[];
export const history = historyJson as unknown as HistTrade[];
export const backtest = backtestJson as unknown as Backtest;

export const dataset = { meta, trades, assets, contexts };

export const TEAM_NAMES: Record<string, string> = {
  ARI: "Diamondbacks", ATL: "Braves", BAL: "Orioles", BOS: "Red Sox", CHC: "Cubs",
  CWS: "White Sox", CIN: "Reds", CLE: "Guardians", COL: "Rockies", DET: "Tigers",
  HOU: "Astros", KC: "Royals", LAA: "Angels", LAD: "Dodgers", MIA: "Marlins",
  MIL: "Brewers", MIN: "Twins", NYM: "Mets", NYY: "Yankees", OAK: "Athletics",
  ATH: "Athletics", PHI: "Phillies", PIT: "Pirates", SD: "Padres", SF: "Giants",
  SEA: "Mariners", STL: "Cardinals", TB: "Rays", TEX: "Rangers", TOR: "Blue Jays",
  WSH: "Nationals",
};

export const teamName = (abbr: string) => TEAM_NAMES[abbr] ?? abbr;
export const tradeById = (id: string) => trades.find((t) => t.id === id);
export const historyById = (id: string) => history.find((h) => h.id === id);
export const contextFor = (trade: string, team: string) =>
  contexts.find((c) => c.trade === trade && c.team === team);

/** The two decisions the lab singles out (see the overview page for the reasoning). */
export const FEATURED = {
  favorable: { trade: "T01", team: "DET" },
  unfavorable: { trade: "T02", team: "BOS" },
};
