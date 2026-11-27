import { H } from './shared';
import { usePlatform, setCheck, resetChecklist } from '../lib/storage-platform';

interface L { id: string; title: string; whenHtml: string; items: { id: string; group: string; text: string }[] }
export default function Checklists({ lists }: { lists: L[] }) {
  const plat = usePlatform();
  if (!lists.length) return <p className="card">No checklists available yet.</p>;
  return (
    <div className="space-y-6">
      <nav className="flex flex-wrap gap-2 no-print" aria-label="Checklists">{lists.map((l) => <a key={l.id} className="btn no-underline" href={`#${l.id}`}>{l.title}</a>)}</nav>
      {lists.map((l) => {
        const st = plat.checklists[l.id] ?? {}; const done = l.items.filter((i) => st[i.id]).length;
        const groups: string[] = []; l.items.forEach((i) => { if (!groups.includes(i.group)) groups.push(i.group); });
        return (
          <section key={l.id} id={l.id} className="card scroll-mt-20" aria-label={l.title}>
            <div className="mb-2 flex flex-wrap items-center gap-2"><h2 className="text-lg font-semibold">{l.title}</h2>
              <span className="text-sm text-muted" data-testid={`prog-${l.id}`}>{done}/{l.items.length} done</span>
              <button className="btn ml-auto no-print" onClick={() => resetChecklist(l.id)}>Reset</button></div>
            <H html={l.whenHtml} className="mb-3 text-sm text-muted" />
            {groups.map((g) => (
              <div key={g} className="mb-3"><h3 className="mb-1 text-sm font-bold uppercase tracking-wide text-muted">{g}</h3>
                <ul className="space-y-1">{l.items.filter((i) => i.group === g).map((i) => (
                  <li key={i.id}><label className="flex cursor-pointer items-start gap-2 rounded px-1 py-1 hover:bg-surface2">
                    <input type="checkbox" className="mt-1 h-4 w-4" checked={!!st[i.id]} onChange={(e) => setCheck(l.id, i.id, e.target.checked)} />
                    <span className={st[i.id] ? 'text-muted line-through' : ''}>{i.text}</span></label></li>))}</ul></div>))}
          </section>);
      })}
    </div>);
}
