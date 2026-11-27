import { useState } from 'react';
import { H, ExhibitView, Rubric, Trend, fmtTime, useTimer, type Exhibit } from './shared';
import { usePlatform, saveCaseNote, pushCaseRun, weighted } from '../lib/storage-platform';

export interface CaseProps {
  id: string; title: string; estimatedMinutes: number; promptHtml: string; exhibits: Exhibit[];
  steps: { sayHtml: string; expectHtml: string; hintHtml: string; reveal?: string; revealHtml: string; exhibitIdx: number[] }[];
  structureHtml: string; recommendationHtml: string; math: { step: string; expr?: string; value?: number; unit?: string }[];
  scorecard: { criterion: string; weight: number; excellent: string; poor: string }[];
}

export default function CaseRunner(c: CaseProps) {
  const plat = usePlatform();
  const t = useTimer();
  const [started, setStarted] = useState(false);
  const [step, setStep] = useState(0);
  const [hints, setHints] = useState<Record<number, boolean>>({});
  const [expect, setExpect] = useState<Record<number, boolean>>({});
  const [shown, setShown] = useState<Record<number, boolean>>({});
  const [solution, setSolution] = useState(false);
  const [scores, setScores] = useState<Record<string, number>>({});
  const [saved, setSaved] = useState(false);
  const notes = plat.caseNotes[c.id] ?? {};
  const runs = plat.caseRuns[c.id] ?? [];
  const n = c.steps.length;
  const limit = c.estimatedMinutes * 60;
  const revealed = new Set<number>();
  c.steps.forEach((s, i) => { if (shown[i]) s.exhibitIdx.forEach((x) => revealed.add(x)); });
  const total = weighted(c.scorecard.map((s) => ({ criterion: s.criterion, weight: s.weight })), scores, 5);
  const complete = c.scorecard.every((s) => scores[s.criterion]);

  const begin = () => { setStarted(true); t.start(); };
  const finish = () => { setSolution(true); t.pause(); };
  const save = () => { pushCaseRun(c.id, { ts: Date.now(), scores, total, seconds: t.secs }); setSaved(true); };
  const restart = () => { setStarted(false); setStep(0); setHints({}); setExpect({}); setShown({}); setSolution(false); setScores({}); setSaved(false); t.reset(); };

  return (
    <div className="space-y-4">
      <section className="card">
        <div className="mb-2 flex flex-wrap items-center gap-3">
          <h2 className="text-lg font-semibold">Case prompt</h2>
          <span className={`ml-auto rounded-md border border-line px-2 py-1 text-sm tabular-nums ${t.secs > limit ? 'text-bad' : ''}`} role="timer" aria-label="Case timer" data-testid="case-timer">
            ⏱ {fmtTime(t.secs)} / {c.estimatedMinutes}:00
          </span>
          {!started && <button className="btn btn-primary" onClick={begin}>Start case</button>}
          {started && !solution && <button className="btn" onClick={() => (t.running ? t.pause() : t.start())}>{t.running ? 'Pause' : 'Resume'}</button>}
          {started && <button className="btn" onClick={restart}>Restart</button>}
        </div>
        <H html={c.promptHtml} />
      </section>

      {started && c.steps.map((s, i) => i <= step && (
        <section key={i} className="card" aria-label={`Step ${i + 1}`} data-testid={`step-${i + 1}`}>
          <p className="mb-1 text-xs font-bold uppercase tracking-wide text-muted">Interviewer · step {i + 1} of {n}</p>
          <H html={s.sayHtml} className="text-base font-medium" />
          <div className="mt-3 flex flex-wrap gap-2">
            <button className="btn" onClick={() => setHints({ ...hints, [i]: !hints[i] })}>{hints[i] ? 'Hide hint' : 'Hint'}</button>
            {(s.reveal || s.exhibitIdx.length > 0) && <button className="btn" onClick={() => setShown({ ...shown, [i]: true })} disabled={shown[i]}>{shown[i] ? 'Exhibit revealed' : 'Reveal exhibit'}</button>}
            <button className="btn" onClick={() => setExpect({ ...expect, [i]: !expect[i] })}>{expect[i] ? 'Hide' : 'What a good answer does'}</button>
          </div>
          {hints[i] && <div className="mt-2 rounded-lg bg-warnsoft px-3 py-2 text-sm"><strong>Hint: </strong><H html={s.hintHtml} className="inline" /></div>}
          {shown[i] && (
            <div className="mt-3 space-y-2">
              {s.revealHtml && <H html={s.revealHtml} className="text-sm" />}
              {s.exhibitIdx.map((x) => <ExhibitView key={x} ex={c.exhibits[x]} />)}
            </div>)}
          {expect[i] && <div className="mt-2 rounded-lg bg-oksoft px-3 py-2 text-sm"><strong>Good candidates: </strong><H html={s.expectHtml} className="inline" /></div>}
          <label className="mt-3 block text-sm font-medium">Your notes for this step
            <textarea className="input mt-1 min-h-20" value={notes[String(i)] ?? ''} onChange={(e) => saveCaseNote(c.id, String(i), e.target.value)} aria-label={`Notes for step ${i + 1}`} /></label>
          {i === step && !solution && (
            <div className="mt-3 flex gap-2">
              {step < n - 1 ? <button className="btn btn-primary" onClick={() => setStep(step + 1)}>Next step →</button>
                : <button className="btn btn-primary" onClick={finish}>Finish &amp; show model solution</button>}
            </div>)}
        </section>))}

      {started && !solution && step < n - 1 && <p className="sub no-print"><button className="underline" onClick={finish}>Skip to model solution</button></p>}

      {solution && (
        <>
          <section className="card" aria-label="Model solution">
            <h2 className="mb-2 text-lg font-semibold">Model solution</h2>
            <h3 className="font-semibold">Structure</h3><H html={c.structureHtml} />
            {c.math.length > 0 && (<>
              <h3 className="mt-3 font-semibold">Math</h3>
              <ol className="ml-5 list-decimal space-y-1 text-sm">{c.math.map((m, i) => (
                <li key={i}><span className="mdhtml" dangerouslySetInnerHTML={{ __html: m.step }} />
                  {m.value !== undefined && <> → <strong className="tabular-nums">{m.value}{m.unit ? ` ${m.unit}` : ''}</strong></>}
                  {m.expr && <code className="ml-2 text-xs text-muted">{m.expr}</code>}</li>))}</ol></>)}
            <h3 className="mt-3 font-semibold">Recommendation</h3><H html={c.recommendationHtml} />
            {c.exhibits.some((_, i) => !revealed.has(i)) && (
              <div className="mt-3 space-y-2"><h3 className="font-semibold">Other exhibits</h3>
                {c.exhibits.map((e, i) => !revealed.has(i) && <ExhibitView key={i} ex={e} />)}</div>)}
          </section>

          <section className="card" aria-label="Scorecard">
            <h2 className="mb-2 text-lg font-semibold">Self-score</h2>
            <Rubric items={c.scorecard.map((s) => ({ criterion: s.criterion, weight: s.weight, good: s.excellent, weak: s.poor }))} scores={scores} setScores={setScores}
              note="Be honest: 5 = matches the excellent description, 1 = matches the poor one." />
            <p className="mt-3 text-sm">Weighted score: <strong data-testid="case-total">{total}%</strong> · time {fmtTime(t.secs)}</p>
            <button className="btn btn-primary mt-2" disabled={!complete || saved} onClick={save}>{saved ? 'Saved ✓' : 'Save to history'}</button>
            {!complete && <span className="sub ml-2">Score every criterion to save.</span>}
          </section>
        </>)}

      <section className="card" aria-label="History">
        <h2 className="mb-2 text-lg font-semibold">History for this case</h2>
        <Trend runs={runs} />
      </section>
    </div>
  );
}
