import { usePlatform } from '../lib/storage-platform';
import { url } from '../lib/base';
import { Trend } from './shared';
export default function InterviewList({ items }: { items: { id: string; title: string; kind: string; minutes: number; n: number }[] }) {
  const plat = usePlatform();
  if (!items.length) return <p className="card">No mock interviews available yet.</p>;
  return (
    <ul className="grid gap-3 sm:grid-cols-2">{items.map((m) => { const runs = plat.miRuns[m.id] ?? []; return (
      <li key={m.id} className="card"><a href={url(`interviews/${m.id}/`)} className="font-semibold no-underline">{m.title}</a>
        <p className="text-xs text-muted">{m.kind} · {m.n} questions · ~{m.minutes} min</p>
        <div className="mt-2"><Trend runs={runs} /></div></li>); })}</ul>);
}
