// Single localStorage namespace, versioned. Safe on SSR / private mode.
import { ymd, addDays, type CardState } from './sm2';

export const KEY = 'psl:v1';

export interface Attempt { n: number; correct: number; lastCorrect: boolean; lastTs: number; topic: string; module: string; lesson: string; skipped?: boolean }
export interface QuizItem { qid: string; correct: boolean; skipped: boolean; secs: number; topic: string; module: string; given?: string }
export interface QuizResult { id: string; ts: number; kind: 'quiz' | 'eod' | 'mock' | 'practice'; ref: string; title: string; total: number; correct: number; seconds: number; limit: number; items: QuizItem[] }
export interface EodEntry { date: string; learned: string; formulas: string; fix: string; ts: number }
export interface Settings { hours: 6 | 8 | 10; theme: 'light' | 'dark' | 'system' }
export interface ErrorEntry { note: string; ts: number; cleared?: boolean; reason: 'wrong' | 'skipped'; retests: number }
export interface Store {
  v: 1;
  lessonsDone: Record<string, number>;
  done: Record<string, number>;                 // practice questions marked done
  attempts: Record<string, Attempt>;
  errors: Record<string, ErrorEntry>;
  quizzes: QuizResult[];
  cards: Record<string, CardState>;
  cardsSeen: Record<string, number>;            // date -> count of cards reviewed
  plan: Record<string, number>;                 // blockId -> timestamp
  minutes: Record<string, number>;              // date -> minutes studied
  eod: EodEntry[];
  revDone: Record<string, number>;
  settings: Settings;
  profile: Record<string, any>;
  /** Generic namespaced extension area for other modules (see getExt/setExt). */
  ext: Record<string, any>;
}

export const emptyStore = (): Store => ({
  v: 1, lessonsDone: {}, done: {}, attempts: {}, errors: {}, quizzes: [], cards: {}, cardsSeen: {},
  plan: {}, minutes: {}, eod: [], revDone: {}, settings: { hours: 8, theme: 'system' }, profile: {}, ext: {},
});

let cache: Store | null = null;
const listeners = new Set<() => void>();
const hasLS = () => { try { return typeof localStorage !== 'undefined'; } catch { return false; } };

export function load(): Store {
  if (cache) return cache;
  let s = emptyStore();
  if (hasLS()) {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) { const p = JSON.parse(raw); if (p && p.v === 1) s = { ...s, ...p, settings: { ...s.settings, ...(p.settings || {}) } }; }
    } catch { /* corrupted -> start fresh */ }
  }
  cache = s;
  return s;
}
export function snapshot(): Store { return load(); }

function persist() {
  if (hasLS()) { try { localStorage.setItem(KEY, JSON.stringify(cache)); } catch { /* quota */ } }
}
function emit() { listeners.forEach((l) => l()); }

/** Immutable-ish update: mutate a draft clone then persist and notify. */
export function update(fn: (s: Store) => void) {
  const cur = load();
  const next: Store = { ...cur };
  // shallow-copy the maps/arrays we might touch so React sees new refs
  for (const k of ['lessonsDone', 'done', 'attempts', 'errors', 'cards', 'cardsSeen', 'plan', 'minutes', 'profile', 'settings', 'revDone', 'ext'] as const) {
    (next as any)[k] = { ...(cur as any)[k] };
  }
  next.quizzes = [...cur.quizzes]; next.eod = [...cur.eod];
  fn(next);
  cache = next; persist(); emit();
}
export function subscribe(l: () => void) {
  listeners.add(l);
  const onStorage = (e: StorageEvent) => { if (e.key === KEY) { cache = null; emit(); } };
  if (typeof window !== 'undefined') window.addEventListener('storage', onStorage);
  return () => { listeners.delete(l); if (typeof window !== 'undefined') window.removeEventListener('storage', onStorage); };
}

// ---- actions ----
export const toggleLesson = (id: string, on?: boolean) => update((s) => {
  const want = on ?? !s.lessonsDone[id];
  if (want) { s.lessonsDone[id] = Date.now(); touchDay(s, 0); } else delete s.lessonsDone[id];
});
export const togglePlan = (blockId: string, on?: boolean) => update((s) => {
  const want = on ?? !s.plan[blockId];
  if (want) s.plan[blockId] = Date.now(); else delete s.plan[blockId];
});
export const setPracticeDone = (qid: string, on: boolean) => update((s) => { if (on) s.done[qid] = Date.now(); else delete s.done[qid]; });

export function recordAttempt(q: { id: string; topic: string; module: string; lesson: string }, correct: boolean, skipped = false) {
  update((s) => {
    const a = s.attempts[q.id] ?? { n: 0, correct: 0, lastCorrect: false, lastTs: 0, topic: q.topic, module: q.module, lesson: q.lesson };
    a.n += 1; if (correct) a.correct += 1; a.lastCorrect = correct; a.lastTs = Date.now(); a.skipped = skipped;
    s.attempts[q.id] = a;
    if (!correct) {
      const prev = s.errors[q.id];
      s.errors[q.id] = { note: prev?.note ?? '', ts: Date.now(), reason: skipped ? 'skipped' : 'wrong', retests: prev?.retests ?? 0 };
    } else if (s.errors[q.id]) {
      s.errors[q.id] = { ...s.errors[q.id], retests: s.errors[q.id].retests + 1, cleared: true };
    }
  });
}
export const setErrorNote = (qid: string, note: string) => update((s) => {
  if (s.errors[qid]) s.errors[qid] = { ...s.errors[qid], note };
});
export const removeError = (qid: string) => update((s) => { delete s.errors[qid]; });

export function saveQuiz(r: QuizResult) {
  update((s) => {
    s.quizzes.push(r);
    for (const it of r.items) {
      const a = s.attempts[it.qid] ?? { n: 0, correct: 0, lastCorrect: false, lastTs: 0, topic: it.topic, module: it.module, lesson: '' };
      a.n += 1; if (it.correct) a.correct += 1; a.lastCorrect = it.correct; a.lastTs = r.ts; a.skipped = it.skipped;
      s.attempts[it.qid] = a;
      if (!it.correct) s.errors[it.qid] = { note: s.errors[it.qid]?.note ?? '', ts: r.ts, reason: it.skipped ? 'skipped' : 'wrong', retests: s.errors[it.qid]?.retests ?? 0 };
      else if (s.errors[it.qid]) s.errors[it.qid] = { ...s.errors[it.qid], cleared: true, retests: s.errors[it.qid].retests + 1 };
    }
    touchDay(s, Math.round(r.seconds / 60));
  });
}
function touchDay(s: Store, mins: number) {
  const d = ymd();
  s.minutes[d] = (s.minutes[d] ?? 0) + mins;
}
export const addMinutes = (mins: number, date = ymd()) => update((s) => { s.minutes[date] = Math.round(((s.minutes[date] ?? 0) + mins) * 100) / 100; });
export const setSettings = (p: Partial<Settings>) => update((s) => { s.settings = { ...s.settings, ...p }; });
export const setProfile = (p: Record<string, any>) => update((s) => { s.profile = p; });
export const saveEod = (e: Omit<EodEntry, 'ts'>) => update((s) => {
  s.eod = s.eod.filter((x) => x.date !== e.date); s.eod.push({ ...e, ts: Date.now() });
});
export const saveCardCount = (n: number) => update((s) => { const d = ymd(); s.cardsSeen[d] = (s.cardsSeen[d] ?? 0) + n; });

// ---- derived ----
export function streak(s: Store): number {
  let n = 0; let d = ymd();
  const active = (x: string) => (s.minutes[x] ?? 0) >= 1 || (s.cardsSeen[x] ?? 0) > 0;
  if (!active(d)) d = addDays(d, -1); // today not started yet doesn't break the streak
  while (active(d)) { n++; d = addDays(d, -1); }
  return n;
}
/** Revision due at D+1, D+3, D+7 after lesson completion (not yet ticked off). */
export function revisionsDue(s: Store, today = ymd()) {
  const out: { key: string; lesson: string; offset: number; due: string }[] = [];
  for (const [id, ts] of Object.entries(s.lessonsDone)) {
    const doneDay = ymd(new Date(ts));
    for (const off of [1, 3, 7]) {
      const due = addDays(doneDay, off); const key = `${id}:${off}`;
      if (due <= today && !s.revDone[key] && due >= addDays(today, -3)) out.push({ key, lesson: id, offset: off, due });
    }
  }
  return out;
}
export const markRevision = (key: string) => update((s) => { s.revDone[key] = Date.now(); });
export function topicStats(s: Store) {
  const m = new Map<string, { topic: string; module: string; n: number; correct: number }>();
  for (const a of Object.values(s.attempts)) {
    const k = a.topic; const e = m.get(k) ?? { topic: a.topic, module: a.module, n: 0, correct: 0 };
    e.n += a.n; e.correct += a.correct; m.set(k, e);
  }
  return [...m.values()].map((e) => ({ ...e, acc: e.n ? e.correct / e.n : 0 }));
}

// ---- generic extension helpers (stable API for other modules) ----
/** Read a namespaced value, e.g. getExt('sql.progress', {}). */
export function getExt<T = any>(key: string, fallback: T): T { const v = load().ext?.[key]; return v === undefined ? fallback : (v as T); }
/** Replace a namespaced value. */
export function setExt(key: string, value: any) { update((s) => { s.ext[key] = value; }); }
/** Functional update of a namespaced value. */
export function updateExt<T = any>(key: string, fn: (cur: T | undefined) => T) { update((s) => { s.ext[key] = fn(s.ext[key]); }); }
export { ymd, addDays };

export function exportJSON(): string { return JSON.stringify(load(), null, 2); }
export function importJSON(text: string) {
  const p = JSON.parse(text);
  if (!p || p.v !== 1) throw new Error('Not a PS Launchpad export (v1).');
  cache = { ...emptyStore(), ...p, settings: { ...emptyStore().settings, ...(p.settings || {}) } };
  persist(); emit();
}
export function resetAll() { cache = emptyStore(); persist(); emit(); }

export function applyTheme(t: Settings['theme']) {
  if (typeof document === 'undefined') return;
  const dark = t === 'dark' || (t === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.classList.toggle('dark', dark);
}
