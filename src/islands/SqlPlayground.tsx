import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { H } from './shared';
import { url } from '../lib/base';

type Row = (string | number | null)[];
interface Q { id: string; module: string; lesson: string; topic: string; difficulty: string; set: string; questionHtml: string; hintHtml: string; stepsHtml: string[]; answer: string; expected: Row[] | null; orderMatters: boolean }
interface Res { columns: string[]; rows: Row[] }
interface Tbl { name: string; cols: { name: string; type: string }[]; count?: number }

let sqlPromise: Promise<any> | null = null;
function loadSql(): Promise<any> {
  if (sqlPromise) return sqlPromise;
  sqlPromise = new Promise((res, rej) => {
    const w = window as any;
    const go = () => w.initSqlJs({ locateFile: (f: string) => url('sqljs/' + f) }).then(res, rej);
    if (w.initSqlJs) return go();
    const s = document.createElement('script'); s.src = url('sqljs/sql-wasm.js'); s.onload = go; s.onerror = () => rej(new Error('Could not load sql.js'));
    document.head.appendChild(s);
  });
  return sqlPromise;
}

const norm = (v: unknown) => {
  if (v === null || v === undefined) return 'null';
  if (typeof v === 'number') return String(Math.round(v * 1e4) / 1e4);
  const n = Number(v); if (typeof v === 'string' && v.trim() !== '' && !Number.isNaN(n)) return String(Math.round(n * 1e4) / 1e4);
  return String(v);
};
export function compareRows(got: Row[], exp: Row[], orderMatters: boolean): { ok: boolean; msg: string } {
  if (got.length !== exp.length) return { ok: false, msg: `Row count differs: you returned ${got.length}, expected ${exp.length}.` };
  const a = got.map((r) => JSON.stringify(r.map(norm))); const b = exp.map((r) => JSON.stringify(r.map(norm)));
  if (!orderMatters) { a.sort(); b.sort(); }
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return { ok: false, msg: orderMatters ? `Row ${i + 1} differs (order matters for this question).` : 'Rows differ from the expected result (order ignored).' };
  return { ok: true, msg: 'Matches the expected result.' };
}

function ResultTable({ r }: { r: Res }) {
  const max = 200;
  return (
    <div className="overflow-x-auto"><table className="w-full border-collapse text-sm">
      <thead><tr>{r.columns.map((c, i) => <th key={i} className="border border-line bg-surface2 px-2 py-1 text-left">{c}</th>)}</tr></thead>
      <tbody>{r.rows.slice(0, max).map((row, i) => <tr key={i}>{row.map((c, j) => <td key={j} className="border border-line px-2 py-1 tabular-nums">{c === null ? <em className="text-muted">NULL</em> : String(c)}</td>)}</tr>)}</tbody>
    </table><p className="mt-1 text-xs text-muted">{r.rows.length} row{r.rows.length === 1 ? '' : 's'}{r.rows.length > max ? ` (showing first ${max})` : ''}</p></div>);
}

function Editor({ value, onChange, onRun, rows = 6, label }: { value: string; onChange: (s: string) => void; onRun: () => void; rows?: number; label: string }) {
  return <textarea aria-label={label} spellCheck={false} rows={rows} className="input font-mono text-sm" value={value}
    onChange={(e) => onChange(e.target.value)} onKeyDown={(e) => { if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); onRun(); } }} />;
}

export default function SqlPlayground({ sqlQuestions, pandasQuestions }: { sqlQuestions: Q[]; pandasQuestions: Q[] }) {
  const dbRef = useRef<any>(null);
  const [status, setStatus] = useState<'loading' | 'ready' | 'error'>('loading');
  const [err, setErr] = useState('');
  const [tables, setTables] = useState<Tbl[]>([]);
  const [tab, setTab] = useState<'play' | 'questions' | 'pandas'>('play');
  const [query, setQuery] = useState('SELECT name FROM sqlite_master WHERE type = \'table\';');
  const [res, setRes] = useState<Res | null>(null);
  const [qerr, setQerr] = useState('');

  useEffect(() => {
    let dead = false;
    (async () => {
      try {
        const SQL = await loadSql();
        const r = await fetch(url('data/ps.db'));
        if (!r.ok) throw new Error('Dataset public/data/ps.db not found (run scripts/gen_sql.py).');
        const db = new SQL.Database(new Uint8Array(await r.arrayBuffer()));
        if (dead) return;
        dbRef.current = db;
        const names: string[] = (db.exec("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")[0]?.values ?? []).map((v: any[]) => String(v[0]));
        setTables(names.map((n) => {
          const info = db.exec(`PRAGMA table_info("${n}")`)[0]?.values ?? [];
          let count: number | undefined; try { count = Number(db.exec(`SELECT COUNT(*) FROM "${n}"`)[0].values[0][0]); } catch { /* */ }
          return { name: n, cols: info.map((c: any[]) => ({ name: String(c[1]), type: String(c[2]) })), count };
        }));
        setStatus('ready');
      } catch (e: any) { if (!dead) { setErr(e.message ?? String(e)); setStatus('error'); } }
    })();
    return () => { dead = true; };
  }, []);

  const exec = useCallback((sql: string): Res => {
    const out = dbRef.current.exec(sql);
    const last = out[out.length - 1];
    return last ? { columns: last.columns, rows: last.values } : { columns: [], rows: [] };
  }, []);
  const run = () => { setQerr(''); try { setRes(exec(query)); } catch (e: any) { setRes(null); setQerr(e.message ?? String(e)); } };

  return (
    <div className="space-y-4">
      <div role="tablist" className="flex flex-wrap gap-1">
        {([['play', 'Playground'], ['questions', `SQL questions (${sqlQuestions.length})`], ['pandas', `Pandas questions (${pandasQuestions.length})`]] as const).map(([k, t]) => (
          <button key={k} role="tab" aria-selected={tab === k} className={`btn ${tab === k ? 'btn-primary' : ''}`} onClick={() => setTab(k)}>{t}</button>))}
      </div>
      {status === 'loading' && <p className="card" role="status">Loading SQLite engine and dataset…</p>}
      {status === 'error' && <p className="card text-bad" role="alert">Could not start the SQL engine: {err}</p>}

      {status === 'ready' && tab === 'play' && (
        <div className="grid gap-4 lg:grid-cols-[16rem_minmax(0,1fr)]">
          <aside className="card text-sm" aria-label="Schema browser"><h2 className="mb-2 font-semibold">Schema</h2>
            {tables.map((t) => (
              <details key={t.name} className="mb-1"><summary className="cursor-pointer font-mono">{t.name} <span className="text-xs text-muted">{t.count ?? ''}</span></summary>
                <ul className="ml-3 mt-1 space-y-0.5 font-mono text-xs">{t.cols.map((c) => <li key={c.name}>{c.name} <span className="text-muted">{c.type}</span></li>)}</ul>
                <button className="mt-1 text-xs underline" onClick={() => setQuery(`SELECT * FROM ${t.name} LIMIT 10;`)}>Preview rows</button></details>))}
            {tables.length === 0 && <p className="text-muted">No tables found.</p>}
          </aside>
          <div className="space-y-3">
            <Editor label="SQL query" value={query} onChange={setQuery} onRun={run} rows={7} />
            <div className="flex items-center gap-2"><button className="btn btn-primary" onClick={run}>Run (Ctrl+Enter)</button></div>
            {qerr && <p role="alert" className="rounded bg-badsoft p-2 font-mono text-sm text-bad" data-testid="sql-error">{qerr}</p>}
            {res && <div data-testid="sql-result"><ResultTable r={res} /></div>}
          </div>
        </div>)}

      {status === 'ready' && tab === 'questions' && <QuestionPanel qs={sqlQuestions} exec={exec} />}
      {tab === 'pandas' && <PandasPanel qs={pandasQuestions} />}
    </div>);
}

function QuestionPanel({ qs, exec }: { qs: Q[]; exec: (s: string) => Res }) {
  const [mod, setMod] = useState('all');
  const [sel, setSel] = useState(0);
  const mods = useMemo(() => [...new Set(qs.map((q) => q.module))].sort(), [qs]);
  const list = qs.filter((q) => mod === 'all' || q.module === mod);
  const q = list[Math.min(sel, list.length - 1)];
  if (!qs.length) return <p className="card">No SQL questions yet.</p>;
  return (
    <div className="grid gap-4 lg:grid-cols-[18rem_minmax(0,1fr)]">
      <aside className="card max-h-[70vh] overflow-y-auto text-sm" aria-label="SQL questions">
        <label className="mb-2 block">Module <select className="input !w-auto" value={mod} onChange={(e) => { setMod(e.target.value); setSel(0); }}><option value="all">All</option>{mods.map((m) => <option key={m}>{m}</option>)}</select></label>
        <ol className="space-y-1">{list.map((x, i) => (
          <li key={x.id}><button className={`w-full rounded px-2 py-1 text-left hover:bg-surface2 ${q?.id === x.id ? 'bg-accentsoft font-semibold' : ''}`} onClick={() => setSel(i)}>
            <span className="text-xs text-muted">{x.id}</span><br />{x.topic} <span className="text-xs text-muted">· {x.difficulty}</span></button></li>))}</ol>
      </aside>
      {q && <QuestionDetail key={q.id} q={q} exec={exec} />}
    </div>);
}

function QuestionDetail({ q, exec }: { q: Q; exec: (s: string) => Res }) {
  const [sql, setSql] = useState('');
  const [res, setRes] = useState<Res | null>(null);
  const [err, setErr] = useState('');
  const [hint, setHint] = useState(false);
  const [sol, setSol] = useState(false);
  const [cmp, setCmp] = useState<null | { ok: boolean; msg: string }>(null);
  const run = () => { setErr(''); setCmp(null); try { setRes(exec(sql)); } catch (e: any) { setRes(null); setErr(e.message ?? String(e)); } };
  const compare = () => {
    setErr('');
    try {
      const got = exec(sql); setRes(got);
      const expected = q.expected ?? exec(q.answer).rows;
      setCmp(compareRows(got.rows, expected as Row[], q.orderMatters));
    } catch (e: any) { setCmp(null); setErr(e.message ?? String(e)); }
  };
  return (
    <section className="card space-y-3" aria-label={`SQL question ${q.id}`}>
      <p className="text-xs text-muted">{q.id} · {q.difficulty} · {q.topic}{q.orderMatters ? ' · row order matters' : ''}</p>
      <H html={q.questionHtml} />
      <Editor label="Your SQL" value={sql} onChange={setSql} onRun={run} rows={6} />
      <div className="flex flex-wrap gap-2">
        <button className="btn btn-primary" onClick={run}>Run</button>
        <button className="btn" onClick={compare}>Compare with expected</button>
        <button className="btn" onClick={() => setHint(!hint)}>Hint</button>
        <button className="btn" onClick={() => setSol(!sol)}>{sol ? 'Hide solution' : 'Solution'}</button>
      </div>
      {hint && <div className="rounded-lg bg-warnsoft px-3 py-2 text-sm"><H html={q.hintHtml} /></div>}
      {err && <p role="alert" className="rounded bg-badsoft p-2 font-mono text-sm text-bad">{err}</p>}
      {cmp && <p role="status" data-testid="sql-compare" className={`rounded p-2 text-sm font-semibold ${cmp.ok ? 'bg-oksoft text-ok' : 'bg-badsoft text-bad'}`}>{cmp.ok ? '✓ ' : '✗ '}{cmp.msg}</p>}
      {res && <ResultTable r={res} />}
      {sol && <div className="space-y-2"><pre className="overflow-x-auto rounded-lg bg-surface2 p-3 text-sm"><code>{q.answer}</code></pre>
        <button className="btn" onClick={() => setSql(q.answer)}>Copy into editor</button>
        <ol className="ml-5 list-decimal text-sm">{q.stepsHtml.map((s, i) => <li key={i} dangerouslySetInnerHTML={{ __html: s }} />)}</ol></div>}
    </section>);
}

function PandasPanel({ qs }: { qs: Q[] }) {
  if (!qs.length) return <p className="card">No pandas questions yet.</p>;
  return (
    <div className="space-y-3">
      <p className="sub">Pandas runs in Python, not in the browser. Practise these in a notebook with the CSVs in <code>data/csv/</code>; the code and expected result are shown for self-checking.</p>
      {qs.map((q) => (
        <details key={q.id} className="card"><summary className="cursor-pointer font-semibold">{q.id} <span className="text-xs font-normal text-muted">· {q.difficulty} · {q.topic}</span></summary>
          <div className="mt-2 space-y-2"><H html={q.questionHtml} />
            <p className="text-xs font-bold uppercase text-muted">Solution code</p><pre className="overflow-x-auto rounded-lg bg-surface2 p-3 text-sm"><code>{q.answer}</code></pre>
            {q.expected != null && <><p className="text-xs font-bold uppercase text-muted">Expected</p><pre className="overflow-x-auto rounded-lg bg-surface2 p-3 text-xs"><code>{JSON.stringify(q.expected)}</code></pre></>}
            <H html={q.hintHtml} className="text-sm text-muted" /></div></details>))}
    </div>);
}
