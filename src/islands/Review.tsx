import { useEffect, useState } from 'react';
import type { Plan } from '../lib/types';
import { useStore } from '../lib/useStore';
import { useCards } from '../lib/useBank';
import { addDays, isDue, ymd } from '../lib/sm2';
import { markRevision, revisionsDue, saveEod, setExt, togglePlan } from '../lib/storage';
import { blockHref, pickDay, replanDay } from '../lib/planlib';

interface Props { plan: Plan; readyIds: string[]; mockIds: string[]; caseIds?: string[]; titles: Record<string, string>; base: string }

export default function Review({ plan, readyIds, mockIds, caseIds = [], titles, base }: Props) {
  const store = useStore(); const cards = useCards();
  const today = ymd(); const hours = store.settings.hours;
  const day = pickDay(plan, today);
  const rp = day ? replanDay(plan, day, hours, store.plan, today, store.ext.replanBaseline) : null;
  const blocks = (rp?.blocks ?? []).filter((b) => b.kind !== 'break');
  const top3 = blocks.filter((b) => b.priority === 'P0' && !['fixed', 'test'].includes(b.kind) && !store.plan[b.id]).slice(0, 3);
  const dueCards = cards ? cards.filter((c) => store.cards[c.id] && isDue(store.cards[c.id], today)).length : 0;
  const newCards = cards ? cards.filter((c) => !store.cards[c.id]).length : 0;
  const revs = revisionsDue(store, today);
  const upcoming = Object.entries(store.lessonsDone).flatMap(([id, ts]) => [1, 3, 7].map((o) => ({ id, o, due: addDays(ymd(new Date(ts)), o) })))
    .filter((r) => r.due > today && r.due <= addDays(today, 7)).sort((a, b) => a.due.localeCompare(b.due));
  const href = (b: any) => blockHref(b, readyIds, mockIds, caseIds);
  const cur = store.eod.find((e) => e.date === today);
  const [f, setF] = useState({ learned: cur?.learned ?? '', formulas: cur?.formulas ?? '', fix: cur?.fix ?? '' });
  const [saved, setSaved] = useState(false);
  useEffect(() => {
    if (cur) setF({ learned: cur.learned, formulas: cur.formulas, fix: cur.fix });
  }, [cur?.ts]);

  return (
    <div className="space-y-6">
      <section id="morning" className="card scroll-mt-20" aria-label="Morning plan">
        <h2 className="text-xl font-semibold">☀ Morning plan <span className="text-sm font-normal text-muted">(5 minutes)</span></h2>
        {day ? <p className="sub">Day {day.day} · {day.weekday} {day.date} · {hours}h · {day.theme}</p> : <p className="sub">Plan not loaded.</p>}
        {rp && (rp.carried.length > 0 || rp.dropped.length > 0) && <p className="mt-2 rounded bg-warnsoft px-2 py-1 text-sm">{rp.carried.length > 0 && <>Carried over: {rp.carried.map((b) => b.title).join('; ')}. </>}{rp.dropped.length > 0 && <>Dropped to fit {hours}h: {rp.dropped.map((b) => b.title).join('; ')}.</>}</p>}
        <h3 className="mt-3 font-semibold">Top 3 must-do (P0)</h3>
        {top3.length === 0 ? <p className="sub">All P0 blocks done. Use the time for weak topics and the Error Notebook.</p> :
          <ol className="mt-1 list-decimal space-y-1 pl-5 text-sm">{top3.map((b) => <li key={b.id}>{b.title} <span className="text-muted">· {b.mins} min</span> {href(b) && <a href={href(b)!}>Open</a>}</li>)}</ol>}
        <h3 className="mt-3 font-semibold">Today's blocks</h3>
        <ul className="divide-y divide-line">{blocks.map((b) => <li key={b.id} className="flex items-center gap-2 py-1 text-sm">
          <input type="checkbox" checked={!!store.plan[b.id]} onChange={() => togglePlan(b.id)} aria-label={`Done: ${b.title}`} />
          <span className="w-12 font-mono text-xs text-muted">{b.startAt}</span><span className={store.plan[b.id] ? 'text-muted line-through' : ''}>{b.title}</span>
          <span className="ml-auto text-xs text-muted">{b.mins}m</span>{b.priority && <span className={`tag tag-${b.priority}`}>{b.priority}</span>}</li>)}</ul>
        <div className="mt-3 grid gap-3 sm:grid-cols-2 text-sm">
          <div className="rounded-lg border border-line p-3"><strong>Flashcards</strong><p>{cards ? `${dueCards} due, ${newCards} new` : '…'}</p><a className="btn mt-1 no-underline" href={`${base}flashcards/`}>Review cards</a></div>
          <div className="rounded-lg border border-line p-3"><strong>Revision due</strong>
            {revs.length === 0 ? <p className="text-muted">Nothing due.</p> : <ul className="mt-1 space-y-1">{revs.map((r) => <li key={r.key} className="flex items-center gap-2"><span className="tag">D+{r.offset}</span><a href={`${base}learn/${r.lesson}/`}>{titles[r.lesson] ?? r.lesson}</a><button className="btn ml-auto !min-h-0 !py-0.5 text-xs" onClick={() => markRevision(r.key)}>Revised</button></li>)}</ul>}</div></div>
        <button className="btn btn-primary mt-3" onClick={() => setExt('focus', true)}>Start day in focus mode</button>
      </section>

      <section id="evening" className="card scroll-mt-20" aria-label="End-of-day review">
        <h2 className="text-xl font-semibold">🌙 End-of-day review</h2>
        <form className="mt-2 space-y-3 text-sm" onSubmit={(e) => { e.preventDefault(); saveEod({ date: today, ...f }); setSaved(true); }}>
          <label className="block font-medium">What I learned<textarea className="input mt-1 min-h-20" value={f.learned} onChange={(e) => setF({ ...f, learned: e.target.value })} /></label>
          <label className="block font-medium">3 formulas to remember<textarea className="input mt-1 min-h-20" value={f.formulas} onChange={(e) => setF({ ...f, formulas: e.target.value })} /></label>
          <label className="block font-medium">What I'll fix tomorrow<textarea className="input mt-1 min-h-20" value={f.fix} onChange={(e) => setF({ ...f, fix: e.target.value })} /></label>
          <button className="btn btn-primary" type="submit">Save review for {today}</button>{saved && <span role="status" className="ml-2 text-ok">Saved.</span>}
        </form>
        <h3 className="mt-5 font-semibold">History</h3>
        {store.eod.length === 0 ? <p className="sub">No reviews saved yet.</p> :
          <ul className="mt-1 space-y-2">{[...store.eod].sort((a, b) => b.date.localeCompare(a.date)).map((e) => <li key={e.date}><details className="rounded-lg border border-line px-3 py-2 text-sm"><summary className="font-medium">{e.date}</summary>
            <p className="mt-1 whitespace-pre-wrap"><strong>Learned:</strong> {e.learned || '—'}</p><p className="whitespace-pre-wrap"><strong>Formulas:</strong> {e.formulas || '—'}</p><p className="whitespace-pre-wrap"><strong>Fix tomorrow:</strong> {e.fix || '—'}</p></details></li>)}</ul>}
      </section>

      <section className="card" aria-label="Revision list">
        <h2 className="text-xl font-semibold">Revision list (D+1 / D+3 / D+7)</h2>
        <p className="sub">Built automatically from lessons you mark complete.</p>
        <h3 className="mt-2 font-semibold">Due now</h3>
        {revs.length === 0 ? <p className="sub">None.</p> : <ul className="text-sm">{revs.map((r) => <li key={r.key} className="py-0.5"><span className="tag mr-2">D+{r.offset}</span><a href={`${base}learn/${r.lesson}/`}>{titles[r.lesson] ?? r.lesson}</a> <span className="text-muted">(due {r.due})</span></li>)}</ul>}
        <h3 className="mt-2 font-semibold">Coming up (next 7 days)</h3>
        {upcoming.length === 0 ? <p className="sub">None.</p> : <ul className="text-sm">{upcoming.map((r) => <li key={r.id + r.o} className="py-0.5"><span className="tag mr-2">D+{r.o}</span>{titles[r.id] ?? r.id} <span className="text-muted">on {r.due}</span></li>)}</ul>}
      </section>
    </div>);
}
