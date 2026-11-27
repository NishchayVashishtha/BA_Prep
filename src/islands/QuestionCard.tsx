import { useState } from 'react';
import type { PQuestion } from '../lib/types';
import Chart from './Chart';
import { gradeMcq, gradeNumeric } from '../lib/grade';
import { recordAttempt, setPracticeDone } from '../lib/storage';
import { useStore } from '../lib/useStore';

const H = ({ html, className = '' }: { html: string; className?: string }) => <div className={`mdhtml ${className}`} dangerouslySetInnerHTML={{ __html: html }} />;
const dcol = { easy: 'text-ok', medium: 'text-warn', hard: 'text-bad' } as const;

export default function QuestionCard({ q, index, onResult, record = true }: { q: PQuestion; index?: number; onResult?: (correct: boolean, skipped: boolean) => void; record?: boolean }) {
  const store = useStore();
  const [sel, setSel] = useState<number | null>(null);
  const [text, setText] = useState('');
  const [result, setResult] = useState<null | 'right' | 'wrong' | 'skipped'>(null);
  const [hint, setHint] = useState(false);
  const [sol, setSol] = useState(false);
  const isCode = q.type === 'sql' || q.type === 'pandas' || q.type === 'dax';
  const selfGraded = q.type === 'text' || isCode;
  const done = !!store.done[q.id];
  const att = store.attempts[q.id];

  const finish = (right: boolean, skipped = false) => {
    setResult(skipped ? 'skipped' : right ? 'right' : 'wrong');
    if (record) recordAttempt(q, right, skipped);
    onResult?.(right, skipped);
  };
  const check = () => {
    if (q.type === 'mcq') { if (sel === null) return; finish(gradeMcq(q, sel)); }
    else if (q.type === 'numeric') { if (!text.trim()) return; finish(gradeNumeric(q, text)); }
  };
  const showSolution = () => { setSol(true); if (result === null && !selfGraded) finish(false, true); };
  const retry = () => { setResult(null); setSel(null); setText(''); setSol(false); setHint(false); };
  const locked = result !== null;

  return (
    <article className="card" aria-label={`Question ${q.id}`}>
      <header className="mb-2 flex flex-wrap items-center gap-2 text-xs">
        {index !== undefined && <span className="font-bold">Q{index + 1}</span>}
        <span className={`font-semibold ${dcol[q.difficulty]}`}>{q.difficulty}</span>
        <span className={`tag tag-${q.priority}`}>{q.priority}</span>
        <span className="text-muted">{q.topic} · ~{q.estimatedSeconds}s</span>
        {att && <span className="text-muted">· attempts {att.correct}/{att.n}</span>}
      </header>
      <H html={q.questionHtml} />
      {q.data && <Chart data={q.data} />}

      {q.type === 'mcq' && q.optionsHtml && (
        <fieldset className="mt-3 space-y-1.5" disabled={locked}>
          <legend className="sr-only">Options</legend>
          {q.optionsHtml.map((o, i) => {
            const show = locked && (i === q.correctIndex || (i === sel && result !== 'right'));
            const cls = show ? (i === q.correctIndex ? 'border-ok bg-oksoft' : 'border-bad bg-badsoft') : sel === i ? 'border-accent bg-accentsoft' : 'border-line';
            return (
              <label key={i} className={`flex cursor-pointer items-start gap-2 rounded-lg border px-3 py-2 text-sm ${cls}`}>
                <input type="radio" name={q.id} className="mt-1" checked={sel === i} onChange={() => setSel(i)} />
                <span className="font-semibold">{String.fromCharCode(65 + i)}.</span><span className="mdhtml" dangerouslySetInnerHTML={{ __html: o }} />
              </label>);
          })}
        </fieldset>)}

      {q.type === 'numeric' && (
        <div className="mt-3 flex items-center gap-2">
          <label className="sr-only" htmlFor={`in-${q.id}`}>Your answer</label>
          <input id={`in-${q.id}`} className="input max-w-48" inputMode="decimal" placeholder="Your answer" value={text} disabled={locked}
            onChange={(e) => setText(e.target.value)} onKeyDown={(e) => e.key === 'Enter' && check()} />
          {q.unit && <span className="text-sm text-muted">{q.unit}</span>}
        </div>)}

      {selfGraded && !locked && (
        <textarea className="input mt-3 min-h-20 font-mono text-sm" placeholder={isCode ? `Write your ${q.type.toUpperCase()} here (self-check)…` : 'Write your answer (self-check)…'}
          value={text} onChange={(e) => setText(e.target.value)} aria-label="Your answer" />)}

      {hint && <div className="mt-3 rounded-lg border border-line bg-surface2 px-3 py-2 text-sm"><strong>Hint: </strong><H html={q.hintHtml} className="inline" /></div>}

      <div className="mt-3 flex flex-wrap items-center gap-2">
        {!locked && !selfGraded && <button className="btn btn-primary" onClick={check} disabled={q.type === 'mcq' ? sel === null : !text.trim()}>Check answer</button>}
        {!hint && !locked && <button className="btn" onClick={() => setHint(true)}>Show hint</button>}
        {!sol && <button className="btn" onClick={showSolution}>{selfGraded ? 'Show answer' : 'Show solution'}</button>}
        {locked && <button className="btn" onClick={retry}>Try again</button>}
        <label className="ml-auto flex items-center gap-1.5 text-sm"><input type="checkbox" checked={done} onChange={(e) => setPracticeDone(q.id, e.target.checked)} /> Mark as done</label>
      </div>

      {result && (
        <p role="status" className={`mt-3 rounded-lg px-3 py-2 text-sm font-semibold ${result === 'right' ? 'bg-oksoft text-ok' : 'bg-badsoft text-bad'}`}>
          {result === 'right' ? 'Correct.' : result === 'skipped' ? 'Skipped — added to your Error Notebook.' : 'Not quite — added to your Error Notebook.'}
          {result !== 'right' && q.type === 'numeric' && <> Expected: {String(q.answer)}{q.unit ? ` ${q.unit}` : ''}.</>}
        </p>)}

      {sol && (
        <div className="mt-3 space-y-2 rounded-lg border border-line bg-surface2 p-3 text-sm">
          {q.answerHtml && <div><p className="text-xs font-bold uppercase text-muted">{isCode ? 'Solution code' : 'Model answer'}</p><H html={q.answerHtml} /></div>}
          <div><p className="text-xs font-bold uppercase text-muted">Step by step</p>
            <ol className="ml-5 list-decimal space-y-1">{q.stepsHtml.map((s, i) => <li key={i} className="mdhtml" dangerouslySetInnerHTML={{ __html: s }} />)}</ol></div>
          <div className="rounded border-l-4 border-warn bg-warnsoft px-3 py-1.5"><strong className="text-warn">Common mistake: </strong><H html={q.mistakeHtml} className="inline" /></div>
          {selfGraded && result === null && (
            <div className="flex gap-2"><button className="btn" onClick={() => finish(true)}>I got it</button><button className="btn" onClick={() => finish(false)}>I missed it</button></div>)}
        </div>)}
    </article>
  );
}
