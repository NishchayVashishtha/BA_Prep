import { useEffect, useRef, useState } from 'react';
import Chart from './Chart';

export const H = ({ html, className = '' }: { html: string; className?: string }) =>
  <div className={`mdhtml ${className}`} dangerouslySetInnerHTML={{ __html: html }} />;

export const fmtTime = (secs: number) => {
  const s = Math.abs(Math.round(secs)); const m = Math.floor(s / 60);
  return `${secs < 0 ? '-' : ''}${m}:${String(s % 60).padStart(2, '0')}`;
};

/** Count-up timer. Restartable; reports seconds. */
export function useTimer() {
  const [secs, setSecs] = useState(0);
  const [running, setRunning] = useState(false);
  const ref = useRef<number | null>(null);
  useEffect(() => {
    if (!running) return;
    ref.current = window.setInterval(() => setSecs((s) => s + 1), 1000);
    return () => { if (ref.current) clearInterval(ref.current); };
  }, [running]);
  return { secs, running, start: () => setRunning(true), pause: () => setRunning(false), reset: () => { setRunning(false); setSecs(0); }, setSecs };
}

export interface Exhibit { title: string; columns: string[]; rows: (string | number | null)[][]; unit?: string }
export function ExhibitView({ ex }: { ex: Exhibit }) {
  const [chart, setChart] = useState(false);
  const numericCols = ex.columns.length >= 2 && ex.rows.length >= 2 && ex.rows.every((r) => r.slice(1).every((c) => typeof c === 'number'));
  return (
    <figure className="rounded-lg border border-line bg-surface p-3">
      <figcaption className="mb-2 flex flex-wrap items-center justify-between gap-2 text-sm font-semibold">
        <span>{ex.title}{ex.unit ? <span className="font-normal text-muted"> ({ex.unit})</span> : null}</span>
        {numericCols && <button className="btn !py-0.5 text-xs" onClick={() => setChart(!chart)}>{chart ? 'Table view' : 'Chart view'}</button>}
      </figcaption>
      <Chart data={{ kind: chart ? 'bar' : 'table', title: ex.title, columns: ex.columns, rows: ex.rows, unit: ex.unit }} />
    </figure>
  );
}

export function Rubric({ items, scores, setScores, max = 5, note }: {
  items: { criterion: string; weight: number; good: string; weak: string }[];
  scores: Record<string, number>; setScores: (s: Record<string, number>) => void; max?: number; note?: string;
}) {
  return (
    <div className="space-y-3">
      {note && <p className="sub">{note}</p>}
      {items.map((r) => (
        <fieldset key={r.criterion} className="rounded-lg border border-line p-3">
          <legend className="px-1 text-sm font-semibold">{r.criterion} <span className="font-normal text-muted">· weight {r.weight}</span></legend>
          <p className="text-xs text-ok"><strong>{max}:</strong> {r.good}</p>
          <p className="text-xs text-bad"><strong>1:</strong> {r.weak}</p>
          <div className="mt-2 flex gap-1" role="radiogroup" aria-label={r.criterion}>
            {Array.from({ length: max }, (_, i) => i + 1).map((n) => (
              <button key={n} role="radio" aria-checked={scores[r.criterion] === n} data-score={n}
                className={`btn !min-h-8 !px-3 !py-1 ${scores[r.criterion] === n ? 'btn-primary' : ''}`}
                onClick={() => setScores({ ...scores, [r.criterion]: n })}>{n}</button>))}
          </div>
        </fieldset>))}
    </div>
  );
}

export function Trend({ runs }: { runs: { ts: number; total: number }[] }) {
  if (!runs.length) return <p className="sub">No attempts saved yet.</p>;
  const W = 300, Ht = 70, pad = 8;
  const pts = runs.map((r, i) => [runs.length === 1 ? W / 2 : pad + (i * (W - 2 * pad)) / (runs.length - 1), Ht - pad - (r.total / 100) * (Ht - 2 * pad)]);
  return (
    <div>
      <svg viewBox={`0 0 ${W} ${Ht}`} className="w-full max-w-sm" role="img" aria-label="Score trend">
        <line x1={pad} x2={W - pad} y1={Ht - pad} y2={Ht - pad} stroke="var(--border)" />
        <polyline fill="none" stroke="var(--c1)" strokeWidth="2" points={pts.map((p) => p.join(',')).join(' ')} />
        {pts.map((p, i) => <circle key={i} cx={p[0]} cy={p[1]} r="3.5" fill="var(--c1)"><title>{`${new Date(runs[i].ts).toLocaleString()}: ${runs[i].total}%`}</title></circle>)}
      </svg>
      <ul className="mt-1 text-xs text-muted" data-testid="history">{runs.slice(-5).reverse().map((r, i) => <li key={i}>{new Date(r.ts).toLocaleString()} — <strong className="text-fg">{r.total}%</strong></li>)}</ul>
    </div>
  );
}
