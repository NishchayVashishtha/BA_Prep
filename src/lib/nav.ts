/** Single source of truth for navigation. `primary` shows in the header; the rest go under "More". */
export interface NavItem { href: string; label: string; primary?: boolean }
export const NAV: NavItem[] = [
  { href: '', label: 'Dashboard', primary: true },
  { href: 'roadmap/', label: 'Roadmap', primary: true },
  { href: 'learn/', label: 'Lessons', primary: true },
  { href: 'flashcards/', label: 'Flashcards', primary: true },
  { href: 'cases/', label: 'Cases', primary: true },
  { href: 'sql/', label: 'SQL', primary: true },
  { href: 'focus/', label: 'Focus', primary: true },
  { href: 'review/', label: 'Daily review' },
  { href: 'outline/', label: 'Outline' },
  { href: 'errors/', label: 'Error Notebook' },
  { href: 'mock/m12-diagnostic/', label: 'Diagnostic test' },
  { href: 'interviews/', label: 'Mock interviews' },
  { href: 'hr/', label: 'HR answers' },
  { href: 'cheatsheets/', label: 'Cheat sheets' },
  { href: 'checklists/', label: 'Checklists' },
  { href: 'downloads/', label: 'Downloads' },
  { href: 'profile/', label: 'Profile' },
];
