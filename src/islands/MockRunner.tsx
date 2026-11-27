import { useEffect, useMemo, useRef, useState } from 'react';
import type { PQuestion } from '../lib/types';
import Chart from './Chart';
import { answerable, fmtTime, gradeMcq, gradeNumeric } from '../lib/grade';
import { saveQuiz, type QuizItem, type QuizResult } from '../lib/storage';
import { useStore } from '../lib/useStore';

interface Sec { name: string; minutes: number; questionIds: string[] }
interface Props { id: string; title: string; minutes: number; sections: Sec[]; timeStrategyHtml: string; questions: PQuestion[] }
type Ans = { sel: number | null; text: string };
const H = ({ html, className = '' }: { html: string; className?: string }) => <div className={`mdhtml ${className}`} dangerouslySetInnerHTML={{ __html: html }} />;

export default function MockRunner({ id, title, sections, timeStrategyHtml, questions }: Props) {
  const store = useStore();
  const byId = useMemo(() => new Map(questions.map((q) => [q.id, q])), [questions]);
  const secs = useMemo(() => sections.map((s) => ({ ...s, qs: s.questionIds.map((i) => byId.get(i)).filter((q): q is PQuestion => !!q && answerable(q)) })).filter((s) => s.qs.length), [sections, byId]);
  const flat = useMemo(() => secs.flatMap((s, si) => s.qs.map((q) => ({ q, si }))), [secs]);
  const totalLimit = secs.reduce((a, s) => a + s.minutes * 60, 0);

  const [phase, setPhase] = useState<'intro' | 'run' | 'result'>('intro');
  const [si, setSi] = useState(0);
  const [qi, setQi] = useState(0);
  const [ans, setAns] = useState<Record<string, Ans>>({});
  const [flag, setFlag] = useState<Record<string, boolean>>({});
  const [secLeft, setSecLeft] = useState(0);
  const [res, setRes] = useState<{ r: QuizResult; secTime: number[] } | null>(null);
  const t0 = useRef(0); const secStart = useRef(0); const qStart = useRef(0);
  const spent = useRef<Record<string, number>>({}); const secTime = useRef<number[]>([]);
  const last = [...store.quizzes].reverse().find((r) => r.ref === id);

  const cur = secs[si]?.qs[qi];
  const touch = () => { if (cur) spent.current[cur.id] = (spent.current[cur.id] ?? 0) + (Date.now() - qStart.current) / 1000; qStart.current = Date.now(); };

  const finish = () => {
    touch(); secTime.current[si] = (secTime.current[si] ?? 0) + (Date.now() - secStart.current) / 1000;
    const items: QuizItem[] = flat.map(({ q }) => {
      const a = ans[q.id]; const answered = !!a && (q.type === 'mcq' ? a.sel !== null : a.text.trim() !== '');
      const correct = answered ? (q.type === 'mcq' ? gradeMcq(q, a.sel) : gradeNumeric(q, a.text)) : false;
      return { qid: q.id, correct, skipped: !answered, secs: Math.round(spent.current[q.id] ?? 0), topic: q.topic, module: q.module, given: answered ? (q.type === 'mcq' ? String(a.sel) : a.text) : undefined };
    });
    const r: QuizResult = { id: `${id}:${Date.now()}`, ts: Date.now(), kind: 'mock', ref: id, title, total: items.length, correct: items.filter((x) => x.correct).length, seconds: Math.round((Date.now() - t0.current) / 1000), limit: totalLimit, items };
    saveQuiz(r); setRes({ r, secTime: secTime.current.map((x) => Math.round(x ?? 0)) }); setPhase('result');
  };
  const nextSection = () => {
    if (si + 1 >= secs.length) { finishRef.current(); return; }
    touch(); secTime.current[si] = (secTime.current[si] ?? 0) + (Date.now() - secStart.current) / 1000;
    setSi(si + 1); setQi(0); secStart.current = Date.now(); qStart.current = Date.now(); setSecLeft(secs[si + 1].minutes * 60);
  };
  const finishRef = useRef(finish); finishRef.current = finish;
  const nextRef = useRef(nextSection); nextRef.current = nextSection;

  const start = () => { t0.current = secStart.current = qStart.current = Date.now(); spent.current = {}; secTime.current = []; setAns({}); setFlag({}); setSi(0); setQi(0); setSecLeft(secs[0].minutes * 60); setPhase('run'); };
  useEffect(() => {
    if (phase !== 'run') return;
    const t = setInterval(() => {
      const rem = Math.max(0, secs[si].minutes * 60 - Math.round((Date.now() - secStart.current) / 1000)); setSecLeft(rem);
      if (rem <= 0) nextRef.current();
    }, 500);
    return () => clearInterval(t);
  }, [phase, si]); // eslint-disable-line

  if (secs.length === 0) return <p className="sub">This mock has no auto-gradable questions available yet.</p>;

  if (phase === 'intro') return (
    <div className="space-y-4">
      <section className="card"><h2 className="text-lg font-semibold">{title}</h2>
        <ul className="mt-2 list-disc pl-5 text-sm">{secs.map((s) => <li key={s.name}><strong>{s.name}</strong>: {s.qs.length} questions, {s.minutes} min</li>)}</ul>
        <p className="sub mt-2">Total {fmtTime(totalLimit)}. Sections are timed separately; when a section's time ends you move on and cannot return. Use "mark for review" within a section.</p>
        {last && <p className="mt-2 text-sm">Last attempt: <strong>{last.correct}/{last.total}</strong> in {fmtTime(last.seconds)}.</p>}
        <button className="btn btn-primary mt-3" onClick={start}>Start mock</button></section>
      {timeStrategyHtml && <section className="card"><h3 className="font-semibold">Time strategy</h3><H html={timeStrategyHtml} className="prose mt-1" /></section>}
    </div>);

  if (phase === 'run') {
    const s = secs[si]; const q = cur!; const a = ans[q.id] ?? { sel: null, text: '' };
    const set = (p: Partial<Ans>) => setAns({ ...ans, [q.id]: { ...a, ...p } });
    const goto = (n: number) => { touch(); setQi(n); };
    const isAns = (x: PQuestion) => { const y = ans[x.id]; return !!y && (x.type === 'mcq' ? y.sel !== null : y.text.trim() !== ''); };
    return (
      <div className="grid gap-4 lg:grid-cols-[1fr_16rem]">
        <section className="card" aria-label="Question">
          <div className="mb-3 flex flex-wrap items-center gap-3 text-sm">
            <strong>{s.name} · Q{qi + 1}/{s.qs.length}</strong>
            <button className={`btn !py-1 ${flag[q.id] ? 'btn-primary' : ''}`} aria-pressed={!!flag[q.id]} onClick={() => setFlag({ ...flag, [q.id]: !flag[q.id] })}>⚑ Mark for review</button>
            <span className={`ml-auto font-mono text-base font-bold tabular-nums ${secLeft < 60 ? 'text-bad' : ''}`} role="timer">Section ⏱ {fmtTime(secLeft)}</span>
          </div>
          <H html={q.questionHtml} />
          {q.data && <Chart data={q.data} />}
          {q.type === 'mcq' && <fieldset className="mt-3 space-y-1.5"><legend className="sr-only">Options</legend>
            {q.optionsHtml!.map((o, n) => <label key={n} className={`flex cursor-pointer items-start gap-2 rounded-lg border px-3 py-2 text-sm ${a.sel === n ? 'border-accent bg-accentsoft' : 'border-line'}`}>
              <input type="radio" name={`m-${q.id}`} className="mt-1" checked={a.sel === n} onChange={() => set({ sel: n })} /><span className="font-semibold">{String.fromCharCode(65 + n)}.</span><span className="mdhtml" dangerouslySetInnerHTML={{ __html: o }} /></label>)}
            {a.sel !== null && <button type="button" className="text-xs text-muted underline" onClick={() => set({ sel: null })}>Clear answer</button>}</fieldset>}
          {q.type === 'numeric' && <div className="mt-3 flex items-center gap-2"><label className="sr-only" htmlFor="mi">Your answer</label><input id="mi" className="input max-w-48" inputMode="decimal" placeholder="Your answer" value={a.text} onChange={(e) => set({ text: e.target.value })} />{q.unit && <span className="text-sm text-muted">{q.unit}</span>}</div>}
          <div className="mt-4 flex flex-wrap gap-2">
            <button className="btn" disabled={qi === 0} onClick={() => goto(qi - 1)}>← Prev</button>
            <button className="btn" disabled={qi === s.qs.length - 1} onClick={() => goto(qi + 1)}>Next →</button>
            <button className="btn btn-primary ml-auto" onClick={() => { const un = s.qs.filter((x) => !isAns(x)).length; if (confirm(si + 1 < secs.length ? `End "${s.name}" and move on? You cannot return. ${un} unanswered.` : `Submit the mock? ${un} unanswered in this section.`)) nextSection(); }}>{si + 1 < secs.length ? 'Submit section →' : 'Submit mock'}</button>
          </div>
        </section>
        <aside className="card h-fit" aria-label="Question palette">
          <p className="mb-2 text-xs font-bold uppercase text-muted">Palette — {s.name}</p>
          <div className="flex flex-wrap gap-1">{s.qs.map((x, n) => (
            <button key={x.id} onClick={() => goto(n)} aria-label={`Question ${n + 1}: ${isAns(x) ? 'answered' : 'unanswered'}${flag[x.id] ? ', marked for review' : ''}`} aria-current={n === qi}
              className={`relative h-9 w-9 rounded border text-xs font-semibold ${n === qi ? 'ring-2 ring-accent' : ''} ${isAns(x) ? 'border-ok bg-oksoft' : 'border-line'}`}>{n + 1}{flag[x.id] && <span className="absolute -right-1 -top-1 text-[10px] text-warn">⚑</span>}</button>))}</div>
          <p className="mt-3 text-xs text-muted">Sections: {secs.map((x, n) => <span key={x.name} className={n === si ? 'font-bold text-fg' : ''}>{x.name}{n < secs.length - 1 ? ' → ' : ''}</span>)}</p>
        </aside>
      </div>);
  }

  const { r, secTime: st } = res!;
  const pct = Math.round((r.correct / r.total) * 100);
  const qMap = new Map(flat.map(({ q, si: s }) => [q.id, { q, s }]));
  const topic = new Map<string, { n: number; c: number; secs: number; est: number }>();
  r.items.forEach((it) => { const q = qMap.get(it.qid)!.q; const e = topic.get(q.topic) ?? { n: 0, c: 0, secs: 0, est: 0 }; e.n++; e.c += it.correct ? 1 : 0; e.secs += it.secs; e.est += q.estimatedSeconds; topic.set(q.topic, e); });
  const topics = [...topic.entries()].map(([t, e]) => ({ t, ...e, acc: e.c / e.n })).sort((a, b) => a.acc - b.acc);
  // skip candidates: wrong/skipped AND (hard or took > 1.5x estimate); by wasted seconds
  const skip = r.items.map((it) => { const q = qMap.get(it.qid)!.q; return { it, q, over: it.secs - q.estimatedSeconds }; })
    .filter((x) => !x.it.correct && (x.q.difficulty === 'hard' || x.over > x.q.estimatedSeconds * 0.5) && x.it.secs > 0)
    .sort((a, b) => b.over - a.over).slice(0, 5);
  return (
    <div className="space-y-4">
      <section className="card"><h2 className="text-lg font-semibold">Post-test analysis — {title}</h2>
        <p className="mt-1 text-3xl font-bold">{r.correct}/{r.total} <span className={pct >= 70 ? 'text-ok' : pct >= 40 ? 'text-warn' : 'text-bad'}>({pct}%)</span></p>
        <p className="sub">Time used {fmtTime(r.seconds)} of {fmtTime(r.limit)}. Wrong/skipped questions were added to your Error Notebook.</p></section>
      <section className="card"><h3 className="font-semibold">By section</h3>
        <table className="mt-2 w-full text-sm"><thead><tr className="text-left text-muted"><th>Section</th><th>Score</th><th>Time used / allowed</th></tr></thead><tbody>
          {secs.map((s, n) => { const its = r.items.filter((it) => qMap.get(it.qid)!.s === n); const c = its.filter((x) => x.correct).length;
            return <tr key={s.name} className="border-t border-line"><td className="py-1">{s.name}</td><td>{c}/{its.length} ({Math.round((c / its.length) * 100)}%)</td><td>{fmtTime(st[n] ?? 0)} / {fmtTime(s.minutes * 60)}</td></tr>; })}</tbody></table></section>
      <section className="card"><h3 className="font-semibold">By topic (weakest first)</h3>
        <table className="mt-2 w-full text-sm"><thead><tr className="text-left text-muted"><th>Topic</th><th>Accuracy</th><th>Time vs estimate</th></tr></thead><tbody>
          {topics.map((t) => <tr key={t.t} className="border-t border-line"><td className="py-1">{t.t}</td><td className={t.acc < 0.5 ? 'text-bad' : ''}>{t.c}/{t.n} ({Math.round(t.acc * 100)}%)</td><td>{t.secs}s / ~{t.est}s</td></tr>)}</tbody></table></section>
      <section className="card"><h3 className="font-semibold">What to skip next time</h3>
        {skip.length === 0 ? <p className="sub mt-1">No clear time-sinks: you did not burn excess time on questions you missed.</p> :
          <ul className="mt-1 list-disc space-y-1 pl-5 text-sm">{skip.map((x) => <li key={x.q.id}><strong>{x.q.topic}</strong> ({x.q.difficulty}) — spent {x.it.secs}s vs ~{x.q.estimatedSeconds}s and still missed it. Park it after 1 pass; return only if time is left.</li>)}</ul>}
        {topics.filter((t) => t.acc < 0.5).length > 0 && <p className="mt-2 text-sm">Revise first: {topics.filter((t) => t.acc < 0.5).map((t) => t.t).join(', ')}.</p>}</section>
      <section className="card"><h3 className="font-semibold">Question review</h3>
        <ol className="mt-2 space-y-2">{flat.map(({ q }, n) => { const it = r.items[n]; return (
          <li key={q.id}><details className="rounded-lg border border-line"><summary className="flex gap-2 px-3 py-2 text-sm"><span className={it.correct ? 'font-bold text-ok' : 'font-bold text-bad'}>{it.correct ? '✓' : it.skipped ? '–' : '✗'}</span><span>Q{n + 1} · {q.topic}</span><span className="ml-auto text-xs text-muted">{it.secs}s / ~{q.estimatedSeconds}s</span></summary>
            <div className="space-y-2 border-t border-line px-3 py-2 text-sm"><H html={q.questionHtml} />{q.data && <Chart data={q.data} />}
              {q.type === 'mcq' ? <p>Correct: <strong>{String.fromCharCode(65 + q.correctIndex!)}</strong>; yours: <strong>{it.given === undefined ? 'skipped' : String.fromCharCode(65 + Number(it.given))}</strong></p> : <p>Correct: <strong>{String(q.answer)}</strong>; yours: <strong>{it.given ?? 'skipped'}</strong></p>}
              <ol className="ml-5 list-decimal">{q.stepsHtml.map((x, k) => <li key={k} className="mdhtml" dangerouslySetInnerHTML={{ __html: x }} />)}</ol></div></details></li>); })}</ol></section>
      <button className="btn btn-primary" onClick={start}>Retake mock</button>
    </div>);
}
