import { useEffect, useState } from 'react';
import type { PlanDay } from '../lib/types';
import { useBank } from '../lib/useBank';
import { eodQuestions } from '../lib/planlib';
import QuizRunner from './QuizRunner';
import { saveEod } from '../lib/storage';
import { useStore } from '../lib/useStore';

export function EodTest({ day }: { day: PlanDay }) {
  const bank = useBank();
  const [open, setOpen] = useState(false);
  if (!day.eodTest || day.eodTest.lessons.length === 0) return null;
  const qs = bank ? eodQuestions(bank, day) : [];
  return (
    <div className="mt-3">
      {!open ? <button className="btn btn-primary" onClick={() => setOpen(true)}>Start Day {day.day} end-of-day test ({day.eodTest.minutes} min)</button> :
        !bank ? <p className="sub">Loading…</p> :
        qs.length === 0 ? <p className="card sub">No quiz questions available yet for: {day.eodTest.lessons.join(', ')}.</p> :
        <QuizRunner questions={qs} id={`eod:day${day.day}`} title={`Day ${day.day} end-of-day test`} kind="eod" limitSeconds={Math.min(day.eodTest.minutes * 60, Math.max(60, qs.reduce((a, q) => a + q.estimatedSeconds, 0)))} autoStart onClose={() => setOpen(false)} />}
    </div>
  );
}

export function EodReview({ date }: { date: string }) {
  const store = useStore();
  const cur = store.eod.find((e) => e.date === date);
  const [f, setF] = useState({ learned: cur?.learned ?? '', formulas: cur?.formulas ?? '', fix: cur?.fix ?? '' });
  const [saved, setSaved] = useState(false);
  useEffect(() => {
    if (cur) setF({ learned: cur.learned, formulas: cur.formulas, fix: cur.fix });
  }, [cur?.ts]);
  return (
    <details className="mt-3 rounded-lg border border-line">
      <summary className="px-3 py-2 text-sm font-semibold">End-of-day review {cur ? '✓ saved' : ''}</summary>
      <form className="space-y-2 px-3 pb-3 text-sm" onSubmit={(e) => { e.preventDefault(); saveEod({ date, ...f }); setSaved(true); }}>
        <label className="block">What I learned<textarea className="input" value={f.learned} onChange={(e) => setF({ ...f, learned: e.target.value })} /></label>
        <label className="block">3 formulas to remember<textarea className="input" value={f.formulas} onChange={(e) => setF({ ...f, formulas: e.target.value })} /></label>
        <label className="block">What I'll fix tomorrow<textarea className="input" value={f.fix} onChange={(e) => setF({ ...f, fix: e.target.value })} /></label>
        <button className="btn btn-primary" type="submit">Save review</button>{saved && <span role="status" className="ml-2 text-ok">Saved.</span>}
      </form>
    </details>
  );
}
