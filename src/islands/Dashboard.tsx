import { useEffect, useMemo, useState } from 'react';
import type { Plan, PlanDay } from '../lib/types';
import { useStore } from '../lib/useStore';
import { useCards } from '../lib/useBank';
import { isDue, ymd, addDays } from '../lib/sm2';
import { streak, topicStats, revisionsDue, togglePlan, markRevision } from '../lib/storage';
import { blockHref, pickDay, replanDay } from '../lib/planlib';
import { EodTest, EodReview } from './EodTest';

interface Lsn { id: string; title: string; module: string; priority: string; estMinutes: number; ready: boolean }
interface Mod { id: string; title: string; lessons: Lsn[] }
interface Props { modules: Mod[]; plan: Plan; mockIds: string[]; caseIds?: string[]; oa: string; interview: string; base: string }

function useNow() { const [n, setN] = useState<number | null>(null); useEffect(() => { setN(Date.now()); const t = setInterval(() => setN(Date.now()), 30000); return () => clearInterval(t); }, []); return n; }
function Countdown({ label, at, now }: { label: string; at: string; now: number | null }) {
  const diff = now === null ? null : new Date(at).getTime() - now;
  let body = '…';
  if (diff !== null) {
    if (diff <= 0) body = 'Done / started';
    else { const m = Math.floor(diff / 60000); body = `${Math.floor(m / 1440)}d ${Math.floor((m % 1440) / 60)}h ${m % 60}m`; }
  }
  return (
    <div className="card flex-1">
      <p className="text-xs font-bold uppercase text-muted">{label}</p>
      <p className="text-2xl font-bold tabular-nums" aria-live="off">{body}</p>
      <p className="text-xs text-muted">{new Date(at).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short', timeZone: 'Asia/Kolkata' })} IST</p>
    </div>);
}
const Bar = ({ pct, color = 'var(--accent)' }: { pct: number; color?: string }) => (
  <div className="h-2 w-full overflow-hidden rounded bg-surface2" role="progressbar" aria-valuenow={Math.round(pct)} aria-valuemin={0} aria-valuemax={100}><div className="h-full rounded" style={{ width: `${Math.min(100, pct)}%`, background: color }} /></div>);

export default function Dashboard({ modules, plan, mockIds, caseIds = [], oa, interview }: Props) {
  const store = useStore();
  const cards = useCards();
  const now = useNow();
  const today = ymd();
  const hours = store.settings.hours;
  const flat = modules.flatMap((m) => m.lessons);
  const readyIds = flat.filter((l) => l.ready).map((l) => l.id);
  const day: PlanDay | null = pickDay(plan, today);
  const rp = day ? replanDay(plan, day, hours, store.plan, today, store.ext.replanBaseline) : null;
  const blocks = rp?.blocks ?? [];
  const carried = rp?.carried ?? [];
  const href = (b: any) => blockHref(b, readyIds, mockIds, caseIds);
  const nextBlock = blocks.find((b) => b.priority === 'P0' && !store.plan[b.id] && !['fixed', 'test'].includes(b.kind)) ?? blocks.find((b) => !store.plan[b.id] && b.kind !== 'break');

  // readiness
  const readyMin = flat.filter((l) => l.ready).reduce((a, l) => a + l.estMinutes, 0) || 1;
  const doneMin = flat.filter((l) => l.ready && store.lessonsDone[l.id]).reduce((a, l) => a + l.estMinutes, 0);
  const att = Object.values(store.attempts);
  const nAtt = att.reduce((a, x) => a + x.n, 0);
  const acc = nAtt ? att.reduce((a, x) => a + x.correct, 0) / nAtt : 0;
  const mature = Object.values(store.cards).filter((c) => c.reps >= 2).length;
  const flashScore = cards && cards.length ? Math.min(1, mature / cards.length) : 0;
  const readiness = Math.round((0.4 * (doneMin / readyMin) + 0.4 * acc + 0.2 * flashScore) * 100);

  const weak = useMemo(() => topicStats(store).filter((t) => t.n >= 1).sort((a, b) => a.acc - b.acc).slice(0, 5), [store.attempts]);
  const dueCards = cards ? cards.filter((c) => store.cards[c.id] && isDue(store.cards[c.id], today)).length : 0;
  const newCards = cards ? cards.filter((c) => !store.cards[c.id]).length : 0;
  const revs = revisionsDue(store, today);
  const st = streak(store);
  const heat = (plan.days.length ? plan.days.map((d) => d.date) : Array.from({ length: 13 }, (_, i) => addDays(today, i - 12)));
  const lessonTitle = (id: string) => flat.find((l) => l.id === id)?.title ?? id;
  const base = (import.meta.env.BASE_URL || '/').replace(/\/?$/, '/');

  const Row = ({ b, dayNo }: { b: any; dayNo?: number }) => {
    const h = href(b); const on = !!store.plan[b.id];
    return (
      <li className="flex items-start gap-2 py-1.5">
        <input id={`b-${b.id}`} type="checkbox" className="mt-1 h-4 w-4" checked={on} onChange={() => togglePlan(b.id)} />
        <label htmlFor={`b-${b.id}`} className={`flex-1 text-sm ${on ? 'text-muted line-through' : ''}`}>
          <span className="font-mono text-xs text-muted">{b.startAt ?? ''}{dayNo ? `D${dayNo}` : ''}</span> {b.title} <span className="text-xs text-muted">· {b.mins ?? b.minutes}m</span>
        </label>
        {b.priority && <span className={`tag tag-${b.priority}`}>{b.priority}</span>}
        {h && <a href={h} className="btn !min-h-0 !py-0.5 text-xs no-underline">Open</a>}
      </li>);
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-col gap-3 sm:flex-row"><Countdown label="Online assessment" at={oa} now={now} /><Countdown label="Interview" at={interview} now={now} /></div>

      {nextBlock && (
        <section className="card border-accent/50 bg-accentsoft" aria-label="Next best action">
          <p className="text-xs font-bold uppercase text-accent">Next best action</p>
          <p className="text-lg font-semibold">{nextBlock.title} <span className="text-sm font-normal text-muted">· {(nextBlock as any).mins ?? nextBlock.minutes} min</span></p>
          <div className="mt-2">{href(nextBlock) ? <a className="btn btn-primary no-underline" href={href(nextBlock)!}>Start</a> : <span className="sub">Do this block, then tick it off below.</span>}</div>
        </section>)}

      <div className="grid gap-5 lg:grid-cols-3">
        <section className="card lg:col-span-2" aria-label="Today's plan">
          <div className="flex flex-wrap items-baseline gap-2"><h2 className="text-lg font-semibold">Today's plan</h2>
            {day && <span className="text-sm text-muted">Day {day.day} · {day.weekday} {day.date}{day.date !== today ? ' (showing nearest plan day)' : ''} · {hours}h mode</span>}</div>
          {day && <p className="sub">{day.theme}</p>}
          {!day && <p className="sub mt-2">Plan data not loaded yet.</p>}
          {rp && (rp.carried.length > 0 || rp.dropped.length > 0) && <div className="mt-2 rounded-lg border border-warn/50 bg-warnsoft p-2 text-sm">
            {rp.carried.length > 0 && <p><strong>Carried over (P0, never dropped):</strong> {rp.carried.map((b) => `${b.title} (D${b.carriedFrom})`).join('; ')}</p>}
            {rp.dropped.length > 0 && <p><strong>Dropped to fit {hours}h:</strong> {rp.dropped.map((b) => `${b.title} [${b.priority}]`).join('; ')}</p>}
            {rp.overflow > 0 && <p className="text-bad">P0 work exceeds the day by {rp.overflow} min: start earlier or switch to a longer day.</p>}
            <a href={`${base}roadmap/`} className="underline">Manage in Roadmap</a></div>}
          <ul className="mt-2 divide-y divide-line">{blocks.filter((b) => b.kind !== 'break').map((b) => <Row key={b.id} b={b} dayNo={(b as any).carriedFrom} />)}</ul>
          {day && <><EodTest day={day} /><EodReview date={day.date} /></>}
          <div className="mt-3 flex flex-wrap gap-2 text-sm"><a className="btn no-underline" href={`${base}review/#morning`}>☀ Morning plan (5 min)</a><a className="btn no-underline" href={`${base}review/#evening`}>🌙 End-of-day review</a><a className="btn no-underline" href={`${base}focus/`}>🎯 Focus tools</a></div>
        </section>

        <div className="space-y-5">
          <section className="card" aria-label="Readiness">
            <p className="text-xs font-bold uppercase text-muted">Readiness score</p>
            <p className="text-4xl font-bold">{readiness}<span className="text-lg text-muted">/100</span></p>
            <p className="sub">Lessons {Math.round((doneMin / readyMin) * 100)}% · Quiz accuracy {Math.round(acc * 100)}% · Flashcards {Math.round(flashScore * 100)}%</p>
            <p className="mt-1 text-xs text-muted">Weights 40 / 40 / 20. Based on lessons that exist so far.</p>
          </section>
          <section className="card" aria-label="Streak and flashcards">
            <p><strong className="text-2xl">{st}</strong> day streak 🔥</p>
            <p className="mt-2 text-sm">Flashcards: <strong>{dueCards}</strong> due{cards ? <>, <strong>{newCards}</strong> new</> : ''}.</p>
            <a className="btn btn-primary mt-2 no-underline" href={`${base}flashcards/`}>Review cards</a>
          </section>
        </div>
      </div>

      <div className="grid gap-5 lg:grid-cols-2">
        <section className="card" aria-label="Study hours heatmap">
          <h2 className="mb-2 text-lg font-semibold">Study hours</h2>
          <div className="flex flex-wrap gap-1.5">{heat.map((d, i) => {
            const m = store.minutes[d] ?? 0; const r = Math.min(1, m / (hours * 60));
            return <div key={d} className="flex h-12 w-12 flex-col items-center justify-center rounded text-[10px] text-fg" title={`${d}: ${Math.round(m)} min`}
              style={{ background: m ? `color-mix(in srgb, var(--ok) ${20 + r * 70}%, var(--surface))` : 'var(--surface2)', outline: d === today ? '2px solid var(--accent)' : undefined }}>
              <span className="text-muted">D{i + 1}</span><span className="font-semibold">{(m / 60).toFixed(1)}h</span></div>; })}</div>
          <p className="mt-1 text-xs text-muted">Counted while a page is open and active.</p>
        </section>
        <section className="card" aria-label="Weak topics">
          <h2 className="mb-2 text-lg font-semibold">Weak topics</h2>
          {weak.length === 0 ? <p className="sub">Take a quiz or practice questions to see your weakest topics.</p> :
            <ul className="space-y-2">{weak.map((t) => <li key={t.topic} className="text-sm"><div className="flex justify-between"><span>{t.topic}</span><span className="text-muted">{Math.round(t.acc * 100)}% of {t.n}</span></div><Bar pct={t.acc * 100} color={t.acc < 0.5 ? 'var(--bad)' : 'var(--warn)'} /></li>)}</ul>}
        </section>
        <section className="card" aria-label="Revision due">
          <h2 className="mb-2 text-lg font-semibold">Revision due (D+1 / D+3 / D+7)</h2>
          {revs.length === 0 ? <p className="sub">Nothing due. Finish a lesson (Mark as complete) to schedule revisions.</p> :
            <ul className="space-y-1.5">{revs.map((r) => <li key={r.key} className="flex items-center gap-2 text-sm"><span className="tag">D+{r.offset}</span>
              <a href={`${base}learn/${r.lesson}/`}>{lessonTitle(r.lesson)}</a><button className="btn ml-auto !min-h-0 !py-0.5 text-xs" onClick={() => markRevision(r.key)}>Revised</button></li>)}</ul>}
        </section>
        <section className="card" aria-label="Module progress">
          <h2 className="mb-2 text-lg font-semibold">Progress by module</h2>
          <ul className="space-y-2">{modules.map((m) => { const ready = m.lessons.filter((l) => l.ready); const done = ready.filter((l) => store.lessonsDone[l.id]).length;
            return <li key={m.id} className="text-sm"><div className="flex justify-between"><span><span className="text-muted">{m.id.toUpperCase()}</span> {m.title}</span><span className="text-muted">{done}/{ready.length} ready · {m.lessons.length} total</span></div>
              <Bar pct={ready.length ? (done / ready.length) * 100 : 0} /></li>; })}</ul>
          {modules.length === 0 && <p className="sub">Curriculum not loaded yet.</p>}
        </section>
      </div>
    </div>
  );
}
