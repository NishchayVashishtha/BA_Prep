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
export function blockHref(b: PlanBlock, readyIds: string[], mockIds: string[]): string | null {
  if (!b.ref) return null;
  if (mockIds.includes(b.ref)) return url(`mock/${b.ref}/`);
  if (readyIds.includes(b.ref)) return url(`learn/${b.ref}/`);
  return null;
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
