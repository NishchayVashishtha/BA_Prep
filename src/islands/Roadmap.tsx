import type { Plan } from '../lib/types';
import { useStore } from '../lib/useStore';
import { setSettings, togglePlan, setExt } from '../lib/storage';
import { blockHref, dayDone, replanDay } from '../lib/planlib';
import { pickDay } from '../lib/planlib';
import { ymd } from '../lib/sm2';
import { EodReview, EodTest } from './EodTest';

export default function Roadmap({ plan, readyIds, mockIds, caseIds = [], reserve = [] }: { plan: Plan; readyIds: string[]; mockIds: string[]; caseIds?: string[]; reserve?: { id: string; title: string; kind: string; href?: string | null }[] }) {
  const store = useStore();
  const hours = store.settings.hours; const today = ymd();
  const ev = plan.events ?? [];
  const curDay = plan.days.find((x) => x.date >= today)?.day ?? plan.days[plan.days.length - 1]?.day;
  if (!plan.days.length) return <p className="sub">Plan data not loaded yet.</p>;
  return (
    <div>
      <div className="card mb-4 flex flex-wrap items-center gap-3 text-sm">
        <span className="font-semibold">Daily hours</span>
        <div role="group" aria-label="Study hours per day" className="flex gap-1">
          {([6, 8, 10] as const).map((h) => <button key={h} className={`btn !py-1 ${hours === h ? 'btn-primary' : ''}`} aria-pressed={hours === h} onClick={() => setSettings({ hours: h })}>{h}h</button>)}
        </div>
        <span className="text-muted">Study blocks rescale proportionally from the {plan.baseHours}h base; fixed blocks, tests and events keep their length. P0 is never dropped.</span>
      </div>
      {ev.length > 0 && <ul className="mb-4 flex flex-wrap gap-2 text-xs">{ev.map((e) => <li key={e.id} className="tag">{e.label}: {new Date(e.start).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short', timeZone: 'Asia/Kolkata' })}</li>)}</ul>}
      <ol className="space-y-4">
        {plan.days.map((d) => {
          const activeDate = pickDay(plan, today)!.date; const baseline: string | undefined = store.ext.replanBaseline;
          const rp = replanDay(plan, d, hours, store.plan, activeDate, baseline); const bl = rp.blocks; const { done, total } = dayDone(d, store.plan);
          const past = d.date < today; const isToday = d.date === today;
          const missed = past ? d.blocks.filter((b) => b.priority === 'P0' && !['fixed', 'test', 'event', 'break'].includes(b.kind) && !store.plan[b.id]).length : 0;
          return (
            <li key={d.day} id={`day-${d.day}`} className={`card scroll-mt-16 ${isToday ? 'border-accent' : ''}`}>
              <details open={d.day === curDay}>
                <summary className="flex flex-wrap items-center gap-2">
                  <span className="text-lg font-semibold">Day {d.day}</span><span className="text-sm text-muted">{d.weekday} {d.date}</span>
                  {isToday && <span className="tag bg-accentsoft text-accent">today</span>}
                  <span className="text-sm">{d.theme}</span>
                  <span className="ml-auto text-xs text-muted">{done}/{total} done{missed ? ` · ${missed} P0 carried over` : ''}</span>
                </summary>
                {(rp.carried.length > 0 || rp.dropped.length > 0 || (rp.active && baseline)) && (
                  <div className="mt-3 rounded-lg border border-warn/50 bg-warnsoft p-2 text-sm" aria-label="Re-planner">
                    <p className="text-xs font-bold uppercase text-warn">Re-planner ({hours}h budget · {rp.used} of {rp.budget} min used)</p>
                    {rp.carried.length > 0 && <p><strong>Carried over (P0, never dropped):</strong> {rp.carried.map((b) => `${b.title} (from D${b.carriedFrom})`).join('; ')}</p>}
                    {rp.dropped.length > 0 && <p><strong>Dropped (P2 first, then P1):</strong> {rp.dropped.map((b) => `${b.title} [${b.priority}]`).join('; ')}</p>}
                    {rp.overflow > 0 && <p className="text-bad">P0 work exceeds the budget by {rp.overflow} min.</p>}
                    <div className="mt-1 flex gap-2">
                      {rp.carried.length > 0 && <button className="btn !py-0.5 text-xs" onClick={() => setExt('replanBaseline', today)}>Reset: forget carry-over</button>}
                      {baseline && <button className="btn !py-0.5 text-xs" onClick={() => setExt('replanBaseline', undefined)}>Restore carry-over (baseline {baseline})</button>}
                    </div>
                  </div>)}
                <ul className="mt-3 divide-y divide-line">
                  {bl.map((b) => { const h = blockHref(b, readyIds, mockIds, caseIds); const ts = store.plan[b.id];
                    return (
                      <li key={b.id} className={`flex flex-wrap items-start gap-2 py-2 ${b.kind === 'break' ? 'opacity-60' : ''}`}>
                        <input id={`rb-${b.id}`} type="checkbox" className="mt-1 h-4 w-4" checked={!!ts} onChange={() => togglePlan(b.id)} aria-label={`Mark done: ${b.title}`} />
                        <span className="w-12 font-mono text-xs text-muted">{b.startAt}</span>
                        {(b as any).carriedFrom && <span className="tag bg-warnsoft text-warn">carried D{(b as any).carriedFrom}</span>}
                        <div className="min-w-0 flex-1 text-sm"><span className={ts ? 'text-muted line-through' : ''}>{b.title}</span> <span className="text-xs text-muted">· {b.mins} min · {b.kind}</span>
                          {ts && <span className="ml-2 text-xs text-ok">✓ {new Date(ts).toLocaleString('en-IN', { dateStyle: 'short', timeStyle: 'short' })}</span>}</div>
                        {b.priority && <span className={`tag tag-${b.priority}`}>{b.priority}</span>}
                        {h && <a href={h} className="btn !min-h-0 !py-0.5 text-xs no-underline">Open</a>}
                      </li>); })}
                </ul>
                <EodTest day={d} />
                <EodReview date={d.date} />
              </details>
            </li>);
        })}
      </ol>
      {reserve.length > 0 && <details className="card mt-4"><summary className="font-semibold">Reserve ({reserve.length}) — not scheduled; use spare time</summary>
        <ul className="mt-2 columns-1 text-sm sm:columns-2">{reserve.map((r) => <li key={r.id} className="py-0.5">{r.href ? <a href={r.href}>{r.title}</a> : r.title} <span className="text-xs text-muted">· {r.kind}</span></li>)}</ul></details>}
    </div>
  );
}
