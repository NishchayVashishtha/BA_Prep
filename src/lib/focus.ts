/** Current task for focus mode: first unchecked block of today's (nearest) plan day; carried unfinished P0 first. */
import { ymd } from './sm2';
export interface FBlock { id: string; title: string; p: string | null; kind: string; min: number; href: string | null }
export interface FData { days: { date: string; day: number; blocks: FBlock[] }[] }
export function currentTask(d: FData, done: Record<string, number>, today = ymd()): FBlock | null {
  if (!d.days?.length) return null;
  const idx = d.days.findIndex((x) => x.date === today);
  const di = idx >= 0 ? idx : today < d.days[0].date ? 0 : d.days.length - 1;
  const skip = new Set(['fixed', 'test']);
  const carried = d.days.slice(0, di).flatMap((x) => x.blocks).filter((b) => b.p === 'P0' && !skip.has(b.kind) && !done[b.id]);
  return carried[0] ?? d.days[di].blocks.find((b) => !done[b.id]) ?? null;
}
