import type { PQuestion } from './types';

export function parseNum(s: string): number | null {
  const t = s.replace(/[,₹%\s]/g, '').replace(/^x/i, '');
  if (t === '' || !/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(t)) return null;
  return Number(t);
}
export function tolFor(q: Pick<PQuestion, 'answer' | 'tolerance'>): number {
  if (q.tolerance !== undefined) return q.tolerance;
  return Math.max(0.01, 0.005 * Math.abs(Number(q.answer)));
}
export function gradeNumeric(q: PQuestion, input: string): boolean {
  const v = parseNum(input); if (v === null) return false;
  return Math.abs(v - Number(q.answer)) <= tolFor(q) + 1e-9;
}
export function gradeMcq(q: PQuestion, idx: number | null): boolean { return idx !== null && idx === q.correctIndex; }
export const answerable = (q: PQuestion) => q.type === 'mcq' || q.type === 'numeric';
export const fmtTime = (secs: number) => {
  const s = Math.max(0, Math.round(secs)); const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60); const r = s % 60;
  return (h ? h + ':' + String(m).padStart(2, '0') : String(m)) + ':' + String(r).padStart(2, '0');
};
