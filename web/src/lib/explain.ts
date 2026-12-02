import type { SideValue } from "./model";
import { teamName } from "./data";
import { money, moneyPlain, num } from "./format";

/** Plain-English reasoning for one club's side of a trade, generated from its numbers. */
export function explainSide(s: SideValue, berth: number): string[] {
  const out: string[] = [];
  const club = `the ${teamName(s.team)}`;
  const Club = `The ${teamName(s.team)}`;
  const dRos = s.rosIn - s.rosOut;
  const lev = s.leverage * 100;
  const odds = `${Math.round(s.pPlayoffs * 100)}% simulated playoff odds`;
  if (Math.abs(dRos) >= 0.05) {
    const verb = dRos > 0 ? "add" : "give up";
    out.push(
      `${Club} ${verb} about ${num(Math.abs(dRos), 1)} rest-of-season WAR. At ${odds}, one win was worth ${num(lev, 1)} points of playoff probability, so the trade moves their odds by roughly ${num(Math.abs(s.dP) * 100, 1)} points.`,
    );
  } else {
    out.push(`${Club} barely change their 2026 roster strength (${num(dRos, 2)} rest-of-season WAR), so playoff odds are not the point of this deal for them.`);
  }
  const lt = s.nonRos;
  if (lt >= 0) {
    out.push(`Beyond 2026 (prospects, future seasons, salary saved or added), ${club} come out ${money(lt, 1)} ahead.`);
  } else {
    out.push(`Beyond 2026 (prospects, future seasons, salary), ${club} give up ${moneyPlain(-lt, 1)} of surplus value.`);
    if (dRos > 0.05) out.push(`That is about ${moneyPlain(-lt / dRos, 0)} of long-term value per rest-of-season win added.`);
  }
  if (s.breakeven !== null && Number.isFinite(s.breakeven)) {
    if (s.breakeven > 0) {
      out.push(
        dRos > 0
          ? `The deal breaks even only if a postseason berth is worth at least ${moneyPlain(s.breakeven, 0)} to ${club}; the lab's central assumption is ${moneyPlain(berth, 0)}.`
          : `Standing pat would have been better only if a postseason berth were worth more than ${moneyPlain(s.breakeven, 0)} to ${club}; the lab's central assumption is ${moneyPlain(berth, 0)}.`,
      );
    } else {
      out.push(`No positive berth value reverses this: the long-term and 2026 effects point the same way.`);
    }
  }
  if (s.qo > 0) out.push(`Trading a pending free agent also forfeits the qualifying-offer alternative (valued at ${moneyPlain(s.qo, 1)} here).`);
  return out;
}
