import { useMemo, useState } from 'react';
import type { PQuestion } from '../lib/types';
import QuestionCard from './QuestionCard';
import { useStore } from '../lib/useStore';

const order = { easy: 0, medium: 1, hard: 2 } as const;
export default function PracticeSet({ questions, lesson }: { questions: PQuestion[]; lesson: string }) {
  const store = useStore();
  const [diff, setDiff] = useState<'all' | 'easy' | 'medium' | 'hard'>('all');
  const [hideDone, setHideDone] = useState(false);
  const qs = useMemo(() => [...questions].sort((a, b) => order[a.difficulty] - order[b.difficulty]), [questions]);
  const shown = qs.filter((q) => (diff === 'all' || q.difficulty === diff) && !(hideDone && store.done[q.id]));
  const doneN = qs.filter((q) => store.done[q.id]).length;
  return (
    <section aria-label={`Practice questions for ${lesson}`} className="not-prose">
      <div className="mb-3 flex flex-wrap items-center gap-2 text-sm">
        <strong>{doneN}/{qs.length} done</strong>
        <div className="ml-2 flex gap-1" role="group" aria-label="Filter difficulty">
          {(['all', 'easy', 'medium', 'hard'] as const).map((d) => (
            <button key={d} className={`btn !py-1 ${diff === d ? 'btn-primary' : ''}`} aria-pressed={diff === d} onClick={() => setDiff(d)}>{d}</button>))}
        </div>
        <label className="ml-auto flex items-center gap-1.5"><input type="checkbox" checked={hideDone} onChange={(e) => setHideDone(e.target.checked)} /> Hide done</label>
      </div>
      <div className="space-y-4">{shown.map((q, i) => <QuestionCard key={q.id} q={q} index={qs.indexOf(q)} />)}</div>
      {shown.length === 0 && <p className="sub">Nothing to show with these filters.</p>}
    </section>
  );
}
