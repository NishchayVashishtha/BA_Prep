// Empty-safe loaders for src/data/*.json (they may not exist yet).
import type { CurrModule, Plan, LinkItem } from './types';

function load<T>(mods: Record<string, unknown>, fallback: T): T {
  const k = Object.keys(mods)[0];
  if (!k) return fallback;
  const m = mods[k] as { default?: T };
  return (m?.default ?? (m as unknown as T)) ?? fallback;
}
const cur = import.meta.glob('../data/curriculum.json', { eager: true });
const pl = import.meta.glob('../data/plan.json', { eager: true });
const ln = import.meta.glob('../data/links.json', { eager: true });
const pr = import.meta.glob('../data/profile.json', { eager: true });

export const curriculum: { modules: CurrModule[] } = load(cur, { modules: [] });
export const plan: Plan = load(pl, { startDate: '2026-11-28', baseHours: 8, events: [], days: [] });
export const links: LinkItem[] = load(ln, []);
export const profile: Record<string, any> = load(pr, {});
