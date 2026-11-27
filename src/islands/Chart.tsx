import type { QData } from '../lib/types';

const COLORS = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)', 'var(--c6)'];
const num = (v: unknown) => (typeof v === 'number' ? v : Number(v) || 0);
const fmt = (n: number) => (Math.abs(n) >= 1000 ? n.toLocaleString('en-IN', { maximumFractionDigits: 1 }) : String(Math.round(n * 100) / 100));

function Table({ d }: { d: QData }) {
  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-sm">
        <thead><tr>{d.columns.map((c, i) => <th key={i} scope="col" className="border border-line bg-surface2 px-2 py-1 text-left font-semibold">{c}</th>)}</tr></thead>
        <tbody>{d.rows.map((r, i) => (
          <tr key={i}>{r.map((c, j) => j === 0
            ? <th key={j} scope="row" className="border border-line px-2 py-1 text-left font-medium">{c}</th>
            : <td key={j} className="border border-line px-2 py-1 tabular-nums">{c}</td>)}</tr>))}
        </tbody>
      </table>
    </div>
  );
}

function Legend({ names }: { names: string[] }) {
  if (names.length < 2) return null;
  return <ul className="mt-1 flex flex-wrap gap-x-3 text-xs">{names.map((n, i) => (
    <li key={i} className="flex items-center gap-1"><span className="inline-block h-2.5 w-2.5 rounded-sm" style={{ background: COLORS[i % 6] }} />{n}</li>))}</ul>;
}

const W = 520, H = 260, PL = 46, PR = 10, PT = 14, PB = 34;
function niceMax(v: number) { if (v <= 0) return 1; const p = Math.pow(10, Math.floor(Math.log10(v))); const n = v / p; return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p; }

function Axes({ max, unit }: { max: number; unit?: string }) {
  const ticks = [0, 0.25, 0.5, 0.75, 1];
  return <g>
    {ticks.map((t, i) => { const y = PT + (H - PT - PB) * (1 - t); return (
      <g key={i}><line x1={PL} x2={W - PR} y1={y} y2={y} stroke="var(--border)" strokeWidth="1" />
        <text x={PL - 5} y={y + 3} textAnchor="end" fontSize="10" fill="var(--muted)">{fmt(max * t)}</text></g>); })}
    {unit && <text x={4} y={10} fontSize="10" fill="var(--muted)">{unit}</text>}
  </g>;
}

function BarLike({ d, stacked }: { d: QData; stacked?: boolean }) {
  const series = d.columns.slice(1);
  const cats = d.rows.map((r) => String(r[0]));
  const vals = d.rows.map((r) => series.map((_, i) => Math.max(0, num(r[i + 1]))));
  const maxV = niceMax(Math.max(...vals.map((v) => (stacked ? v.reduce((a, b) => a + b, 0) : Math.max(...v))), 0));
  const iw = (W - PL - PR) / Math.max(1, cats.length);
  const bw = stacked ? iw * 0.6 : (iw * 0.75) / series.length;
  const y = (v: number) => PT + (H - PT - PB) * (1 - v / maxV);
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label={d.title ?? 'chart'}>
        <Axes max={maxV} unit={d.unit} />
        {cats.map((c, ci) => {
          const x0 = PL + ci * iw + iw * 0.125; let acc = 0;
          return <g key={ci}>
            {vals[ci].map((v, si) => {
              if (stacked) { const y1 = y(acc + v), y0 = y(acc); acc += v;
                return <rect key={si} x={PL + ci * iw + iw * 0.2} y={y1} width={bw} height={Math.max(0, y0 - y1)} fill={COLORS[si % 6]}><title>{`${c} · ${series[si]}: ${fmt(v)}`}</title></rect>; }
              return <g key={si}><rect x={x0 + si * bw} y={y(v)} width={bw - 1} height={Math.max(0, y(0) - y(v))} fill={COLORS[si % 6]}><title>{`${c} · ${series[si]}: ${fmt(v)}`}</title></rect>
                {series.length === 1 && <text x={x0 + bw / 2} y={y(v) - 3} fontSize="10" textAnchor="middle" fill="var(--fg)">{fmt(v)}</text>}</g>;
            })}
            <text x={PL + ci * iw + iw / 2} y={H - PB + 14} fontSize="10" textAnchor="middle" fill="var(--muted)">{c}</text>
          </g>;
        })}
      </svg>
      <Legend names={series} />
    </>
  );
}

function Line({ d }: { d: QData }) {
  const series = d.columns.slice(1);
  const cats = d.rows.map((r) => String(r[0]));
  const all = d.rows.flatMap((r) => r.slice(1).map(num));
  const maxV = niceMax(Math.max(...all, 0));
  const step = (W - PL - PR) / Math.max(1, cats.length);
  const x = (i: number) => PL + step * (i + 0.5);
  const y = (v: number) => PT + (H - PT - PB) * (1 - v / maxV);
  return (
    <>
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label={d.title ?? 'line chart'}>
        <Axes max={maxV} unit={d.unit} />
        {series.map((s, si) => (
          <g key={si}>
            <polyline fill="none" stroke={COLORS[si % 6]} strokeWidth="2" points={d.rows.map((r, i) => `${x(i)},${y(num(r[si + 1]))}`).join(' ')} />
            {d.rows.map((r, i) => <circle key={i} cx={x(i)} cy={y(num(r[si + 1]))} r="3.5" fill={COLORS[si % 6]}><title>{`${cats[i]} · ${s}: ${fmt(num(r[si + 1]))}`}</title></circle>)}
            {series.length === 1 && d.rows.map((r, i) => <text key={i} x={x(i)} y={y(num(r[si + 1])) - 7} fontSize="10" textAnchor="middle" fill="var(--fg)">{fmt(num(r[si + 1]))}</text>)}
          </g>))}
        {cats.map((c, i) => <text key={i} x={x(i)} y={H - PB + 14} fontSize="10" textAnchor="middle" fill="var(--muted)">{c}</text>)}
      </svg>
      <Legend names={series} />
    </>
  );
}

function Pie({ d }: { d: QData }) {
  const cats = d.rows.map((r) => String(r[0]));
  const vs = d.rows.map((r) => Math.max(0, num(r[1])));
  const total = vs.reduce((a, b) => a + b, 0) || 1;
  const R = 90, cx = 110, cy = 105; let a0 = -Math.PI / 2;
  const slices = vs.map((v, i) => {
    const a1 = a0 + (v / total) * Math.PI * 2; const large = a1 - a0 > Math.PI ? 1 : 0;
    const p = [cx + R * Math.cos(a0), cy + R * Math.sin(a0), cx + R * Math.cos(a1), cy + R * Math.sin(a1)];
    const full = v / total > 0.9999;
    const path = full ? `M ${cx - R} ${cy} a ${R} ${R} 0 1 0 ${2 * R} 0 a ${R} ${R} 0 1 0 ${-2 * R} 0` : `M ${cx} ${cy} L ${p[0]} ${p[1]} A ${R} ${R} 0 ${large} 1 ${p[2]} ${p[3]} Z`;
    a0 = a1; return { path, v, i };
  });
  return (
    <div className="flex flex-wrap items-center gap-4">
      <svg viewBox="0 0 220 210" className="w-48" role="img" aria-label={d.title ?? 'pie chart'}>
        {slices.map((s) => <path key={s.i} d={s.path} fill={COLORS[s.i % 6]} stroke="var(--surface)" strokeWidth="1.5"><title>{`${cats[s.i]}: ${fmt(s.v)} (${Math.round((s.v / total) * 1000) / 10}%)`}</title></path>)}
      </svg>
      <ul className="text-sm">{cats.map((c, i) => (
        <li key={i} className="flex items-center gap-2"><span className="inline-block h-3 w-3 rounded-sm" style={{ background: COLORS[i % 6] }} />{c}: <span className="tabular-nums">{fmt(vs[i])}{d.unit ? ` ${d.unit}` : ''}</span> <span className="text-muted">({Math.round((vs[i] / total) * 1000) / 10}%)</span></li>))}</ul>
    </div>
  );
}

export default function Chart({ data }: { data: QData }) {
  return (
    <figure className="my-3 rounded-lg border border-line bg-surface p-3">
      {data.title && <figcaption className="mb-2 text-sm font-semibold">{data.title}{data.unit && data.kind !== 'table' ? <span className="font-normal text-muted"> ({data.unit})</span> : null}</figcaption>}
      {data.kind === 'table' && <Table d={data} />}
      {data.kind === 'bar' && <BarLike d={data} />}
      {data.kind === 'stacked-bar' && <BarLike d={data} stacked />}
      {data.kind === 'line' && <Line d={data} />}
      {data.kind === 'pie' && <Pie d={data} />}
      {data.kind !== 'table' && <details className="mt-2 text-xs"><summary className="text-muted">View data as table</summary><div className="mt-1"><Table d={data} /></div></details>}
    </figure>
  );
}
