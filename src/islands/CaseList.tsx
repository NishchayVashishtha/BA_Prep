import { useState } from 'react';
import { usePlatform } from '../lib/storage-platform';
import { url } from '../lib/base';

interface Item { id: string; title: string; type: string; difficulty: string; minutes: number; days: number[]; priority: string }
const uniq = (a: string[]) => [...new Set(a)];
export default function CaseList({ items }: { items: Item[] }) {
  const plat = usePlatform();
  const [type, setType] = useState('all'); const [diff, setDiff] = useState('all'); const [day, setDay] = useState('all');
  const days = uniq(items.flatMap((i) => i.days.map(String))).sort((a, b) => +a - +b);
  const list = items.filter((i) => (type === 'all' || i.type === type) && (diff === 'all' || i.difficulty === diff) && (day === 'all' || i.days.map(String).includes(day)));
  const sel = (label: string, v: string, set: (s: string) => void, opts: string[]) => (
    <label className="text-sm">{label} <select className="input !w-auto" value={v} onChange={(e) => set(e.target.value)}><option value="all">All</option>{opts.map((o) => <option key={o}>{o}</option>)}</select></label>);
  if (!items.length) return <p className="card">No cases available yet.</p>;
  return (
    <div>
      <div className="mb-4 flex flex-wrap gap-3">{sel('Type', type, setType, uniq(items.map((i) => i.type)))}{sel('Difficulty', diff, setDiff, ['easy', 'medium', 'hard'])}{sel('Day', day, setDay, days)}</div>
      <ul className="grid gap-3 sm:grid-cols-2">
        {list.map((c) => { const runs = plat.caseRuns[c.id] ?? []; const best = runs.length ? Math.max(...runs.map((r) => r.total)) : null;
          return (<li key={c.id}><a href={url(`cases/${c.id}/`)} className="card block no-underline hover:bg-surface2">
            <span className="font-semibold text-fg">{c.title}</span>
            <span className="mt-1 block text-xs text-muted"><span className={`tag tag-${c.priority}`}>{c.priority}</span> {c.type} · {c.difficulty} · ~{c.minutes} min{c.days.length > 0 && ` · Day ${c.days.join(', ')}`}</span>
            {best !== null && <span className="mt-1 block text-xs text-ok">Best {best}% · {runs.length} attempt{runs.length > 1 ? 's' : ''}</span>}
          </a></li>); })}
      </ul>
      {list.length === 0 && <p className="sub">No cases match the filters.</p>}
    </div>);
}
