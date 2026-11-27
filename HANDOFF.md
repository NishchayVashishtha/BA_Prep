# HANDOFF — continue building PS Launchpad

For any agent or human picking this up (no Claude-specific tooling needed). Read in this order:
1. `master_prompt.md`: the original spec and source of truth for goals, targets and dates.
2. `CLAUDE.md`: the **binding content and engineering contract** (formats, components, schemas, solver names, rules). The name is historical; it applies to every agent. `AGENTS.md` points here too.
3. This file covers current state, how to work, and what's next.
4. `CONTENT_STATUS.md` holds counts, placements and the **Needs human check** list. `ASSUMPTIONS.md` logs decisions taken without asking.

## 1. What this is
A static, offline-capable (PWA) study site that takes a CS student from zero to interview-ready for a Business Analyst role at Preferred Square, Gurugram.
- Online assessment: 9 Dec 2026, 11:30 IST.
- Interviews: 10 Dec 2026.

Stack: Astro 7 + MDX + React islands + Tailwind 4 + KaTeX + Pagefind + sql.js. Python (numpy/pandas/scipy/openpyxl) is used for data generation and validation. No backend.

## 2. State as of 2026-11-27 (commit history has the details)
**Platform: complete.** Every app feature in master_prompt §2–§3 and §10 is built and browser-tested, including offline:
- **Daily study tools:**
  - dashboard (countdowns, plan, next action, readiness, weak topics, streak, heatmap, due cards/revisions)
  - 13-day roadmap with the 6/8/10 h rescale
  - re-planner: P0 carries over and is never dropped; P2 is dropped first, then P1
- **Practice:**
  - lesson reader
  - practice and quiz runner
  - Error Notebook
  - SM-2 flashcards
  - mock OA runner (palette, mark-for-review, section timers, analysis)
- **Interview prep:**
  - case runner and scorecards
  - mock-interview runner and rubric
  - HR answers built from profile templates, plus the story bank
- **Reference:**
  - SQL playground (sql.js, offline)
  - cheat sheets (print CSS)
  - checklists
  - downloads
- **Focus tools and rituals:** Pomodoro 50/10, case timer, spoken-answer timer, pitch checklist, focus mode, morning and end-of-day review.
- **Infrastructure:** Ctrl/Cmd+K search, PWA/service worker, GitHub Pages and Netlify deploy config.

**Content: about 25% (pilot).** `npm run validate` gives PASS, 0 failures.

| Area | Ready | Planned (curriculum.json) |
|---|---|---|
| Lessons | 20 / 109 (Day 1–3 topics) | 89 remaining |
| Diagnostic test | ✓ (32 Qs, 40 min) | — |
| Mock OAs | 0 / 5 | `m12-mock-oa-1..5` |
| Cases | 3 / 15 (`case-01..03`) | `case-04..15` |
| Mock interviews | 3 / 3 | — |
| Cheat sheets | 8 | — |
| Checklists | 4 | — |
| HR templates | 11 + 2 samples + 10 story slots | HR bank 60+ Qs (M11 lessons) |
| SQL / pandas starter banks | 12 / 5 | SQL 40, pandas 25, DAX 25, stats 25 |
| Excel workbooks | 2 pairs (core, finance functions) | ~30 guided exercises total |

Ready lessons by module:
- m1: 6 of 11
- m2: 3 of 14
- m4: 2 of 10
- m5: 6 of 17
- m6: 2 of 6
- m11: 1 of 11
- m3, m7, m8, m9, m10 and m12 lessons: 0

Run this to list exactly which lessons are missing:
```
.venv/bin/python -c "import json,os;c=json.load(open('src/data/curriculum.json'));[print(l['id'],l['priority'],l['days']) for m in c['modules'] for l in m['lessons'] if not os.path.exists(f\"src/content/lessons/{m['id']}/{l['id']}.mdx\")]"
```

## 3. Setup and commands
```
npm install
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
npm run dev        # local dev server
npm run build      # astro build + pagefind + service-worker precache (tools/precache.mjs)
npx astro preview  # serve dist/ at http://localhost:4321 (detached; stop: npx astro preview stop)
npm run validate   # ALL quality gates (scripts/validate.py) + astro sync (Zod schemas)
.venv/bin/python scripts/validate.py --lesson <lessonId>   # one lesson's files only
.venv/bin/python scripts/validate.py --report-only          # counts vs targets, never fails
```
Generators (deterministic, fixed seed; re-run only when changing data):
- `scripts/gen_companies.py`: 6 fictional companies, statements that balance and link.
- `scripts/gen_comps.py`: peers and precedents.
- `scripts/gen_sql.py`: `public/data/ps.db` and CSVs. After it, re-run `scripts/gen_sql_questions.py`.
- `scripts/gen_excel.py`: the workbooks.

`scripts/README.md` documents each one.

## 4. How to add content (the loop that works)
For each lesson id in `curriculum.json`, follow its `outline[]`, `priority` and `days`:
1. **Brief.** Write objectives, the 5 worked examples with chosen numbers, a question matrix (pattern × difficulty, with distractors drawn from real mistakes), and the interview Qs.
2. **Write the four files** exactly per CLAUDE.md:
   - `src/content/lessons/<m>/<id>.mdx`: 11 H2 sections in the fixed order, injected components, no imports.
   - `src/content/questions/<m>/<id>.json` (practice + quiz)
   - `src/content/flashcards/<m>/<id>.json`
   - `src/content/interview/<m>/<id>.json`
3. **Never hand-compute a number.**
   - Every numeric answer gets a `check` Python expression; every numeric worked example ends with `<Result expr value>`.
   - Both use the solvers in `scripts/solvers` (names listed in CLAUDE.md) or plain arithmetic.
   - SQL `expected` rows must come from *executing* the solution against `ps.db`.
4. **Independent review pass (MANDATORY).** A separate reviewer, acting as a strict CFA charterholder, consulting interviewer or test-setter, re-solves every worked example and at least 30% of the questions, then fixes errors.
   - In the pilot, every review pass found real errors: wrong interview answers, wrong figures in explanations, contradictory examples.
   - Do not skip it.
5. **Validate:** run `validate.py --lesson <id>` until PASS, then the full `npm run validate && npm run build`.
6. **Update `CONTENT_STATUS.md`** (counts and Needs human check), then commit.

Per-lesson targets:
- P0: ≥5 worked examples, ≥15 practice (≥20 for m5/m6), 10 flashcards, 10 quiz, 3–5 interview Qs.
- P1: 3 / 10 / 8 / 8.
- P2: 2 / 6 / 6 / 5.

The validator fails any existing lesson that is under target.

**Parallelising.** The pilot used one orchestrator, mid-level managers (one per module group) and cheap worker models (one per lesson or file set). This works well because files never overlap. Lessons:
- Give each worker the exact paths and tell it to read CLAUDE.md first.
- Workers sharing a scratch directory must use unique filenames, because they overwrote each other's `check.py`.
- Managers must not report "done" before the review pass.

## 5. Recommended next steps (priority order, aligned to the 13-day plan in `src/data/plan.json`)
1. **Day 4–5 content.**
   - m2: DCF step by step plus the guided Excel build, terminal value, EV bridge, comps, precedents, multiples, LBO and SOTP basics.
   - m5: TSD, time & work, mixtures.
   - m7: RC and grammar.
2. **Day 6–8 content.**
   - m3: MECE, frameworks, market sizing (20 India-specific), DD, feasibility, business plan, fundraising materials, investor types.
   - m5: DI deep dive, P&C, probability, data sufficiency.
   - m4: PowerPoint storytelling.
   - m6: logical reasoning part 2.
   - m10: Indian markets.
   - m8: SQL/pandas/DAX/stats lessons and full banks.
   - Cases 4–6.
3. **Mock OAs 1–5** (`src/content/mocks/`). These need large question banks in the m5/m6/m7/m1/m2 styles: 60 min, mixed sections, with `timeStrategy`.
4. **Day 9–11 content.**
   - m9: AI for finance (prompt library, verification, 20 Q&As, narratable AI-assisted DCF demo).
   - m11: resume-skill defence, HR bank of 60+ STAR answers, CTC script, PPT questions, internship and CGPA answers.
   - Cases 7–15.
5. **Remaining m1/m2/m4/m5 lessons and reserve-pool lessons** (`days: []`).
6. **Clear the "Needs human check" list** in `CONTENT_STATUS.md`.

## 6. Known issues and gotchas
- **MDX:** no bare `<` or `{` `}` in prose (use words or KaTeX); no `import` lines; internal links only via `<L id>`, never raw `/learn/...` links, because the base path differs on GitHub Pages.
- **Units:** percent answers are stored in percent units (12.5, not 0.125). An explicit `tolerance` is *absolute*; the default is max(0.01, 0.5% of |answer|).
- **MCQs:** for a numeric MCQ, the correct option must *start with* the number that `check` produces.
- **Banned strings:** `TODO` and `TBD` are banned in upper case; `lorem`, `placeholder` and "coming soon" are banned in any case. HR `{{token}}` syntax is allowed.
- **Fictional names:** "Kaveri Textiles" is reused across m1 lessons with different figures and clashes with "Kaveri Precision Components" in `src/data/companies`. Pick unique names per lesson, or reuse the generated companies with their real generated numbers.
- **Planned-lesson links:** m11-jd-decoder names planned lessons in plain text. Switch them to `<L id>` as those lessons go live.
- **Excel limits:** openpyxl cannot write real Data Tables or Pivots, so the workbooks use formula equivalents and say so.
- **Offline details:** the service worker precaches every file in `dist/` at build time (`tools/precache.mjs`), so rebuild after any content change. On a phone, offline mode needs HTTPS, which GitHub Pages provides.
- **Re-planner carry-over:** carry-over can become large if many days are skipped. This is by design (P0 is never dropped), and the roadmap shows an overflow warning.
- **Browser tests:** the Playwright smoke tests were run from a scratch directory and are not part of the repo. Adding `tests/` is a good follow-up.
- **Personal data:** `src/data/profile.json` holds the student's profile. HR and mock-interview sample answers contain sample facts (June 2027 commitment, relocation, internship details) that the student must replace with true ones.

## 7. Deploy
See `README.md`.
- **GitHub Pages:** `.github/workflows/deploy.yml` builds with `BASE=/<repo>/` on every push to `main`. Enable it once under Settings → Pages → Source: GitHub Actions.
- **Netlify:** `netlify.toml`.
