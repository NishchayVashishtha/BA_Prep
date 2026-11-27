# PS Launchpad

A static, offline-capable study site for one goal: the Business Analyst interview at Preferred Square (PS), Gurugram.
Astro 7 + MDX + React islands + Tailwind 4 + KaTeX + Pagefind. No backend. Progress is stored in your browser (localStorage).

## Setup

```bash
npm install
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # numpy, pandas, scipy, openpyxl (validators/generators)
```
Node 22+ is required. Always run Python as `.venv/bin/python`.

## Commands

| Command | What it does |
|---|---|
| `npm run dev` | Dev server at http://localhost:4321 (no service worker, no search index). |
| `npm run build` | `astro build`, then Pagefind search index, then the service-worker precache list (`tools/precache.mjs`). Output in `dist/`. |
| `npm run preview` | Serves `dist/` (use this to test search, PWA and offline mode). |
| `npm run validate` | All quality gates: `scripts/validate.py` (every numeric answer, SQL, schema, links) then `astro sync` (Zod schemas). |

Environment variables for hosting under a sub-path: `BASE=/repo-name` and optionally `SITE=https://user.github.io`.

## Content model

All content lives in `src/content/**` (MDX lessons, JSON questions/flashcards/interview/cases/mocks) and `src/data/*.json`
(curriculum, plan, links, profile). Components never hard-code content. The exact formats, ids, schemas, solver functions and
quality rules are in **[CLAUDE.md](CLAUDE.md)** (binding contract); the full spec is `master_prompt.md`.
Files whose name starts with `_` are ignored by the content loaders.

## Features

Dashboard (countdowns, today's plan, readiness, weak topics, streak, heatmap, due flashcards and revisions), 13-day roadmap with
a re-planner (unfinished P0 carries forward and is never dropped; P2 then P1 are dropped to fit the 6/8/10 h setting), lessons with
practice and quizzes, SM-2 flashcards, Error Notebook, timed mock tests, cases, SQL playground, focus tools (`/focus/`),
daily review rituals (`/review/`), cheat sheets with print styles, and search (Ctrl/Cmd+K). Export/Import your progress on `/profile/`.

## Deploy: GitHub Pages

1. Push the repo to GitHub (default branch `main`).
2. Repo Settings, Pages, Build and deployment: Source = **GitHub Actions**.
3. The workflow `.github/workflows/deploy.yml` builds with `BASE=/<repo-name>` and `SITE=https://<owner>.github.io` and publishes `dist/`.
   (If you use a custom domain or a `<user>.github.io` repo, set `BASE: /` in the workflow.)
4. Push to `main`; the site appears at `https://<owner>.github.io/<repo-name>/`.

## Deploy: Netlify

1. New site from Git (or drag-and-drop the `dist/` folder after `npm run build`).
2. Build command `npm run build`, publish directory `dist` (also set in `netlify.toml`). No `BASE` needed (site root).
3. Deploy. The Python validators are not needed on Netlify; run `npm run validate` locally first.

## Using it on a phone

- Open the deployed URL once on Wi-Fi; the service worker downloads every page, the search index, data and downloads.
- **Android (Chrome):** menu, "Install app" / "Add to Home screen". **iPhone (Safari):** Share, "Add to Home Screen".
- After the first visit everything works offline (airplane mode). When a new version is deployed you get a "New version available, Reload" prompt.
- Progress is per browser/device. Use Profile, Export JSON, and Import JSON to move it between devices; export regularly as a backup.
- Use the drawer menu (top-left) to navigate; the Focus button (top-right) shows only your current task.

## Project layout

```
src/content/      lessons (mdx), questions, flashcards, interview, cases, mocks, ...
src/data/         profile, curriculum, plan, links
src/islands/      React islands (dashboard, quiz, mock runner, flashcards, focus, review, ...)
src/components/   Astro components injected into MDX (Callout, WorkedExample, PracticeSet, ...)
src/lib/          storage (localStorage), SM-2, planner, grading, markdown rendering
tools/            service-worker template and post-build precache script
scripts/          Python generators, solvers and the validator
```
