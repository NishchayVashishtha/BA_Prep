# MASTER PROMPT: Build "PS Launchpad", a 13-day Business Analyst interview prep site

You are a senior full-stack engineer, a CFA-charterholder finance instructor, an ex-consulting case coach and a placement trainer in one. Build a personal, static, offline-capable website that is the ONLY resource I need to go from zero to interview-ready for ONE role: Business Analyst at Preferred Square (PS), Gurugram. All content in simple, clear English (short Hinglish tip boxes allowed where they genuinely help).

Do not ask me questions unless truly blocked. Make sensible decisions, log them in ASSUMPTIONS.md, write all content yourself, and keep going phase by phase until everything is complete.

---

## 0. MY PROFILE (store in `src/data/profile.json`, editable on a Profile page)

- Name: Nishchay Vashishtha
- Degree: B.Tech CSE (2023–27), BML Munjal University, CGPA 7.33, no backlogs
- Experience: UI/UX Design Intern, Rannlab (Jun–Jul 2025)
- Certificates: Google Data Analytics, Microsoft Power BI, Vanderbilt Prompt Engineering
- Resume skills (all testable, all must be defendable): Excel (modelling, pivots, lookups), PowerPoint (executive decks), SQL (CTEs, window functions), Python (pandas, NumPy, SciPy), Power BI (DAX), prompt engineering, financial and operating data analysis, working capital, unit economics, customer LTV, peer benchmarking, feasibility and root-cause analysis, KPI monitoring
- Background: CS student moving into finance and consulting. Teach accounting, valuation, corporate finance, case solving and aptitude from absolute zero.
- Study capacity: 8 hours/day default (setting: 6/8/10; plan rescales)
- Ignore portfolio projects and the Associate Engineer role.

Personalisation: HR answers (TMAY 30s/60s/2min, why BA, why consulting, why PS, why CS→finance, strengths/weaknesses, 5-year goal, why hire you) are generated from profile values inserted into well-written templates. Also provide 2 fully written sample answers using a fictional candidate.

---

## 1. TARGET JOB (use ONLY these facts; never invent anything about PS)

Business Analyst, Preferred Square Analytics Pvt Ltd, Sector 48 Gurugram. Full-time, joins June 2027, hybrid. Listed pay: INR 7,38,848 p.a., also described as "Fixed 5.9 LPA" (unclear; needs HR clarification).
Responsibilities: support Consultants on strategy, investment and portfolio mandates; build financial and valuation models from scratch; due diligence, feasibility studies, transaction analysis (financial, commercial, operational); quantitative and qualitative industry research; analyse financial and operating data for trends and risks; KPI monitoring and peer benchmarking; business plans, fundraising materials, strategy presentations; use AI tools and prompt engineering for modelling, research and decks; incorporate feedback; communicate clearly.
Requirements: Excel and PowerPoint proficiency; interest in finance/valuation (prior knowledge preferred, not mandatory); CFA a plus; AI tools; analytical, research, attention to detail; excellent written and verbal communication.
Process (all rounds eliminate):
- Pre-Placement Talk: 7 Dec 2026, 11:30–12:30 IST, on campus
- Online Assessment: 9 Dec 2026, 11:30–12:30 IST, virtual, 60 min, FORMAT UNKNOWN
- Personal Interviews: 10 Dec 2026, 9:30–17:00 IST, on campus; results 7 PM

---

## 2. TECH STACK AND ARCHITECTURE

- Astro (static output) + MDX content collections + React islands for interactive widgets. Tailwind CSS.
- No backend, no paid APIs. Deploys free on GitHub Pages or Netlify (steps in README).
- Search: Pagefind, opened with Ctrl/Cmd+K.
- Formulas: KaTeX.
- Charts for DI questions: rendered from JSON (table, bar, line, pie, stacked bar).
- In-browser SQL playground: sql.js with the SQL dataset preloaded (Run, Hint, Solution, Compare-with-expected).
- Storage: localStorage with Export/Import progress as JSON.
- PWA with service worker; must work offline on a phone.
- All content in `/src/content/**` as MDX/JSON, never hard-coded in components.
- `CLAUDE.md` in repo root: project rules, folder map, schemas, quality checklist, current phase.
- `CONTENT_STATUS.md`: checklist per phase and module with live counts vs targets and a "Needs human check" list.

---

## 3. UX REQUIREMENTS

- Clean, minimal, readable. Dark/light mode. Mobile-first. Print stylesheet for cheat sheets.
- Sidebar by module, breadcrumbs, prev/next lesson, "On this page" TOC, reading time.
- **Dashboard (home):** countdowns to OA (9 Dec 11:30) and interview (10 Dec 9:30); today's hour-by-hour plan with P0/P1/P2 tags; "next best action"; readiness score; progress per module; weak topics from quiz results; streak; study-hours heatmap; due flashcards; due revision items.
- **Roadmap:** 13 days (Section 7) as a timeline; tasks link to lessons; checkboxes with timestamps; each day's 30-min end-of-day test.
- **Re-planner:** if I fall behind, unfinished P0 carries to the next day, P2 is dropped first, then P1; P0 is never dropped. Rescales to the hours setting.
- **Callouts:** Tip, Hinglish Tip, Interview Alert, Common Mistake, Real-world Example, VERIFY ON THE DAY.
- **Focus tools:** Pomodoro 50/10, focus mode (only current task visible), case timer, spoken-answer timer, 2-minute pitch checklist.
- **Rituals:** morning 5-min plan screen; end-of-day review form (what I learned, 3 formulas to remember, what I'll fix tomorrow); auto revision list at D+1, D+3, D+7.
- Accessible: keyboard navigation, contrast, semantic HTML.

---

## 4. LESSON TEMPLATE (every lesson, all 11 sections, in this order)

1. TL;DR card ("if I only have 20 minutes": 5–8 bullets + key formulas)
2. Learning objectives
3. Why this matters at PS (link to the specific JD responsibility)
4. L0 Intuition: plain language and analogy
5. L1 Mechanics: formulas, steps, shortcuts
6. L2 Worked examples: step by step, with target solve time
7. Common mistakes
8. Practice questions: Easy/Medium/Hard, hint, step-by-step solution, Mark as done
9. Mini quiz (timed, MCQ + numeric)
10. L3 Interview angle: how a consulting/advisory interviewer pushes; 3–5 questions with model answers and follow-ups
11. Further reading (from `links.json`)

Frontmatter: `id, module, title, priority (P0|P1|P2), estMinutes, prerequisites[], days[]`

---

## 5. CONTENT SCHEMAS (enforce with Zod)

Practice / quiz question:
`id, module, topic, priority, difficulty (easy|medium|hard), type (mcq|numeric|sql|pandas|dax|text), question, data? (table/chart JSON or dataset reference), options?, correctIndex?, answer?, solverRef? (name of a function in /scripts/solvers), tolerance?, unit?, hint, solutionSteps[], commonMistake, interviewFrequency (low|medium|high), estimatedSeconds, tags[]`

Interview question:
`id, category, question, whatInterviewerIsTesting, modelAnswer, followUps[], commonMistakes[], priority`

Case:
`id, title, type (profitability|market-entry|M&A|pricing|growth|investment|valuation|DD|benchmarking), prompt, data (tables), interviewerScript[], modelSolution (structure, math, recommendation), scorecard[], estimatedMinutes`

Flashcard:
`id, topic, deck (concept|formula|numbers), priority, front, back` (SM-2 scheduling: Again/Hard/Good/Easy; daily queue capped by time budget)

Mock OA:
`id, sections[{name, minutes, questionIds[]}], timeStrategy`

---

## 6. DATA AND SOLVERS (generate yourself, deterministic, fixed seed)

Write Python scripts in `/scripts/` that generate:
1. **Fictional Indian companies** (5–6, fictional names, INR crore): 3–5 years of income statement, balance sheet and cash flow that BALANCE and LINK (script asserts it). Used across accounting, ratios, working capital, DCF, comps and DD red-flag exercises.
2. **Comps and precedents set:** 8–10 fictional peers with market data, debt, cash and EBITDA for EV/multiple exercises.
3. **DI datasets:** tables and charts for 60+ DI questions.
4. **SQL / pandas dataset:** one fictional advisory-relevant dataset (e.g., portfolio companies, monthly KPIs, transactions, customers) in SQLite + CSV.
5. **Excel workbooks** (openpyxl) for guided exercises: starter file + solved file with live formulas (3-statement build, DCF with sensitivity table, comps table, loan amortisation, pivots, lookups).

**Solvers:** `/scripts/solvers/` holds Python reference functions (NPV, IRR, XIRR, CAGR, WACC, CAPM, DCF, TV, EV bridge, ratios, CCC, break-even, LTV, SI/CI, TSD, P&C, probability and others). Every numeric answer is produced by a solver call or a checkable expression. Never compute numbers by hand.

All companies, people and deals are fictional. Never use real company financials as if they were current fact.

---

## 7. MODULES, PRIORITIES AND TARGETS

Priority rules: OA P0 = quant + DI, accounting/finance MCQs, Excel, logical reasoning, verbal. OA P1 = SQL/Python short questions, case/situational. Interview P0 = finance and valuation, Excel/PPT, structured case thinking, HR/fit, resume-skill defence.

Per-lesson targets: P0 = ≥5 worked examples, ≥15 practice (≥20 for aptitude), 10 flashcards, 10-question quiz. P1 = 3 / 10 / 8 / 8. P2 = 2 / 6 / 6 / 5.

- **M1 Accounting from zero (P0):** accounting equation, journal entries, three statements and linkages, depreciation, inventory methods, revenue recognition basics, ratio analysis (liquidity, profitability, leverage, efficiency, DuPont), working capital and CCC, break-even, unit economics, CAC/LTV, Ind AS vs IFRS overview (P2).
- **M2 Corporate finance and valuation (P0):** TVM, NPV/IRR/payback, CFO/FCFF/FCFE, CAPM, WACC, DCF step by step on a fictional Indian company, terminal value (Gordon + exit multiple), EV-to-equity bridge, trading comps, precedents, multiples (EV/EBITDA, P/E, P/B, EV/Sales), sensitivity tables, LBO basics (P1), SOTP (P1), football field, CFA L1 overview and how to talk about it.
- **M3 Consulting skills (P0/P1):** MECE, issue trees, hypothesis-driven approach, frameworks (profitability, market entry, M&A, pricing, growth, investment appraisal), market sizing (20 India-specific solved), due diligence (financial/commercial/operational, red flags), feasibility studies, business plan structure, fundraising materials (teaser, IM, pitch deck), investor types (PE, VC, family offices, AIFs), 15 full cases per the Case schema.
- **M4 Excel and PowerPoint (P0):** top 60 functions with examples, 40 shortcuts, modelling best practice (colour coding, no hardcodes, checks), 30 guided exercises with downloadable starter/solved workbooks, consulting slides (action titles, Pyramid Principle, storyline, chart choice) with 3 worked storylines.
- **M5 Quant + DI (P0):** percentages, ratio & proportion, averages, profit & loss, SI/CI, TSD, time & work, mixtures, number system, P&C, probability, algebra, DI (tables, bar, line, pie, caselets), data sufficiency, approximation and speed maths. 300+ questions total.
- **M6 Logical reasoning (P0):** series, coding-decoding, blood relations, seating, puzzles, syllogisms, direction sense, analytical reasoning. 150+ questions.
- **M7 Verbal and business communication (P0):** RC, grammar, sentence correction, para jumbles, vocabulary, business emails, answer-first speaking. 120+ questions.
- **M8 Data skills, revision-grade (P1):** SQL (joins, CTEs, windows, cohort/retention, dedup, running totals) 40 Qs; pandas 25; DAX 25 (valid syntax only); stats (hypothesis tests, correlation, regression, A/B, diff-in-diff, outliers) 25; KPI design, LTV/churn definitions.
- **M9 AI for finance and consulting (P1):** prompt library (modelling, research, summarisation, deck outlines, data cleaning), verification (hallucination checks, source triangulation), confidentiality risks, 20 interview Q&As, a narratable demo of an AI-assisted DCF and research brief with accuracy checks.
- **M10 Indian economy and markets (P1):** SEBI, RBI, NSE/BSE, IPO process, GST basics, banking/UPI, startups and funding, M&A, global macro, AI in finance; how to read ET/Mint/BS in 20 minutes; 3-line daily note template; 30 likely questions with answer frameworks. Every live number is marked VERIFY ON THE DAY with where to check.
- **M11 Interview readiness (P0):** line-by-line JD decoder; fit story and honest gap plan; PS research checklist (questions to answer, no invented facts); 15 Pre-Placement Talk questions plus a notes template; CTC clarification script (fixed vs variable, how 5.9 LPA fixed and 7.39 L total might relate, polite HR questions); resume-skill defence bank; internship defence; CGPA answer framework; "why CS → finance"; certificate takeaways; HR bank of 60+ questions with STAR model answers (incl. salary, relocation, June 2027 commitment); 10-slot story bank I fill in; dress, body language, logistics and PPT etiquette.
- **M12 Mocks and Vault (P0):** 5 mock OAs (60 min, mixed sections, palette, mark-for-review, section timers, post-test analysis by topic/time/accuracy plus "what to skip next time"); 3 scripted mock interviews (technical; case + finance; HR + fit) with rubric and saved self-evaluation; Error Notebook (auto-collects wrong/skipped questions, notes, re-test); one-page printable cheat sheets (finance formulas, valuation, Excel, SQL, DAX, frameworks, aptitude formulas, mental-math tables); final 24-hour and 2-hour checklists.

**13-day plan** (data file driving the Roadmap; each day has hour blocks, P-tags, the fixed slots of 20 min flashcards + 15 min Error Notebook + 20 min current affairs + 15 min review, and a 30-min end-of-day test):
- D1 Sat 28 Nov: diagnostic test (40 min), JD decode, accounting equation, journal entries, 3 statements overview, percentages, ratio & proportion
- D2 Sun 29: statement linkages, ratio analysis, working capital + CCC, Excel core functions, profit & loss, averages, SI/CI
- D3 Mon 30: TVM, cash flow types, CAPM/WACC, Excel finance functions, logical reasoning 1, DI intro
- D4 Tue 1 Dec: DCF in depth + guided Excel build, TSD, time & work, mixtures
- D5 Wed 2: comps, precedents, EV bridge, multiples, LBO + SOTP basics, RC + grammar
- D6 Thu 3: MECE, frameworks, market sizing, DI deep dive, P&C, probability
- D7 Fri 4: due diligence, feasibility, business plan, fundraising materials, investor types, PowerPoint storytelling, logical reasoning 2
- D8 Sat 5: Indian markets & economy, SQL/pandas/DAX/stats revision, cases 1–6, data sufficiency
- D9 Sun 6: Mock OA 1 + analysis, AI & prompt engineering, resume-skill defence, speed maths
- D10 Mon 7: Pre-Placement Talk, company notes, HR/behavioural prep, cases 7–12
- D11 Tue 8: Mock OA 2 & 3, Error Notebook repair, mock interviews 1 & 2
- D12 Wed 9: 30-min formula warm-up, OA 11:30, rest, mock interview 3 (HR), story polish
- D13 Thu 10: 45-min morning checklist, logistics, mindset, thank-you note template

Topics not assigned to a day (e.g., number system, algebra, cases 13–15) fill P1/P2 slots; record placement in CONTENT_STATUS.md.

---

## 8. SOURCES, ORIGINALITY AND ACCURACY

- Base structure and teaching approach on the best free resources: Damodaran Online, Zerodha Varsity, Khan Academy (finance and statistics), CFI free material, Wall Street Prep/Macabacus free guides, Mode SQL Tutorial, Victor Cheng's case material, PrepLounge, Barbara Minto (Pyramid Principle), RS Aggarwal/Arun Sharma (patterns only), Microsoft Excel and DAX Guide docs.
- All explanations, examples, questions, cases and answers must be ORIGINAL. Do not copy or closely paraphrase textbook problems; mirror patterns only.
- Further reading: name the resource precisely (module/chapter/video title). Link only to stable home or official pages. Never invent deep URLs. All links live in `links.json`, each tagged `"verify": true`.
- Never fabricate statistics, PS company facts, or regulatory numbers. Anything time-sensitive (repo rate, inflation, GDP, index levels, tax/GST rates, current deals) uses the VERIFY ON THE DAY callout with where to check.

---

## 9. QUALITY GATES (mandatory, `npm run validate`)

1. **Run every answer.** Recompute every numeric answer via its solver/expression and FAIL on mismatch beyond tolerance. Execute every SQL solution against the SQLite dataset and every pandas solution in Python; FAIL if output differs from expected.
2. **Financial integrity.** Assert every generated balance sheet balances and every cash flow statement reconciles to change in cash; assert DCF and EV bridge exercises tie out.
3. **Schemas.** Validate all content against Zod schemas.
4. **Completeness.** FAIL on missing template sections, empty sections, missing solutionSteps, missing priority, and the strings "TODO", "TBD", "lorem", "coming soon", "placeholder".
5. **Links.** FAIL on any external URL not in `links.json`; check internal links.
6. **Report.** Print counts per module (lessons, worked examples, practice, flashcards, quizzes, cases, interview Q&As) against targets.
7. **Expert review pass** after each phase: re-read all worked examples and a 10% random sample of questions as a strict CFA-charterholder and consulting interviewer; fix errors; add missing follow-ups; log anything uncertain under "Needs human check".

---

## 10. BUILD PLAN (follow in order; commit after each phase; print a short status report — done, counts, next — and continue automatically)

Day 1 begins tomorrow morning, so Phase 1 must be lean and fast.

- **Phase 1 (tonight):** scaffold, layout, dark mode, Profile, progress storage, lesson reader, quiz runner + Error Notebook, flashcards, Dashboard, Roadmap with 13-day data, CLAUDE.md, CONTENT_STATUS.md, company-data generator and solvers, validator. Full content for Day 1 topics + diagnostic test. Validate + build, then print exactly: "START STUDYING DAY 1 NOW" with `npm install && npm run dev`.
- **Phase 2:** content for Days 2–3 (M1 remaining, M2 TVM/CAPM/WACC, M4 core + finance functions, M5 topics for those days, M6 part 1, DI charts).
- **Phase 3:** Days 4–5 (DCF build, valuation, verbal), search, re-planner, readiness score, weak-topic detector.
- **Phase 4:** Days 6–8 (M3 consulting, market sizing, cases 1–6, M8, M10, data sufficiency, P&C/probability).
- **Phase 5:** Mock OA mode + Mock OA 1, M9, M11 (resume defence, HR bank, PPT kit, CTC script), cases 7–12, focus tools, rituals.
- **Phase 6:** Mock OAs 2–5, 3 mock interviews, cases 13–15, cheat sheets, final checklists, PWA, print CSS.
- **Phase 7:** polish, full validation, accessibility, README with setup/deploy, SUMMARY.md with counts vs targets and how to start each morning.

If a target is not met in one pass, continue in additional passes until it is. Do not stop at skeletons or sample content. If you run low on budget, finish the current phase to its gates, update CONTENT_STATUS.md, commit and stop cleanly; never leave half-written files.

---

## 11. DEFINITION OF DONE

- `npm run build` and `npm run dev` work; GitHub Pages deploy documented.
- All modules meet their targets; `npm run validate` passes with zero failures.
- Every numeric, SQL and pandas answer verified by execution.
- Dashboard, Roadmap, re-planner, quizzes, Error Notebook, flashcards, mock OA mode, timers and search all work offline on mobile and desktop.
- I could follow only this site from tonight to 10 Dec and walk in interview-ready.
