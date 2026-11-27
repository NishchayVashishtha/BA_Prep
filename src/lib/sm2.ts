export type Grade = 0 | 1 | 2 | 3; // Again, Hard, Good, Easy
export interface CardState { ef: number; interval: number; reps: number; due: string; lapses: number; last: string }

const DAY = 86400000;
export const ymd = (d: Date = new Date()) => {
  const z = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`;
};
export const addDays = (date: string, n: number) => {
  const [y, m, d] = date.split('-').map(Number);
  return ymd(new Date(y, m - 1, d + n));
};

export function newCard(today = ymd()): CardState {
  return { ef: 2.5, interval: 0, reps: 0, due: today, lapses: 0, last: '' };
}

/** SM-2 variant with four buttons. Again resets; Hard/Good/Easy grow the interval. */
export function review(state: CardState | undefined, grade: Grade, today = ymd()): CardState {
  const s = { ...(state ?? newCard(today)) };
  const q = [1, 3, 4, 5][grade]; // SM-2 quality
  s.ef = Math.max(1.3, s.ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
  if (grade === 0) {
    s.reps = 0; s.interval = 0; s.lapses += 1; s.due = today; // see again this session
  } else {
    s.reps += 1;
    if (s.reps === 1) s.interval = grade === 1 ? 1 : grade === 2 ? 1 : 3;
    else if (s.reps === 2) s.interval = grade === 1 ? 2 : grade === 2 ? 4 : 6;
    else {
      const mult = grade === 1 ? 1.2 : grade === 2 ? s.ef : s.ef * 1.3;
      s.interval = Math.max(s.interval + 1, Math.round(s.interval * mult));
    }
    s.due = addDays(today, s.interval);
  }
  s.last = today;
  return s;
}

export const isDue = (s: CardState | undefined, today = ymd()) => !s || s.due <= today;
export { DAY };
