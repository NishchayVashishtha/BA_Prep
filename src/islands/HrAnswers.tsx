import { useState } from 'react';
import { useProfile, profileTokens, fillTokens, usePlatform, saveStory, type Story } from '../lib/storage-platform';
import { url } from '../lib/base';

interface T { id: string; question: string; category: string; template: string; tips: string[] }
interface S { id: string; question: string; candidate: string; answer: string }
interface Slot { id: string; prompt: string; star?: boolean }
const words = (s: string) => s.trim().split(/\s+/).filter(Boolean).length;

function Copy({ text }: { text: string }) {
  const [ok, setOk] = useState(false);
  return <button className="btn !py-1" onClick={async () => { try { await navigator.clipboard.writeText(text); } catch { /* */ } setOk(true); setTimeout(() => setOk(false), 1500); }}>{ok ? 'Copied ✓' : 'Copy'}</button>;
}

export default function HrAnswers({ templates, samples, storySlots }: { templates: T[]; samples: S[]; storySlots: Slot[] }) {
  const prof = useProfile();
  const tok = profileTokens(prof);
  const plat = usePlatform();
  const [tab, setTab] = useState<'answers' | 'samples' | 'stories'>('answers');
  return (
    <div className="space-y-4">
      <div role="tablist" className="flex flex-wrap gap-1">
        {([['answers', 'My answers'], ['samples', 'Sample answers'], ['stories', 'Story bank']] as const).map(([k, t]) => (
          <button key={k} role="tab" aria-selected={tab === k} className={`btn ${tab === k ? 'btn-primary' : ''}`} onClick={() => setTab(k)}>{t}</button>))}
      </div>

      {tab === 'answers' && templates.map((t) => {
        const text = fillTokens(t.template, tok);
        const left = text.match(/\{\{\w+\}\}/g);
        return (
          <section key={t.id} className="card" id={t.id} aria-label={t.question}>
            <div className="flex flex-wrap items-start gap-2"><h2 className="font-semibold">{t.question}</h2><span className="tag ml-auto">{t.category}</span></div>
            <p className="mt-2 whitespace-pre-line" data-testid={`ans-${t.id}`}>{text}</p>
            {left && <p className="mt-1 text-sm text-bad">Missing profile fields: {[...new Set(left)].join(', ')}. Add them on the Profile page.</p>}
            <p className="mt-1 text-xs text-muted">{words(text)} words · ~{Math.round(words(text) / 2.3)} s spoken</p>
            <details className="mt-2"><summary className="text-sm font-medium">Tips</summary><ul className="ml-5 mt-1 list-disc text-sm">{t.tips.map((x, i) => <li key={i}>{x}</li>)}</ul></details>
            <div className="mt-3 flex flex-wrap gap-2 no-print"><Copy text={text} /><a className="btn no-underline" href={url('focus/')}>🎙 Practise as spoken answer</a></div>
          </section>);
      })}

      {tab === 'samples' && (<>
        <p className="sub">Two fictional candidates, to show structure and tone. Do not copy their facts.</p>
        {samples.map((s) => (
          <section key={s.id} className="card"><h2 className="font-semibold">{s.question}</h2><p className="text-xs text-muted">{s.candidate}</p>
            <p className="mt-2 whitespace-pre-line">{s.answer}</p><p className="mt-1 text-xs text-muted">{words(s.answer)} words</p></section>))}</>)}

      {tab === 'stories' && (<>
        <p className="sub">Ten story slots in STAR form (Situation, Task, Action, Result). Saved in this browser. Add a number to every Result.</p>
        {storySlots.map((s, i) => <StorySlot key={s.id} slot={s} n={i + 1} st={plat.stories[s.id]} />)}</>)}
    </div>);
}

function StorySlot({ slot, n, st }: { slot: Slot; n: number; st?: Story }) {
  const v: Story = st ?? { situation: '', task: '', action: '', result: '', tags: '' };
  const set = (k: keyof Story, val: string) => saveStory(slot.id, { ...v, [k]: val });
  const title = slot.prompt.split(':')[0];
  const filled = (['situation', 'task', 'action', 'result'] as const).filter((k) => v[k].trim()).length;
  return (
    <details className="card" data-testid={`story-${slot.id}`}>
      <summary className="cursor-pointer font-semibold">{n}. {title} <span className="text-xs font-normal text-muted">· {filled}/4 filled</span></summary>
      <p className="mt-2 text-sm text-muted">{slot.prompt}</p>
      <div className="mt-2 grid gap-2 sm:grid-cols-2">
        {(['situation', 'task', 'action', 'result'] as const).map((k) => (
          <label key={k} className="block text-sm font-medium capitalize">{k}
            <textarea className="input mt-1 min-h-20 font-normal" value={v[k]} onChange={(e) => set(k, e.target.value)} aria-label={`${title} ${k}`} /></label>))}
      </div>
      <label className="mt-2 block text-sm font-medium">Tags (comma separated)<input className="input mt-1 font-normal" value={v.tags} onChange={(e) => set('tags', e.target.value)} placeholder="teamwork, ownership" /></label>
    </details>);
}
