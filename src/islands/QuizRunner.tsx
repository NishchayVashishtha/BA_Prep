import { useEffect, useMemo, useRef, useState } from 'react';
import type { PQuestion } from '../lib/types';
import Chart from './Chart';
import { answerable, fmtTime, gradeMcq, gradeNumeric } from '../lib/grade';
import { saveQuiz, type QuizItem, type QuizResult } from '../lib/storage';
import { useStore } from '../lib/useStore';

interface Props { questions: PQuestion[]; id: string; title: string; kind?: 'quiz' | 'eod'; limitSeconds?: number; autoStart?: boolean; onClose?: () => void }
type Ans = { sel: number | null; text: string };
const H = ({ html, className = '' }: { html: string; className?: string }) => <div className={`mdhtml ${className}`} dangerouslySetInnerHTML={{ __html: html }} />;

export default function QuizRunner({ questions, id, title, kind = 'quiz', limitSeconds, autoStart, onClose }: Props) {
  const qs = useMemo(() => questions.filter(answerable), [questions]);
  const limit = limitSeconds ?? Math.max(30, qs.reduce((a, q) => a + q.estimatedSeconds, 0));
  const store = useStore();
  const [phase, setPhase] = useState<'intro' | 'run' | 'result'>(autoStart ? 'run' : 'intro');
  const [i, setI] = useState(0);
  const [ans, setAns] = useState<Record<string, Ans>>({});
  const [left, setLeft] = useState(limit);
  const [res, setRes] = useState<QuizResult | null>(null);
  const t0 = useRef(Date.now());
  const qStart = useRef(Date.now());
  const spent = useRef<Record<string, number>>({});

  const lastRun = [...store.quizzes].reverse().find((r) => r.ref === id);

  const touch = () => { const q = qs[i]; if (q) spent.current[q.id] = (spent.current[q.id] ?? 0) + (Date.now() - qStart.current) / 1000; qStart.current = Date.now(); };
  const goto = (n: number) => { touch(); setI(n); };

  const submit = () => {
    touch();
    const items: QuizItem[] = qs.map((q) => {
      const a = ans[q.id]; const answered = a && (q.type === 'mcq' ? a.sel !== null : a.text.trim() !== '');
      const correct = answered ? (q.type === 'mcq' ? gradeMcq(q, a.sel) : gradeNumeric(q, a.text)) : false;
      return { qid: q.id, correct, skipped: !answered, secs: Math.round(spent.current[q.id] ?? 0), topic: q.topic, module: q.module,
        given: answered ? (q.type === 'mcq' ? String(a.sel) : a.text) : undefined };
    });
    const r: QuizResult = { id: `${id}:${Date.now()}`, ts: Date.now(), kind, ref: id, title, total: qs.length, correct: items.filter((x) => x.correct).length,
      seconds: Math.round((Date.now() - t0.current) / 1000), limit, items };
    saveQuiz(r); setRes(r); setPhase('result');
  };
  const submitRef = useRef(submit); submitRef.current = submit;

  const start = () => { t0.current = Date.now(); qStart.current = Date.now(); spent.current = {}; setAns({}); setI(0); setLeft(limit); setPhase('run'); };
  useEffect(() => { if (autoStart) start(); }, []); // eslint-disable-line
  useEffect(() => {
    if (phase !== 'run') return;
    const t = setInterval(() => {
      const rem = Math.max(0, limit - Math.round((Date.now() - t0.current) / 1000)); setLeft(rem);
      if (rem <= 0) { clearInterval(t); submitRef.current(); }
    }, 500);
    return () => clearInterval(t);
  }, [phase, limit]);

  if (qs.length === 0) return <p className="sub">No auto-gradable (MCQ / numeric) questions available.</p>;

  if (phase === 'intro') return (
    <section className="card not-prose" aria-label={title}>
      <h3 className="text-lg font-semibold">{title}</h3>
      <p className="sub mt-1">{qs.length} questions · {fmtTime(limit)} time limit · MCQ and numeric. Wrong or skipped answers go to your Error Notebook.</p>
      {lastRun && <p className="mt-2 text-sm">Last attempt: <strong>{lastRun.correct}/{lastRun.total}</strong> ({Math.round((lastRun.correct / lastRun.total) * 100)}%) in {fmtTime(lastRun.seconds)}.</p>}
      <div className="mt-3 flex gap-2"><button className="btn btn-primary" onClick={start}>{lastRun ? 'Retake quiz' : 'Start quiz'}</button>{onClose && <button className="btn" onClick={onClose}>Close</button>}</div>
    </section>);

  if (phase === 'run') {
    const q = qs[i]; const a = ans[q.id] ?? { sel: null, text: '' };
    const set = (p: Partial<Ans>) => setAns({ ...ans, [q.id]: { ...a, ...p } });
    const answeredN = qs.filter((x) => { const y = ans[x.id]; return y && (x.type === 'mcq' ? y.sel !== null : y.text.trim()); }).length;
    return (
      <section className="card not-prose" aria-label={title}>
        <div className="mb-3 flex flex-wrap items-center gap-3 text-sm">
          <strong>Q{i + 1} / {qs.length}</strong><span className="text-muted">{answeredN} answered</span>
          <span className={`ml-auto font-mono text-base font-bold tabular-nums ${left < 60 ? 'text-bad' : ''}`} role="timer" aria-live="off">⏱ {fmtTime(left)}</span>
        </div>
        <div className="mb-3 flex flex-wrap gap-1" role="group" aria-label="Question navigator">
          {qs.map((x, n) => { const y = ans[x.id]; const dn = y && (x.type === 'mcq' ? y.sel !== null : y.text.trim());
            return <button key={x.id} onClick={() => goto(n)} aria-label={`Go to question ${n + 1}${dn ? ' (answered)' : ''}`} aria-current={n === i}
              className={`h-8 w-8 rounded border text-xs font-semibold ${n === i ? 'border-accent bg-accent text-accentfg' : dn ? 'border-ok bg-oksoft' : 'border-line'}`}>{n + 1}</button>; })}
        </div>
        <H html={q.questionHtml} />
        {q.data && <Chart data={q.data} />}
        {q.type === 'mcq' && <fieldset className="mt-3 space-y-1.5"><legend className="sr-only">Options</legend>
          {q.optionsHtml!.map((o, n) => (
            <label key={n} className={`flex cursor-pointer items-start gap-2 rounded-lg border px-3 py-2 text-sm ${a.sel === n ? 'border-accent bg-accentsoft' : 'border-line'}`}>
              <input type="radio" name={`${id}-${q.id}`} className="mt-1" checked={a.sel === n} onChange={() => set({ sel: n })} />
              <span className="font-semibold">{String.fromCharCode(65 + n)}.</span><span className="mdhtml" dangerouslySetInnerHTML={{ __html: o }} /></label>))}
        </fieldset>}
        {q.type === 'numeric' && <div className="mt-3 flex items-center gap-2"><label className="sr-only" htmlFor={`qin-${q.id}`}>Your answer</label>
          <input id={`qin-${q.id}`} className="input max-w-48" inputMode="decimal" placeholder="Your answer" value={a.text} onChange={(e) => set({ text: e.target.value })} />{q.unit && <span className="text-sm text-muted">{q.unit}</span>}</div>}
        <div className="mt-4 flex flex-wrap gap-2">
          <button className="btn" disabled={i === 0} onClick={() => goto(i - 1)}>← Previous</button>
          {i < qs.length - 1 ? <button className="btn" onClick={() => goto(i + 1)}>{a.sel === null && !a.text ? 'Skip →' : 'Next →'}</button> : null}
          <button className="btn btn-primary ml-auto" onClick={() => { if (answeredN === qs.length || confirm(`${qs.length - answeredN} unanswered. Submit anyway?`)) submit(); }}>Submit</button>
        </div>
      </section>);
  }

  const r = res!;
  const pct = Math.round((r.correct / r.total) * 100);
  return (
    <section className="card not-prose" aria-label={`${title} results`}>
      <h3 className="text-lg font-semibold">Results — {title}</h3>
      <p className="mt-1 text-2xl font-bold">{r.correct}/{r.total} <span className={pct >= 70 ? 'text-ok' : pct >= 40 ? 'text-warn' : 'text-bad'}>({pct}%)</span></p>
      <p className="sub">Time {fmtTime(r.seconds)} of {fmtTime(r.limit)}. {r.total - r.correct > 0 ? `${r.total - r.correct} wrong/skipped question(s) added to the Error Notebook.` : 'Clean sheet.'}</p>
      <ol className="mt-3 space-y-2">
        {qs.map((q, n) => { const it = r.items[n]; return (
          <li key={q.id}><details className="rounded-lg border border-line" open={!it.correct}>
            <summary className="flex flex-wrap items-center gap-2 px-3 py-2 text-sm">
              <span className={it.correct ? 'font-bold text-ok' : 'font-bold text-bad'}>{it.correct ? '✓' : it.skipped ? '–' : '✗'}</span>
              <span>Q{n + 1}</span><span className="text-muted">{q.topic}</span><span className="ml-auto text-xs text-muted">{it.secs}s / ~{q.estimatedSeconds}s</span></summary>
            <div className="space-y-2 border-t border-line px-3 py-2 text-sm">
              <H html={q.questionHtml} />
              {q.type === 'mcq' && <p>Your answer: <strong>{it.given === undefined ? 'skipped' : String.fromCharCode(65 + Number(it.given))}</strong> · Correct: <strong>{String.fromCharCode(65 + q.correctIndex!)}</strong> <span className="mdhtml" dangerouslySetInnerHTML={{ __html: q.optionsHtml![q.correctIndex!] }} /></p>}
              {q.type === 'numeric' && <p>Your answer: <strong>{it.given ?? 'skipped'}</strong> · Correct: <strong>{String(q.answer)}{q.unit ? ` ${q.unit}` : ''}</strong></p>}
              <ol className="ml-5 list-decimal">{q.stepsHtml.map((s, k) => <li key={k} className="mdhtml" dangerouslySetInnerHTML={{ __html: s }} />)}</ol>
              <p className="rounded border-l-4 border-warn bg-warnsoft px-2 py-1"><strong className="text-warn">Common mistake: </strong><span dangerouslySetInnerHTML={{ __html: q.mistakeHtml.replace(/^<p>|<\/p>\s*$/g, '') }} /></p>
            </div></details></li>); })}
      </ol>
      <div className="mt-3 flex gap-2"><button className="btn btn-primary" onClick={start}>Retake</button><a className="btn no-underline" href={`${(import.meta.env.BASE_URL || '/').replace(/\/?$/, '/')}errors/`}>Error Notebook</a>{onClose && <button className="btn" onClick={onClose}>Close</button>}</div>
    </section>);
}
