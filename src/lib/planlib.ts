import type { Plan, PlanDay, PlanBlock, PQuestion } from './types';
import { ymd } from './sm2';
import { url } from './base';

export function pickDay(plan: Plan, today = ymd()): PlanDay | null {
  if (!plan.days.length) return null;
  const hit = plan.days.find((d) => d.date === today);
  if (hit) return hit;
  return today < plan.days[0].date ? plan.days[0] : plan.days[plan.days.length - 1];
}
const toMin = (hhmm: string) => { const [h, m] = hhmm.split(':').map(Number); return h * 60 + (m || 0); };
const toHHMM = (n: number) => `${String(Math.floor(n / 60) % 24).padStart(2, '0')}:${String(n % 60).padStart(2, '0')}`;
const FIXED = new Set(['fixed', 'test', 'event', 'break']);

export type LBlock = PlanBlock & { startAt: string; mins: number };
/** Rescale non-fixed blocks to the hours setting; recompute start times when rescaled. */
export function layoutDay(day: PlanDay, hours: number, base: number): LBlock[] {
  const f = hours / (base || 8);
  if (!day.blocks.length) return [];
  let cursor = toMin(day.blocks[0].start);
  return day.blocks.map((b) => {
    const mins = FIXED.has(b.kind) || f === 1 ? b.minutes : Math.max(5, Math.round((b.minutes * f) / 5) * 5);
    if (f === 1) return { ...b, startAt: b.start, mins };
    const start = b.kind === 'event' ? toMin(b.start) : cursor;
    cursor = start + mins;
    return { ...b, startAt: toHHMM(start), mins };
  });
}
const EXTRA_ROUTES: Record<string, string> = {
  'm12-mock-interview-1': 'interviews/mi-technical/',
  'm12-mock-interview-2': 'interviews/mi-case-finance/',
  'm12-mock-interview-3': 'interviews/mi-hr-fit/',
  'm12-cheatsheet-finance-formulas': 'cheatsheets/finance-formulas/',
  'm12-cheatsheet-valuation': 'cheatsheets/valuation/',
  'm12-cheatsheet-excel': 'cheatsheets/excel/',
  'm12-cheatsheet-sql': 'cheatsheets/sql/',
  'm12-cheatsheet-dax': 'cheatsheets/dax/',
  'm12-cheatsheet-frameworks': 'cheatsheets/frameworks/',
  'm12-cheatsheet-aptitude': 'cheatsheets/aptitude-formulas/',
  'm12-cheatsheet-mental-math': 'cheatsheets/mental-math/',
  'm5-cheatsheet-aptitude-formulas': 'cheatsheets/aptitude-formulas/',
  'm5-cheatsheet-mental-math': 'cheatsheets/mental-math/',
};

export function refHref(ref: string | undefined, readyIds: string[], mockIds: string[], caseIds: string[] = []): string | null {
  if (!ref) return null;
  if (mockIds.includes(ref)) return url(`mock/${ref}/`);
  if (readyIds.includes(ref)) return url(`learn/${ref}/`);
  if (caseIds.includes(ref)) return url(`cases/${ref}/`);
  if (EXTRA_ROUTES[ref]) return url(EXTRA_ROUTES[ref]);
  return null;
}

export function blockHref(b: PlanBlock, readyIds: string[], mockIds: string[], caseIds: string[] = []): string | null {
  return refHref(b.ref, readyIds, mockIds, caseIds);
}
/** Quiz drawn from the day's lessons, trimmed to the time budget (deterministic order by day). */
export function eodQuestions(bank: PQuestion[], day: PlanDay): PQuestion[] {
  const t = day.eodTest; if (!t) return [];
  const pool = bank.filter((q) => t.lessons.includes(q.lesson) && q.set === 'quiz' && (q.type === 'mcq' || q.type === 'numeric'));
  // interleave lessons so each is represented
  const by = t.lessons.map((l) => pool.filter((q) => q.lesson === l));
  const mixed: PQuestion[] = [];
  for (let i = 0; mixed.length < pool.length; i++) for (const arr of by) if (arr[i]) mixed.push(arr[i]);
  const out: PQuestion[] = []; let secs = 0;
  for (const q of mixed) { if (secs + q.estimatedSeconds > t.minutes * 60 && out.length) break; out.push(q); secs += q.estimatedSeconds; }
  return out;
}
export const dayDone = (day: PlanDay, planDone: Record<string, number>) => {
  const bl = day.blocks.filter((b) => b.kind !== 'break' && b.kind !== 'event');
  return { done: bl.filter((b) => planDone[b.id]).length, total: bl.length };
};

// ---------------- re-planner (master_prompt §3) ----------------
export type RBlock = LBlock & { carriedFrom?: number };
export interface Replan { blocks: RBlock[]; carried: RBlock[]; dropped: RBlock[]; budget: number; used: number; overflow: number; active: boolean }
const DROPPABLE = new Set(['lesson', 'practice', 'mock', 'review']);
const counts = (b: PlanBlock) => b.kind !== 'event' && b.kind !== 'break';

/**
 * For the active day: unfinished P0 study blocks from earlier days carry over (never dropped);
 * if the day then exceeds the hours budget, P2 blocks are dropped first (latest first), then P1.
 * Other days are just rescaled by the hours setting.
 */
export function replanDay(plan: Plan, day: PlanDay, hours: number, done: Record<string, number>, activeDate: string, baseline?: string): Replan {
  const base = layoutDay(day, hours, plan.baseHours) as RBlock[];
  const budget = hours * 60;
  const open = (b: RBlock) => counts(b) && !done[b.id];
  const empty: Replan = { blocks: base, carried: [], dropped: [], budget, used: base.filter(open).reduce((a, b) => a + b.mins, 0), overflow: 0, active: false };
  if (day.date !== activeDate) return empty;
  const f = hours / (plan.baseHours || 8);
  const carried: RBlock[] = plan.days.filter((d) => d.date < day.date && (!baseline || d.date >= baseline))
    .flatMap((d) => d.blocks.filter((b) => b.priority === 'P0' && DROPPABLE.has(b.kind) && !done[b.id])
      .map((b) => ({ ...b, mins: Math.max(5, Math.round((b.minutes * f) / 5) * 5), startAt: b.start, carriedFrom: d.day } as RBlock)));
  let used = [...carried, ...base].filter(open).reduce((a, b) => a + b.mins, 0);
  const dropped: RBlock[] = [];
  for (const pr of ['P2', 'P1']) {
    for (const b of [...base].reverse()) {
      if (used <= budget) break;
      if (b.priority === pr && DROPPABLE.has(b.kind) && !done[b.id] && !dropped.includes(b)) { dropped.push(b); used -= b.mins; }
    }
  }
  if (!carried.length && !dropped.length) return { ...empty, active: true };
  const keep = base.filter((b) => !dropped.includes(b));
  const all = [...carried, ...keep];
  let cursor = toMin(day.blocks[0]?.start ?? '08:00');
  const blocks = all.map((b) => {
    const start = b.kind === 'event' ? toMin(b.start) : cursor;
    cursor = start + b.mins; return { ...b, startAt: toHHMM(start) };
  });
  return { blocks, carried, dropped, budget, used, overflow: Math.max(0, used - budget), active: true };
}
