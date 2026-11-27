import { useEffect, useState } from 'react';
import { H, Rubric, Trend, fmtTime } from './shared';
import { usePlatform, saveMiNote, pushMiRun, weighted } from '../lib/storage-platform';

export interface MiProps {
  id: string; title: string; minutes: number; introHtml: string;
  questions: { id: string; qHtml: string; minutes: number; whatTested: string; modelHtml: string; followUps: { qHtml: string; aHtml: string }[] }[];
  rubric: { criterion: string; weight: number; good: string; weak: string }[];
}
export default function InterviewRunner(p: MiProps) {
  const plat = usePlatform();
  const [idx, setIdx] = useState(-1);   // -1 intro, 0..n-1 questions, n = rubric
  const [left, setLeft] = useState(0);
  const [running, setRunning] = useState(false);
  const [reveal, setReveal] = useState(false);
  const [fu, setFu] = useState<Record<number, boolean>>({});
  const [scores, setScores] = useState<Record<string, number>>({});
  const [saved, setSaved] = useState(false);
  const n = p.questions.length;
  const notes = plat.miNotes[p.id] ?? {};
  const runs = plat.miRuns[p.id] ?? [];
  const q = idx >= 0 && idx < n ? p.questions[idx] : null;

  useEffect(() => {
    if (!running) return;
    const t = window.setInterval(() => setLeft((s) => s - 1), 1000);
    return () => clearInterval(t);
  }, [running]);

  const go = (i: number) => { setIdx(i); setReveal(false); setFu({}); setRunning(false); if (i >= 0 && i < n) setLeft(p.questions[i].minutes * 60); };
  const total = weighted(p.rubric, scores, 5);
  const complete = p.rubric.every((r) => scores[r.criterion]);

  return (
    <div className="space-y-4">
      {idx === -1 && (
        <section className="card"><H html={p.introHtml} />
          <p className="sub mt-2">{n} questions · about {p.minutes} min. Answer out loud before revealing the model answer.</p>
          <button className="btn btn-primary mt-3" onClick={() => go(0)}>Begin interview</button></section>)}

      {q && (
        <section className="card" aria-label={`Question ${idx + 1}`} data-testid="mi-question">
          <div className="mb-2 flex flex-wrap items-center gap-3">
            <span className="text-xs font-bold uppercase tracking-wide text-muted">Question {idx + 1} of {n}</span>
            <span className={`ml-auto rounded-md border border-line px-2 py-1 text-sm tabular-nums ${left < 0 ? 'text-bad' : ''}`} role="timer" data-testid="mi-timer">⏱ {fmtTime(left)}</span>
            <button className="btn" onClick={() => setRunning(!running)}>{running ? 'Pause' : left === q.minutes * 60 ? 'Start timer' : 'Resume'}</button>
          </div>
          <H html={q.qHtml} className="text-base font-medium" />
          <label className="mt-3 block text-sm font-medium">Your answer (notes / bullet outline)
            <textarea className="input mt-1 min-h-24" value={notes[q.id] ?? ''} onChange={(e) => saveMiNote(p.id, q.id, e.target.value)} aria-label="Your answer notes" /></label>
          {!reveal ? <button className="btn btn-primary mt-3" onClick={() => { setReveal(true); setRunning(false); }}>Reveal model answer &amp; follow-ups</button> : (
            <div className="mt-3 space-y-3">
              {q.whatTested && <p className="text-sm"><strong>Interviewer is testing: </strong>{q.whatTested}</p>}
              <div className="rounded-lg bg-oksoft px-3 py-2"><p className="mb-1 text-xs font-bold uppercase text-ok">Model answer</p><H html={q.modelHtml} className="text-sm" /></div>
              {q.followUps.length > 0 && <div><p className="mb-1 text-sm font-semibold">Follow-ups</p>
                <ul className="space-y-2">{q.followUps.map((f, i) => (
                  <li key={i} className="rounded-lg border border-line p-2 text-sm"><H html={f.qHtml} className="font-medium" />
                    {fu[i] ? <div className="mt-1 text-muted"><H html={f.aHtml} /></div> : <button className="btn mt-1 !py-0.5 text-xs" onClick={() => setFu({ ...fu, [i]: true })}>Show answer</button>}</li>))}</ul></div>}
            </div>)}
          <div className="mt-4 flex justify-between">
            <button className="btn" disabled={idx === 0} onClick={() => go(idx - 1)}>← Previous</button>
            <button className="btn btn-primary" onClick={() => go(idx + 1)}>{idx === n - 1 ? 'Finish & self-evaluate' : 'Next question →'}</button>
          </div>
        </section>)}

      {idx === n && (
        <section className="card" aria-label="Rubric self-evaluation">
          <h2 className="mb-2 text-lg font-semibold">Self-evaluation</h2>
          <Rubric items={p.rubric} scores={scores} setScores={setScores} note="Rate yourself 1-5 on each criterion (5 = good description, 1 = weak description)." />
          <p className="mt-3 text-sm">Weighted score: <strong data-testid="mi-total">{total}%</strong></p>
          <div className="mt-2 flex gap-2">
            <button className="btn btn-primary" disabled={!complete || saved} onClick={() => { pushMiRun(p.id, { ts: Date.now(), scores, total }); setSaved(true); }}>{saved ? 'Saved ✓' : 'Save to history'}</button>
            <button className="btn" onClick={() => { go(-1); setScores({}); setSaved(false); }}>Restart</button></div>
        </section>)}

      <section className="card" aria-label="Trend"><h2 className="mb-2 text-lg font-semibold">Score trend</h2><Trend runs={runs} /></section>
    </div>);
}
