import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import path from 'node:path';

const idFromFile = ({ entry }: { entry: string }) => path.basename(entry).replace(/\.[^.]+$/, '');
const pat = (ext: string) => [`**/*.${ext}`, '!**/_*'];

export const Priority = z.enum(['P0', 'P1', 'P2']);
export const Difficulty = z.enum(['easy', 'medium', 'hard']);
export const QType = z.enum(['mcq', 'numeric', 'sql', 'pandas', 'dax', 'text']);
export const Deck = z.enum(['concept', 'formula', 'numbers']);

const lessons = defineCollection({
  loader: glob({ base: './src/content/lessons', pattern: pat('mdx'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(),
    module: z.string().regex(/^m\d+$/),
    title: z.string().min(1),
    priority: Priority,
    estMinutes: z.number().positive(),
    prerequisites: z.array(z.string()).default([]),
    days: z.array(z.number().int()).default([]),
    jd: z.string().optional(),
    summary: z.string().optional(),
  }),
});

const DataCell = z.union([z.string(), z.number(), z.null()]);
const QData = z.object({
  kind: z.enum(['table', 'bar', 'line', 'pie', 'stacked-bar']),
  title: z.string().optional(),
  columns: z.array(z.string()),
  rows: z.array(z.array(DataCell)),
  unit: z.string().optional(),
});

export const Question = z.object({
  id: z.string(),
  module: z.string(),
  topic: z.string(),
  priority: Priority,
  difficulty: Difficulty,
  type: QType,
  question: z.string().min(1),
  data: QData.optional(),
  options: z.array(z.string()).optional(),
  correctIndex: z.number().int().nonnegative().optional(),
  answer: z.union([z.string(), z.number()]).optional(),
  check: z.string().optional(),
  tolerance: z.number().nonnegative().optional(),
  unit: z.string().optional(),
  expected: z.any().optional(),
  orderMatters: z.boolean().optional(),
  solverRef: z.string().optional(),
  hint: z.string().min(1),
  solutionSteps: z.array(z.string().min(1)).min(1),
  commonMistake: z.string().min(1),
  interviewFrequency: z.enum(['low', 'medium', 'high']),
  estimatedSeconds: z.number().positive(),
  tags: z.array(z.string()).default([]),
});

const questions = defineCollection({
  loader: glob({ base: './src/content/questions', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    lesson: z.string(),
    module: z.string(),
    practice: z.array(Question).default([]),
    quiz: z.array(Question).default([]),
  }),
});

const flashcards = defineCollection({
  loader: glob({ base: './src/content/flashcards', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    lesson: z.string(),
    module: z.string(),
    cards: z.array(z.object({
      id: z.string(), topic: z.string(), deck: Deck, priority: Priority,
      front: z.string().min(1), back: z.string().min(1),
    })),
  }),
});

const interview = defineCollection({
  loader: glob({ base: './src/content/interview', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    lesson: z.string(),
    module: z.string(),
    questions: z.array(z.object({
      id: z.string(),
      category: z.enum(['technical', 'case', 'hr', 'fit', 'resume']),
      question: z.string().min(1),
      whatInterviewerIsTesting: z.string().min(1),
      modelAnswer: z.string().min(1),
      followUps: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
      commonMistakes: z.array(z.string()).default([]),
      priority: Priority,
    })),
  }),
});

const Exhibit = z.object({
  title: z.string(), columns: z.array(z.string()), rows: z.array(z.array(DataCell)), unit: z.string().optional(),
});
const cases = defineCollection({
  loader: glob({ base: './src/content/cases', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(),
    title: z.string().min(1),
    type: z.enum(['profitability', 'market-entry', 'M&A', 'pricing', 'growth', 'investment', 'valuation', 'DD', 'benchmarking']),
    priority: Priority.default('P1'),
    difficulty: Difficulty,
    estimatedMinutes: z.number().positive(),
    days: z.array(z.number().int()).default([]),
    prompt: z.string().min(1),
    data: z.array(Exhibit).default([]),
    interviewerScript: z.array(z.object({
      say: z.string().min(1), expect: z.string().min(1), hint: z.string().optional(), reveal: z.string().optional(),
    })).min(1),
    modelSolution: z.object({
      structure: z.string().min(1),
      math: z.array(z.object({
        step: z.string(), expr: z.string().optional(), value: z.number().optional(), unit: z.string().optional(),
      })).default([]),
      recommendation: z.string().min(1),
    }),
    scorecard: z.array(z.object({
      criterion: z.string(), weight: z.number().positive(), excellent: z.string(), poor: z.string(),
    })).min(1),
  }),
});

const mockinterviews = defineCollection({
  loader: glob({ base: './src/content/mockinterviews', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(),
    title: z.string().min(1),
    kind: z.enum(['technical', 'case-finance', 'hr-fit']),
    minutes: z.number().positive(),
    intro: z.string().default(''),
    questions: z.array(z.object({
      id: z.string(), q: z.string().min(1), minutes: z.number().positive(), whatTested: z.string().default(''),
      modelAnswer: z.string().min(1),
      followUps: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    })).min(1),
    rubric: z.array(z.object({ criterion: z.string(), weight: z.number().positive(), good: z.string(), weak: z.string() })).min(1),
  }),
});

const cheatsheets = defineCollection({
  loader: glob({ base: './src/content/cheatsheets', pattern: pat('mdx'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(), title: z.string().min(1), order: z.number().default(99), module: z.string().optional(),
  }),
});

const checklists = defineCollection({
  loader: glob({ base: './src/content/checklists', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(), title: z.string().min(1), when: z.string().default(''),
    items: z.array(z.object({ id: z.string(), group: z.string(), text: z.string().min(1) })).min(1),
  }),
});

const mocks = defineCollection({
  loader: glob({ base: './src/content/mocks', pattern: pat('json'), generateId: idFromFile }),
  schema: z.object({
    id: z.string(),
    title: z.string(),
    minutes: z.number().positive(),
    sections: z.array(z.object({
      name: z.string(), minutes: z.number().positive(), questionIds: z.array(z.string()).min(1),
    })).min(1),
    timeStrategy: z.string().default(''),
  }),
});

export const collections = { lessons, questions, flashcards, interview, cases, mocks, mockinterviews, cheatsheets, checklists };
