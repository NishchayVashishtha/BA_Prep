import { useMemo, useState } from 'react';
import { useBank } from '../lib/useBank';
import { useStore } from '../lib/useStore';
import { removeError, setErrorNote } from '../lib/storage';
import QuestionCard from './QuestionCard';

export default function ErrorNotebook() {
  const bank = useBank();
  const store = useStore();
  const [open, setOpen] = useState<string | null>(null);
  const [topic, setTopic] = useState('all');
  const byId = useMemo(() => new Map((bank ?? []).map((q) => [q.id, q])), [bank]);
  const ids = Object.keys(store.errors).filter((id) => !store.errors[id].cleared || id === open);
  const cleared = Object.keys(store.errors).filter((id) => store.errors[id].cleared && id !== open);
  if (!bank) return <p className="sub">Loading…</p>;
  const topics = [...new Set(ids.map((id) => byId.get(id)?.topic ?? store.attempts[id]?.topic).filter(Boolean))] as string[];
  const shown = ids.filter((id) => topic === 'all' || (byId.get(id)?.topic ?? store.attempts[id]?.topic) === topic).sort((a, b) => store.errors[b].ts - store.errors[a].ts);

  const row = (id: string, isCleared: boolean) => {
    const q = byId.get(id); const e = store.errors[id];
    return (
      <li key={id} className="card">
        <div className="flex flex-wrap items-center gap-2 text-sm">
          <span className="font-mono text-xs text-muted">{id}</span>
          {q && <span className="font-semibold">{q.topic}</span>}
          <span className={`tag ${e.reason === 'skipped' ? '' : 'tag-P0'}`}>{e.reason}</span>
          <span className="text-xs text-muted">{new Date(e.ts).toLocaleDateString()} · retests {e.retests}</span>
          <span className="ml-auto flex gap-2">
            {q && <button className="btn !py-1" onClick={() => setOpen(open === id ? null : id)}>{open === id ? 'Close' : 'Re-test'}</button>}
            <button className="btn !py-1" onClick={() => removeError(id)} aria-label={`Remove ${id}`}>Remove</button>
          </span>
        </div>
        {q && <div className="mdhtml mt-2 line-clamp-2 text-sm text-muted" dangerouslySetInnerHTML={{ __html: q.questionHtml }} />}
        {!q && <p className="sub mt-1">Question no longer in bank.</p>}
        <label className="mt-2 block text-sm"><span className="sr-only">Notes</span>
          <textarea className="input min-h-14 text-sm" placeholder="Why did I get this wrong? What will I do differently?" value={e.note} onChange={(ev) => setErrorNote(id, ev.target.value)} /></label>
        {open === id && q && <div className="mt-3"><QuestionCard q={q} /></div>}
        {isCleared && <p className="mt-1 text-xs text-ok">Answered correctly on re-test.</p>}
      </li>);
  };

  return (
    <div>
      <div className="mb-3 flex flex-wrap items-center gap-3 text-sm">
        <strong>{ids.length} open</strong><span className="text-muted">{cleared.length} cleared</span>
        <label className="ml-auto">Topic <select className="input !w-auto" value={topic} onChange={(e) => setTopic(e.target.value)}><option>all</option>{topics.map((t) => <option key={t}>{t}</option>)}</select></label>
      </div>
      {shown.length === 0 && <p className="card sub">No open errors. Wrong or skipped answers from practice, quizzes and mocks appear here automatically.</p>}
      <ul className="space-y-3">{shown.map((id) => row(id, false))}</ul>
      {cleared.length > 0 && <details className="mt-6"><summary className="font-semibold">Cleared ({cleared.length})</summary><ul className="mt-2 space-y-3">{cleared.map((id) => row(id, true))}</ul></details>}
    </div>
  );
}
