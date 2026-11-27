import { useEffect, useRef, useState } from 'react';
import { addMinutes, getExt, setExt, setSettings } from '../lib/storage';
import { useStore } from '../lib/useStore';
import { fmtTime } from '../lib/grade';

function beep(n = 1) {
  try {
    const A = window.AudioContext || (window as any).webkitAudioContext; const ctx = new A();
    for (let i = 0; i < n; i++) { const o = ctx.createOscillator(); const g = ctx.createGain(); o.connect(g); g.connect(ctx.destination);
      o.frequency.value = 880; g.gain.value = 0.15; o.start(ctx.currentTime + i * 0.3); o.stop(ctx.currentTime + i * 0.3 + 0.18); }
  } catch { /* no audio */ }
}
const useTick = (on: boolean, ms = 250) => { const [, f] = useState(0); useEffect(() => { if (!on) return; const t = setInterval(() => f((x) => x + 1), ms); return () => clearInterval(t); }, [on, ms]); };

/** Generic stopwatch-style countdown based on wall-clock so tabs in background stay accurate. */
function useTimer(total: number, onCue?: (elapsed: number) => void) {
  const [run, setRun] = useState(false);
  const acc = useRef(0); const t0 = useRef(0);
  useTick(run);
  const elapsed = acc.current + (run ? (Date.now() - t0.current) / 1000 : 0);
  const prev = useRef(0);
  useEffect(() => { onCue?.(elapsed); prev.current = elapsed; });
  return { elapsed, run, total,
    start: () => { t0.current = Date.now(); setRun(true); },
    pause: () => { acc.current += (Date.now() - t0.current) / 1000; setRun(false); },
    reset: () => { acc.current = 0; prev.current = 0; setRun(false); } };
}

// ---------- Pomodoro 50/10 ----------
interface Pomo { phase: 'focus' | 'break'; startedAt: number; endAt: number; date: string }
const PK = 'psl:pomo';
const readPomo = (): Pomo | null => { try { return JSON.parse(localStorage.getItem(PK) || 'null'); } catch { return null; } };
function Pomodoro() {
  const [p, setP] = useState<Pomo | null>(null);
  const [msg, setMsg] = useState('');
  const [focusMin, setFocusMin] = useState(50); const [breakMin, setBreakMin] = useState(10);
  useEffect(() => { setP(readPomo()); }, []);
  useTick(!!p, 500);
  const finish = (pm: Pomo, stop: boolean) => {
    if (pm.phase === 'focus') {
      const mins = Math.min((Date.now() - pm.startedAt) / 60000, (pm.endAt - pm.startedAt) / 60000);
      if (mins >= 0.5) addMinutes(Math.round(mins * 10) / 10, pm.date);
      setMsg(`Logged ${Math.round(mins)} study minutes to your heatmap.${stop ? '' : ' Take a break.'}`);
    }
    localStorage.removeItem(PK); setP(null);
  };
  useEffect(() => { if (p && Date.now() >= p.endAt) { beep(3); finish(p, false); } });
  const start = (phase: 'focus' | 'break') => {
    const now = Date.now(); const pm: Pomo = { phase, startedAt: now, endAt: now + (phase === 'focus' ? focusMin : breakMin) * 60000, date: new Date().toLocaleDateString('en-CA') };
    localStorage.setItem(PK, JSON.stringify(pm)); setP(pm); setMsg('');
  };
  const left = p ? Math.max(0, (p.endAt - Date.now()) / 1000) : 0;
  return (
    <section className="card" aria-label="Pomodoro">
      <h2 className="text-lg font-semibold">Pomodoro {focusMin}/{breakMin}</h2>
      <p className="sub">Focus sessions are logged to the study-hours heatmap (and the page's idle detection is paused while one runs).</p>
      <p className="my-3 text-5xl font-bold tabular-nums" role="timer">{p ? fmtTime(left) : fmtTime(focusMin * 60)}</p>
      <p className="mb-2 text-sm">{p ? (p.phase === 'focus' ? '🔥 Focus' : '☕ Break') : 'Ready'}</p>
      <div className="flex flex-wrap gap-2">
        {!p && <><button className="btn btn-primary" onClick={() => start('focus')}>Start focus</button><button className="btn" onClick={() => start('break')}>Start break</button></>}
        {p && <button className="btn" onClick={() => finish(p, true)}>{p.phase === 'focus' ? 'Stop & log' : 'Skip break'}</button>}
      </div>
      {!p && <div className="mt-3 flex gap-3 text-sm"><label>Focus min <input type="number" min={5} max={120} className="input !w-20" value={focusMin} onChange={(e) => setFocusMin(Math.max(5, +e.target.value || 50))} /></label>
        <label>Break min <input type="number" min={1} max={30} className="input !w-20" value={breakMin} onChange={(e) => setBreakMin(Math.max(1, +e.target.value || 10))} /></label></div>}
      {msg && <p role="status" className="mt-2 text-sm font-medium text-ok">{msg}</p>}
    </section>);
}

// ---------- Case timer ----------
function CaseTimer() {
  const [mins, setMins] = useState(20);
  const total = mins * 60;
  const fired = useRef<Record<number, boolean>>({});
  const t = useTimer(total, (el) => { for (const f of [0.25, 0.5, 0.75, 1]) if (el >= total * f && !fired.current[f]) { fired.current[f] = true; beep(f === 1 ? 3 : 1); } });
  const cues: [number, string][] = [[0.25, 'Clarify + structure should be done. Start analysis.'], [0.5, 'Halfway: you should have key numbers. Calculate now.'], [0.75, 'Move to the recommendation. Answer first, then 2 reasons + a risk.'], [1, "Time. Stop and deliver the recommendation."]];
  const pct = Math.min(1, t.elapsed / total);
  return (
    <section className="card" aria-label="Case timer">
      <h2 className="text-lg font-semibold">Case timer</h2>
      <label className="text-sm">Case length (min) <input type="number" min={5} max={60} className="input ml-2 !w-20" value={mins} disabled={t.run || t.elapsed > 0} onChange={(e) => { fired.current = {}; setMins(Math.max(5, +e.target.value || 20)); }} /></label>
      <p className="my-3 text-5xl font-bold tabular-nums" role="timer">{fmtTime(Math.max(0, total - t.elapsed))}</p>
      <div className="relative h-2 rounded bg-surface2" aria-hidden="true"><div className="h-full rounded bg-accent" style={{ width: `${pct * 100}%` }} />
        {[25, 50, 75].map((m) => <span key={m} className="absolute top-0 h-2 w-px bg-fg" style={{ left: `${m}%` }} />)}</div>
      <ul className="mt-3 space-y-1 text-sm">{cues.map(([f, c]) => <li key={f} className={pct >= f ? 'font-semibold text-accent' : 'text-muted'}>{Math.round(f * 100)}% — {c}</li>)}</ul>
      <div className="mt-3 flex gap-2">{!t.run ? <button className="btn btn-primary" onClick={t.start}>{t.elapsed > 0 ? 'Resume' : 'Start'}</button> : <button className="btn" onClick={t.pause}>Pause</button>}
        <button className="btn" onClick={() => { fired.current = {}; t.reset(); }}>Reset</button></div>
    </section>);
}

// ---------- Spoken-answer timer ----------
const WPM = 130;
function Spoken() {
  const [secs, setSecs] = useState(60);
  const fired = useRef<Record<number, boolean>>({});
  const t = useTimer(secs, (el) => { for (const f of [0.33, 0.66, 0.9, 1]) if (el >= secs * f && !fired.current[f]) { fired.current[f] = true; beep(f === 1 ? 2 : 1); } });
  const frac = t.elapsed / secs;
  const cue = frac < 0.33 ? 'Answer first: one clear sentence.' : frac < 0.66 ? 'Support: one example or number.' : frac < 0.9 ? 'Land it: result + link to the role.' : frac < 1 ? 'Wrap up now.' : 'Over time. Finish the sentence and stop.';
  const words = Math.round((secs / 60) * WPM);
  return (
    <section className="card" aria-label="Spoken answer timer">
      <h2 className="text-lg font-semibold">Spoken-answer timer</h2>
      <div className="mt-1 flex gap-1" role="group" aria-label="Preset">{[30, 60, 120].map((s) => <button key={s} className={`btn !py-1 ${secs === s ? 'btn-primary' : ''}`} aria-pressed={secs === s} disabled={t.run} onClick={() => { fired.current = {}; t.reset(); setSecs(s); }}>{s === 120 ? '2 min' : `${s}s`}</button>)}</div>
      <p className={`my-3 text-5xl font-bold tabular-nums ${t.elapsed > secs ? 'text-bad' : ''}`} role="timer">{t.elapsed > secs ? '+' + fmtTime(t.elapsed - secs) : fmtTime(secs - t.elapsed)}</p>
      <p className="text-sm">Pace target: about <strong>{words} words</strong> at {WPM} words/min. Speak slower than you think.</p>
      {(t.run || t.elapsed > 0) && <p className="mt-2 rounded bg-accentsoft px-2 py-1 text-sm font-medium text-accent" role="status">{cue}</p>}
      <div className="mt-3 flex gap-2">{!t.run ? <button className="btn btn-primary" onClick={t.start}>{t.elapsed > 0 ? 'Resume' : 'Start speaking'}</button> : <button className="btn" onClick={t.pause}>Pause</button>}
        <button className="btn" onClick={() => { fired.current = {}; t.reset(); }}>Reset</button></div>
    </section>);
}

// ---------- 2-minute pitch checklist ----------
const PITCH = ['Name, degree and university in the first 10 seconds', 'One line on the experience that matters (Rannlab: design thinking and user empathy)', 'Two resume skills tied to the JD (Excel/SQL/Power BI for analysis)', 'One proof point with a number or concrete result', 'Why CS to finance/consulting: a clear, honest bridge', 'Why Business Analyst, and why PS (use only facts from the JD)', 'Close with what you want to do next and a confident pause', 'Total under 2 minutes (practice with the spoken timer)', 'No filler words ("basically", "actually"); steady pace', 'Every claim is defendable if the interviewer asks "tell me more"'];
function Pitch() {
  const store = useStore(); const done = (store.ext.pitch ?? {}) as Record<string, boolean>;
  return (
    <section className="card" aria-label="2-minute pitch checklist">
      <h2 className="text-lg font-semibold">2-minute pitch checklist</h2>
      <ul className="mt-2 space-y-1.5">{PITCH.map((t, i) => <li key={i}><label className="flex items-start gap-2 text-sm"><input type="checkbox" className="mt-1" checked={!!done[i]} onChange={() => setExt('pitch', { ...done, [i]: !done[i] })} /><span className={done[i] ? 'text-muted line-through' : ''}>{t}</span></label></li>)}</ul>
      <button className="btn mt-3" onClick={() => setExt('pitch', {})}>Clear</button>
    </section>);
}

export default function Focus() {
  const store = useStore(); const on = !!store.ext.focus;
  return (
    <div className="space-y-5">
      <section className="card flex flex-wrap items-center gap-3"><div><h2 className="font-semibold">Focus mode</h2><p className="sub">Hides navigation and shows only your current task (next unchecked block + its lesson link). Works on every page.</p></div>
        <button className={`btn ml-auto ${on ? 'btn-primary' : ''}`} aria-pressed={on} onClick={() => setExt('focus', !on)}>{on ? 'Focus mode is ON — turn off' : 'Turn on focus mode'}</button></section>
      <div className="grid gap-5 lg:grid-cols-2"><Pomodoro /><CaseTimer /><Spoken /><Pitch /></div>
    </div>);
}
