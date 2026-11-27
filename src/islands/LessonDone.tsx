import { useStore } from '../lib/useStore';
import { toggleLesson } from '../lib/storage';

export default function LessonDone({ id }: { id: string }) {
  const s = useStore(); const ts = s.lessonsDone[id];
  return (
    <div className="not-prose card my-6 flex flex-wrap items-center gap-3 no-print">
      <button className={`btn ${ts ? '' : 'btn-primary'}`} onClick={() => toggleLesson(id)} aria-pressed={!!ts}>{ts ? '✓ Completed — undo' : 'Mark lesson as complete'}</button>
      {ts ? <span className="text-sm text-muted">Done {new Date(ts).toLocaleString()}. Revision reminders are scheduled at D+1, D+3 and D+7.</span> : <span className="text-sm text-muted">Schedules revision at D+1, D+3, D+7.</span>}
    </div>);
}
