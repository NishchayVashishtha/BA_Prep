// Platform state (cases, mock interviews, checklists, story bank). Lives INSIDE the main psl:v1 store
// under the `platform` key, so export/import/reset in storage.ts carry it automatically.
import { load, update } from './storage';
import { useStore } from './useStore';
import profileDefaults from '../data/profile.json';

export interface ScoreRun { ts: number; scores: Record<string, number>; total: number; seconds?: number }
export interface Story { situation: string; task: string; action: string; result: string; tags: string }
export interface Platform {
  caseNotes: Record<string, Record<string, string>>;   // caseId -> step -> note
  caseRuns: Record<string, ScoreRun[]>;                // caseId -> history
  miRuns: Record<string, ScoreRun[]>;                  // interview id -> history
  miNotes: Record<string, Record<string, string>>;
  checklists: Record<string, Record<string, boolean>>;
  stories: Record<string, Story>;
}
export const emptyPlatform = (): Platform => ({ caseNotes: {}, caseRuns: {}, miRuns: {}, miNotes: {}, checklists: {}, stories: {} });

export function getPlatform(s: any): Platform {
  return { ...emptyPlatform(), ...(s?.platform ?? {}) };
}
export function updatePlatform(fn: (p: Platform) => void) {
  update((s: any) => {
    const p = getPlatform(s);
    const next: Platform = {
      caseNotes: { ...p.caseNotes }, caseRuns: { ...p.caseRuns }, miRuns: { ...p.miRuns }, miNotes: { ...p.miNotes },
      checklists: { ...p.checklists }, stories: { ...p.stories },
    };
    fn(next);
    s.platform = next;
  });
}
export const platformNow = (): Platform => getPlatform(load());
export function usePlatform(): Platform {
  const s = useStore();
  return getPlatform(s);
}

/** weighted score 0-100. scores are 0..max per criterion. */
export function weighted(items: { criterion: string; weight: number }[], scores: Record<string, number>, max: number): number {
  const tw = items.reduce((a, i) => a + i.weight, 0) || 1;
  return Math.round(items.reduce((a, i) => a + ((scores[i.criterion] ?? 0) / max) * i.weight, 0) / tw * 100);
}

export const saveCaseNote = (id: string, step: string, v: string) => updatePlatform((p) => { p.caseNotes[id] = { ...(p.caseNotes[id] ?? {}), [step]: v }; });
export const saveMiNote = (id: string, step: string, v: string) => updatePlatform((p) => { p.miNotes[id] = { ...(p.miNotes[id] ?? {}), [step]: v }; });
export const pushCaseRun = (id: string, r: ScoreRun) => updatePlatform((p) => { p.caseRuns[id] = [...(p.caseRuns[id] ?? []), r]; });
export const pushMiRun = (id: string, r: ScoreRun) => updatePlatform((p) => { p.miRuns[id] = [...(p.miRuns[id] ?? []), r]; });
export const setCheck = (cl: string, item: string, on: boolean) => updatePlatform((p) => { p.checklists[cl] = { ...(p.checklists[cl] ?? {}), [item]: on }; });
export const resetChecklist = (cl: string) => updatePlatform((p) => { p.checklists[cl] = {}; });
export const saveStory = (slot: string, st: Story) => updatePlatform((p) => { p.stories[slot] = st; });

/** Profile = profile.json overridden by the Profile page's saved values. */
export function useProfile(): Record<string, any> {
  const s = useStore();
  return { ...(profileDefaults as Record<string, any>), ...(s.profile ?? {}) };
}
const list = (v: unknown) => (Array.isArray(v) ? v.filter(Boolean).join(', ') : String(v ?? ''));
export function profileTokens(p: Record<string, any>): Record<string, string> {
  const deg = String(p.degree ?? '');
  const comma = deg.lastIndexOf(',');
  const skills = Array.isArray(p.skills) ? p.skills.slice(0, 6) : p.skills;
  return {
    name: String(p.name ?? ''),
    degree: p.degreeOnly ?? (comma > 0 ? deg.slice(0, comma).trim() : deg),
    university: p.university ?? (comma > 0 ? deg.slice(comma + 1).trim() : ''),
    cgpa: String(p.cgpa ?? ''),
    internship: String(p.internship ?? p.experience ?? ''),
    certificates: list(p.certificates),
    skills: list(skills),
    experience: String(p.experience ?? ''),
    background: String(p.background ?? ''),
    role: String(p.targetRole ?? ''),
  };
}
export const fillTokens = (t: string, tok: Record<string, string>) =>
  t.replace(/\{\{\s*(\w+)\s*\}\}/g, (m, k) => (tok[k] !== undefined && tok[k] !== '' ? tok[k] : m));
