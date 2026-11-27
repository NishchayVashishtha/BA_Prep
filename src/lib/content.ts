import { getCollection } from 'astro:content';
import { md, mdInline } from './md';
import { curriculum } from './data';
import type { PQuestion, PCard, CurrModule } from './types';

export function prepQuestion(q: any, lesson: string, set: 'practice' | 'quiz'): PQuestion {
  const isCode = ['sql', 'pandas', 'dax'].includes(q.type);
  let answerHtml: string | undefined;
  if (q.type === 'text') answerHtml = md(q.answer);
  else if (isCode) answerHtml = md('```' + (q.type === 'dax' ? 'text' : q.type) + '\n' + String(q.answer ?? '') + '\n```');
  return {
    id: q.id, lesson, module: q.module, topic: q.topic, priority: q.priority, difficulty: q.difficulty,
    type: q.type, questionHtml: md(q.question), data: q.data,
    optionsHtml: q.options?.map((o: string) => mdInline(o)), correctIndex: q.correctIndex,
    answer: q.answer, answerHtml, tolerance: q.tolerance, unit: q.unit,
    hintHtml: md(q.hint), stepsHtml: q.solutionSteps.map((s: string) => mdInline(s)),
    mistakeHtml: md(q.commonMistake), estimatedSeconds: q.estimatedSeconds, tags: q.tags ?? [],
    interviewFrequency: q.interviewFrequency, set,
  };
}

export async function allQuestions(): Promise<PQuestion[]> {
  const col = await getCollection('questions');
  const out: PQuestion[] = [];
  for (const e of col) {
    for (const q of e.data.practice) out.push(prepQuestion(q, e.data.lesson, 'practice'));
    for (const q of e.data.quiz) out.push(prepQuestion(q, e.data.lesson, 'quiz'));
  }
  return out;
}

export async function allCards(): Promise<PCard[]> {
  const col = await getCollection('flashcards');
  return col.flatMap((e) => e.data.cards.map((c) => ({
    id: c.id, lesson: e.data.lesson, module: e.data.module, topic: c.topic, deck: c.deck,
    priority: c.priority, frontHtml: md(c.front), backHtml: md(c.back),
  })));
}

export interface LessonInfo { id: string; title: string; module: string; priority: string; estMinutes: number; ready: boolean; days: number[]; summary?: string }

/** Curriculum merged with actual MDX lessons. Ready iff MDX exists. */
export async function loadOutline() {
  const mdx = await getCollection('lessons');
  const readyMap = new Map(mdx.map((e) => [e.id, e]));
  const modules: (CurrModule & { lessons: (LessonInfo & { topics?: string[]; outline?: string[] })[] })[] = [];
  const seen = new Set<string>();
  for (const m of curriculum.modules) {
    const lessons = m.lessons.map((l) => {
      seen.add(l.id);
      const e = readyMap.get(l.id);
      return { ...l, module: m.id, days: l.days ?? [], ready: !!e,
        title: e?.data.title ?? l.title, priority: e?.data.priority ?? l.priority,
        estMinutes: e?.data.estMinutes ?? l.estMinutes, summary: e?.data.summary };
    });
    modules.push({ ...m, lessons });
  }
  // MDX lessons missing from curriculum -> attach to module (or create)
  for (const e of mdx) {
    if (seen.has(e.id)) continue;
    let m = modules.find((x) => x.id === e.data.module);
    if (!m) { m = { id: e.data.module, title: e.data.module.toUpperCase(), lessons: [] }; modules.push(m); }
    m.lessons.push({ id: e.id, title: e.data.title, priority: e.data.priority, estMinutes: e.data.estMinutes,
      module: e.data.module, days: e.data.days, ready: true, summary: e.data.summary });
  }
  modules.sort((a, b) => parseInt(a.id.slice(1)) - parseInt(b.id.slice(1)));
  const flat = modules.flatMap((m) => m.lessons);
  return { modules, flat, readyIds: flat.filter((l) => l.ready).map((l) => l.id), mdx };
}
