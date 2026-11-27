import { useMemo, useState } from 'react';
import { useCards } from '../lib/useBank';
import { useStore } from '../lib/useStore';
import { isDue, review, ymd, type Grade } from '../lib/sm2';
import { update, saveCardCount } from '../lib/storage';
import type { PCard } from '../lib/types';

const SEC_PER_CARD = 10;
export default function Flashcards() {
  const cards = useCards();
  const store = useStore();
  const [deck, setDeck] = useState('all');
  const [mod, setMod] = useState('all');
  const [budget, setBudget] = useState(20);
  const [queue, setQueue] = useState<string[] | null>(null);
  const [flip, setFlip] = useState(false);
  const [reviewed, setReviewed] = useState(0);
  const today = ymd();

  const filtered = useMemo(() => (cards ?? []).filter((c) => (deck === 'all' || c.deck === deck) && (mod === 'all' || c.module === mod)), [cards, deck, mod]);
  const mods = useMemo(() => [...new Set((cards ?? []).map((c) => c.module))].sort((a, b) => parseInt(a.slice(1)) - parseInt(b.slice(1))), [cards]);
  const due = filtered.filter((c) => store.cards[c.id] && isDue(store.cards[c.id], today));
  const fresh = filtered.filter((c) => !store.cards[c.id]);
  const cap = Math.floor((budget * 60) / SEC_PER_CARD);
  const todays = useMemo(() => {
    const pr = { P0: 0, P1: 1, P2: 2 } as const;
    const d = [...due].sort((a, b) => store.cards[a.id].due.localeCompare(store.cards[b.id].due) || pr[a.priority] - pr[b.priority]);
    const f = [...fresh].sort((a, b) => pr[a.priority] - pr[b.priority]);
    return [...d, ...f].slice(0, cap);
  }, [due.length, fresh.length, cap, deck, mod, cards]); // eslint-disable-line

  if (!cards) return <p className="sub">Loading cards…</p>;
  if (cards.length === 0) return <p className="sub">No flashcards available yet.</p>;
  const byId = new Map(cards.map((c) => [c.id, c] as [string, PCard]));

  const start = () => { setQueue(todays.map((c) => c.id)); setFlip(false); setReviewed(0); };
  const grade = (g: Grade) => {
    if (!queue) return; const id = queue[0];
    update((s) => { s.cards[id] = review(s.cards[id], g, ymd()); });
    saveCardCount(1); setReviewed((n) => n + 1);
    const rest = queue.slice(1);
    setQueue(g === 0 ? [...rest, id] : rest); setFlip(false);
  };

  const sel = 'input !w-auto';
  return (
    <div>
      <div className="card mb-4 flex flex-wrap items-end gap-3 text-sm">
        <label>Deck<br /><select className={sel} value={deck} onChange={(e) => { setDeck(e.target.value); setQueue(null); }}>
          {['all', 'concept', 'formula', 'numbers'].map((d) => <option key={d}>{d}</option>)}</select></label>
        <label>Module<br /><select className={sel} value={mod} onChange={(e) => { setMod(e.target.value); setQueue(null); }}>
          <option>all</option>{mods.map((m) => <option key={m}>{m}</option>)}</select></label>
        <label>Time budget<br /><select className={sel} value={budget} onChange={(e) => { setBudget(+e.target.value); setQueue(null); }}>
          {[10, 20, 30, 45].map((m) => <option key={m} value={m}>{m} min (≤{(m * 60) / SEC_PER_CARD} cards)</option>)}</select></label>
        <p className="ml-auto text-muted"><strong className="text-fg">{due.length}</strong> due · <strong className="text-fg">{fresh.length}</strong> new · {filtered.length} in filter</p>
      </div>

      {queue === null && (
        <div className="card text-center">
          <p className="mb-1 text-lg font-semibold">Today's queue: {todays.length} card{todays.length === 1 ? '' : 's'}</p>
          <p className="sub mb-3">About {Math.ceil((todays.length * SEC_PER_CARD) / 60)} min. Due reviews first, then new cards (P0 before P1/P2).</p>
          <button className="btn btn-primary" onClick={start} disabled={todays.length === 0}>{todays.length ? 'Start review' : 'Nothing due — all caught up'}</button>
        </div>)}

      {queue !== null && queue.length === 0 && (
        <div className="card text-center"><p className="text-lg font-semibold">Session complete — {reviewed} reviews.</p>
          <button className="btn mt-3" onClick={() => setQueue(null)}>Back</button></div>)}

      {queue !== null && queue.length > 0 && (() => {
        const c = byId.get(queue[0])!;
        return (
          <div>
            <p className="mb-2 text-sm text-muted">{queue.length} left · {c.deck} · {c.topic} · <span className={`tag tag-${c.priority}`}>{c.priority}</span></p>
            <div className="card min-h-48">
              <p className="text-xs font-bold uppercase text-muted">Front</p>
              <div className="mdhtml prose" dangerouslySetInnerHTML={{ __html: c.frontHtml }} />
              {flip && <><hr className="my-3 border-line" /><p className="text-xs font-bold uppercase text-ok">Back</p>
                <div className="mdhtml prose" dangerouslySetInnerHTML={{ __html: c.backHtml }} /></>}
            </div>
            <div className="mt-3 flex flex-wrap gap-2">
              {!flip ? <button className="btn btn-primary" onClick={() => setFlip(true)} autoFocus>Show answer (Space)</button> : (
                <>{([['Again', 0], ['Hard', 1], ['Good', 2], ['Easy', 3]] as const).map(([l, g]) => (
                  <button key={l} className="btn" onClick={() => grade(g)}>{l} <span className="text-xs text-muted">({g + 1})</span></button>))}</>)}
            </div>
            <Keys flip={flip} setFlip={setFlip} grade={grade} />
          </div>);
      })()}
    </div>
  );
}

import { useEffect } from 'react';
function Keys({ flip, setFlip, grade }: { flip: boolean; setFlip: (b: boolean) => void; grade: (g: Grade) => void }) {
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.tagName === 'INPUT' || (e.target as HTMLElement)?.tagName === 'SELECT') return;
      if (e.code === 'Space' && !flip) { e.preventDefault(); setFlip(true); }
      else if (flip && '1234'.includes(e.key) && e.key.length === 1) grade((+e.key - 1) as Grade);
    };
    window.addEventListener('keydown', h); return () => window.removeEventListener('keydown', h);
  });
  return null;
}
