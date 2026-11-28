import { useRef, useState } from 'react';
import { useStore } from '../lib/useStore';
import { exportJSON, importJSON, load, resetAll, setProfile, setSettings, applyTheme } from '../lib/storage';

const lines = (v: unknown) => (Array.isArray(v) ? v.join('\n') : String(v ?? ''));
export default function Profile({ defaults }: { defaults: Record<string, any> }) {
  const store = useStore();
  const p = { ...defaults, ...store.profile };
  const [msg, setMsg] = useState('');
  const file = useRef<HTMLInputElement>(null);
  const set = (k: string, v: unknown) => setProfile({ ...store.profile, [k]: v });
  const text = (k: string, label: string, hint?: string) => (
    <label className="block text-sm"><span className="font-medium">{label}</span>{hint && <span className="text-muted"> — {hint}</span>}
      <input className="input mt-1" value={p[k] ?? ''} onChange={(e) => set(k, e.target.value)} /></label>);
  const list = (k: string, label: string) => (
    <label className="block text-sm"><span className="font-medium">{label}</span><span className="text-muted"> — one per line</span>
      <textarea className="input mt-1 min-h-24" value={lines(p[k])} onChange={(e) => set(k, e.target.value.split('\n'))} onBlur={(e) => set(k, e.target.value.split('\n').map((x) => x.trim()).filter(Boolean))} /></label>);

  const doExport = () => {
    const blob = new Blob([exportJSON()], { type: 'application/json' }); const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = `ps-launchpad-progress-${new Date().toISOString().slice(0, 10)}.json`; a.click(); URL.revokeObjectURL(a.href);
  };
  const doImport = async (f?: File) => { if (!f) return; try { importJSON(await f.text()); setMsg('Imported successfully.'); applyTheme(load().settings.theme); } catch (e: any) { setMsg('Import failed: ' + e.message); } };

  return (
    <div className="space-y-5">
      <section className="card space-y-3"><h2 className="text-lg font-semibold">Settings</h2>
        <div className="flex flex-wrap gap-6 text-sm">
          <div><p className="mb-1 font-medium">Study hours per day</p><div className="flex gap-1" role="group" aria-label="Hours">
            {([6, 8, 10] as const).map((h) => <button key={h} className={`btn !py-1 ${store.settings.hours === h ? 'btn-primary' : ''}`} aria-pressed={store.settings.hours === h} onClick={() => setSettings({ hours: h })}>{h}h</button>)}</div></div>
          <div><p className="mb-1 font-medium">Theme</p><div className="flex gap-1" role="group" aria-label="Theme">
            {(['light', 'dark', 'system'] as const).map((t) => <button key={t} className={`btn !py-1 ${store.settings.theme === t ? 'btn-primary' : ''}`} aria-pressed={store.settings.theme === t} onClick={() => { setSettings({ theme: t }); applyTheme(t); }}>{t}</button>)}</div></div>
        </div></section>

      <section className="card space-y-3"><h2 className="text-lg font-semibold">My profile</h2>
        <p className="sub">Used to personalise HR answers. Edits are saved in this browser (overriding <code>src/data/profile.json</code>).</p>
        <div className="grid gap-3 sm:grid-cols-2">{text('name', 'Name')}{text('degree', 'Degree')}{text('cgpa', 'CGPA')}{text('experience', 'Experience')}</div>
        {text('background', 'Background')}{list('certificates', 'Certificates')}{list('skills', 'Resume skills')}
        <button className="btn" onClick={() => setProfile({})}>Reset profile to defaults</button></section>

      <section className="card space-y-3"><h2 className="text-lg font-semibold">Progress backup</h2>
        <p className="sub">All progress lives in this browser only. Export regularly; import to restore or move to another device.</p>
        <div className="flex flex-wrap gap-2"><button className="btn btn-primary" onClick={doExport}>Export JSON</button>
          <button className="btn" onClick={() => file.current?.click()}>Import JSON</button>
          <input ref={file} type="file" accept="application/json" className="hidden" onChange={(e) => { doImport(e.target.files?.[0]); e.target.value = ''; }} />
          <button className="btn" onClick={() => { if (confirm('Erase ALL progress in this browser?')) { resetAll(); setMsg('Progress reset.'); } }}>Reset all progress</button></div>
        {msg && <p role="status" className="text-sm font-medium">{msg}</p>}
        <p className="text-xs text-muted">Stored: {Object.keys(store.lessonsDone).length} lessons done · {Object.keys(store.attempts).length} questions attempted · {store.quizzes.length} quizzes · {Object.keys(store.cards).length} cards.</p></section>
    </div>);
}
