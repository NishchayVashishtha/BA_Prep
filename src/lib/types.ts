export interface QData {
  kind: 'table' | 'bar' | 'line' | 'pie' | 'stacked-bar';
  title?: string; columns: string[]; rows: (string | number | null)[][]; unit?: string;
}
/** Question prepared at build time: markdown fields rendered to HTML. */
export interface PQuestion {
  id: string; lesson: string; module: string; topic: string; priority: 'P0' | 'P1' | 'P2';
  difficulty: 'easy' | 'medium' | 'hard'; type: 'mcq' | 'numeric' | 'sql' | 'pandas' | 'dax' | 'text';
  questionHtml: string; data?: QData;
  optionsHtml?: string[]; correctIndex?: number;
  answer?: string | number; answerHtml?: string; tolerance?: number; unit?: string;
  hintHtml: string; stepsHtml: string[]; mistakeHtml: string;
  estimatedSeconds: number; tags: string[]; interviewFrequency: string;
  set: 'practice' | 'quiz';
}
export interface PCard {
  id: string; lesson: string; module: string; topic: string; deck: 'concept' | 'formula' | 'numbers';
  priority: 'P0' | 'P1' | 'P2'; frontHtml: string; backHtml: string;
}
export interface CurrLesson {
  id: string; title: string; priority: 'P0' | 'P1' | 'P2'; estMinutes: number; days?: number[];
  prerequisites?: string[]; topics?: string[]; outline?: string[]; ready?: boolean;
}
export interface CurrModule {
  id: string; title: string; priority?: string; summary?: string; lessons: CurrLesson[];
  extras?: { kind: string; id: string; title: string; days?: number[] }[];
}
export interface PlanBlock {
  id: string; start: string; minutes: number; title: string; priority?: 'P0' | 'P1' | 'P2';
  kind: 'lesson' | 'practice' | 'mock' | 'test' | 'fixed' | 'event' | 'review' | 'break'; ref?: string;
}
export interface PlanDay {
  day: number; date: string; weekday: string; theme: string; blocks: PlanBlock[];
  eodTest?: { minutes: number; lessons: string[] };
}
export interface Plan {
  startDate: string; baseHours: number;
  events?: { id: string; label: string; start: string; end: string }[]; days: PlanDay[];
}
export interface LinkItem { id: string; title: string; url: string; topics?: string[]; verify?: boolean }
