# CONTENT STATUS

Source of truth for outline and placement: `src/data/curriculum.json` and `src/data/plan.json` (owned by the curriculum architect).
The validator and orchestrator update the "Ready" column and counts. A lesson is ready only when its MDX exists.

## Per-lesson targets (CLAUDE.md)

| Priority | Worked examples | Practice | Flashcards | Quiz | Interview Qs |
|---|---|---|---|---|---|
| P0 | 5 | 15 (20 for m5/m6) | 10 | 10 | 3-5 |
| P1 | 3 | 10 | 8 | 8 | 3-5 |
| P2 | 2 | 6 | 6 | 5 | 3-5 |

## Per-phase checklist

| Phase | Scope | Status |
|---|---|---|
| Pilot (Phase 1) | App, full outline, Days 1-3 lessons (20 lessons) + diagnostic test | in progress |
| Phase 2 | Days 2-3 content: remaining M1, M2 TVM/CAPM/WACC, M4 core + finance, M5 topics for those days, M6 part 1, DI charts | not started |
| Phase 3 | Days 4-5: DCF build, valuation, verbal; search, re-planner, readiness, weak-topic detector | not started |
| Phase 4 | Days 6-8: M3 consulting, market sizing, cases 1-6, M8, M10, data sufficiency, P&C and probability | not started |
| Phase 5 | Mock OA mode + Mock OA 1, M9, M11, cases 7-12, focus tools, rituals | not started |
| Phase 6 | Mock OAs 2-5, 3 mock interviews, cases 13-15, cheat sheets, final checklists, PWA, print CSS | not started |
| Phase 7 | Polish, full validation, accessibility, README, SUMMARY.md | not started |

## Per-module checklist (planned outline)

Targets column = total worked examples / practice / flashcards / quiz Qs required if every planned lesson is written.

| Module | Priority | Lessons planned | P0/P1/P2 lessons | Lessons ready | Est. hours | Not scheduled in plan | Targets (worked / practice / flash / quiz) |
|---|---|---|---|---|---|---|---|
| m1 Accounting from zero | P0 | 11 | 9/1/1 | 11 | 8.9 | 2 | 50 / 151 / 104 / 103 |
| m2 Corporate finance & valuation | P0 | 14 | 10/3/1 | 14 | 11.5 | 2 | 61 / 186 / 130 / 129 |
| m3 Consulting skills | P0 | 16 | 10/6/0 | 16 | 9.7 | 3 | 68 / 210 / 148 / 148 |
| m4 Excel & PowerPoint | P0 | 10 | 8/2/0 | 10 | 7.8 | 2 | 46 / 140 / 96 / 96 |
| m5 Quantitative aptitude & Data Interpretation | P0 | 17 | 15/2/0 | 17 | 11.3 | 1 | 81 / 320 / 166 / 166 |
| m6 Logical reasoning | P0 | 6 | 5/1/0 | 6 | 3.4 | 1 | 28 / 110 / 58 / 58 |
| m7 Verbal & business communication | P0 | 4 | 4/0/0 | 4 | 2.8 | 0 | 20 / 60 / 40 / 40 |
| m8 Data skills (revision-grade) | P1 | 6 | 0/6/0 | 6 | 3.4 | 2 | 18 / 60 / 48 / 48 |
| m9 AI for finance & consulting | P1 | 4 | 0/4/0 | 4 | 2.2 | 1 | 12 / 40 / 32 / 32 |
| m10 Indian economy & markets | P1 | 6 | 0/6/0 | 6 | 2.9 | 4 | 18 / 60 / 48 / 48 |
| m11 Interview readiness | P0 | 11 | 11/0/0 | 4 | 7.4 | 0 | 55 / 165 / 110 / 110 |
| m12 Mocks & vault | P0 | 4 | 4/0/0 | 0 | 1.5 | 0 | 20 / 60 / 40 / 40 |
| **Total** | | **109** | | **98** | **73.0** | | 477 / 1562 / 1020 / 1018 |

Pilot slice (20 lessons + diagnostic) is fixed in CLAUDE.md; ids, titles, priorities and days are reproduced exactly in curriculum.json.

## Extras planned (banks, cases, mocks, workbooks, cheat sheets)

| Item | Planned | Ready | Placement |
|---|---|---|---|
| Full cases (`case-01`..`case-15`) | 15 | 0 | 1-6 on D8, 7-12 on D10, 13-15 reserve |
| Mock OAs (`m12-mock-oa-1..5`) | 5 | 0 | OA 1 D9, OA 2 and 3 D11, OA 4 and 5 reserve |
| Diagnostic (`m12-diagnostic`) | 1 | 0 | D1 08:00 (40 min); mock JSON + question bank only |
| Mock interviews | 3 | 0 | 1 and 2 on D11, 3 on D12 |
| Cheat sheets (finance, valuation, Excel, SQL, DAX, frameworks, aptitude, mental-math) | 8 (+2 module-level) | 0 | Finance formulas used in D12 warm-up; others available from the module |
| Excel workbooks (30 guided exercises in 6 groups, starter + solved) | 6 workbooks | 0 | A D2, C D3, E D4, F D5, B D10 area reference, D reserve |
| HR bank (60+) | 1 | 0 | D10 with the HR lesson |
| Resume-skill defence bank | 1 | 0 | D9 |
| Pre-Placement Talk questions (15) | 1 | 0 | D10 |
| Market sizing bank (20 solved) | 1 | 0 | D6 |
| AI Q&A bank (20) + prompt library (20) | 2 | 0 | D9 |
| M10 question bank (30) | 1 | 0 | reserve with M10 lessons |
| SQL 40 / pandas 25 / DAX 25 / stats 25 banks | 4 | 0 | D8 (stats bank in reserve with its lesson) |
| Quant 300+, DI 60+, reasoning 150+, verbal 120+ banks | 4 | 0 | follow their module lessons |

## Placement of unassigned topics

Topics not given a day in the master 13-day plan, and where they were placed (all P0 topics are scheduled; no P0 is left in reserve):

| Topic | Placement | Why |
|---|---|---|
| Number system | D3 evening (P1, after DI intro) | Needed before P&C (D6) and data sufficiency (D8) |
| Algebra | Reserve (P1) | Data sufficiency prerequisite is number system, so algebra is optional |
| Time & work, mixtures | D4 (as in plan) | Named in master plan |
| Approximation and speed maths | D9 | Speed maths slot on the Mock OA 1 day |
| Data sufficiency | D8 | Named in master plan; prerequisite number system |
| Syllogisms | D8 | Short P0 lesson, fits the D8 reasoning slot |
| Puzzles | D11 | Leftover P0 reasoning slot, before OA 2 and 3 reviews |
| Analytical reasoning (statements/assumptions) | Reserve (P1) | Lowest OA yield of the reasoning set |
| Depreciation and inventory methods | D12 afternoon | P0 revision slot after the OA, before the final-24h checklist |
| Break-even | D12 afternoon | Same slot |
| Unit economics, CAC and LTV | D9 | Pairs with resume-skill defence (unit economics, customer LTV) |
| Revenue recognition, Ind AS vs IFRS | Reserve (P1 / P2) | Ind AS vs IFRS is P2 per spec |
| Sensitivity tables and football field | Reserve (P1) | The D4 guided Excel build covers the sensitivity table mechanics |
| CFA L1 overview | Reserve (P2) | P2 |
| M&A, pricing and growth, investment-appraisal frameworks | Reserve (P1) | Covered through cases 3, 5 and 6 on D8 |
| Three-statement Excel build, PPT worked storylines | Reserve (P1) | Hours cap |
| Stats for analysts, KPI design | Reserve (P1) | Hours cap |
| IPO process, GST/banking/UPI, startups/funding/M&A, global macro and AI | Reserve (P1) | Only regulators/exchanges and the news-reading routine fit D8 and D10 |
| AI interview Q&A lesson | Reserve (P1) | The M9 bank of 20 Q&As is in the plan on D9 through the other three M9 lessons |
| Excel top-60 reference, shortcuts, modelling best practice | D7, D9, D12 | P0 Excel items absorbed in lighter slots |
| Business emails and answer-first speaking, para jumbles and vocabulary | D6, D1 | P0 verbal items placed early so the habit builds over 12 days |
| Cases 1-6 | D8 | Master plan |
| Cases 7-12 | D10 | Master plan |
| Cases 13-15 | Reserve (P2) | No free slot; use after D11 if ahead, or at 10 h/day |
| Mock OAs 4 and 5 | Reserve | Master plan only schedules OA 1 to 3; use any freed slot, never on D12 or D13 |

"Reserve" = `days: []` in curriculum.json: self-paced pool, dropped first by the re-planner, used when the hours setting is 10 or when the learner is ahead. Reserve lessons total about 9.6 hours of lesson time (see ASSUMPTIONS.md).

## Hours budget

- Base plan: 13 days; D1-D12 each about 8 h of study (480 min +/- 30), D13 is checklist and interview day.
- Total lesson time in the outline: 73 h across 109 lessons; scheduled in the plan: about 63.4 h; reserve about 9.6 h.

## Full Sync Status (2026-11-28) — validator PASS

Ready: 73 of 109 lessons + 12 cases + 2 mocks (diagnostic & mock OA 1) + 4 Excel workbooks.
Columns: status, lesson, priority, WE, practice, quiz, flashcards (have/target). All 73 lessons validated PASS with 0 failures.

| status | lesson | P | WE | practice | quiz | flashcards |
|---|---|---|---|---|---|---|
| OK | m1-accounting-equation | P0 | 6/5 | 20/15 | 10/10 | 10/10 |
| OK | m1-break-even | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m1-ind-as-ifrs | P2 | 2/2 | 6/6 | 5/5 | 6/6 |
| OK | m1-journal-entries | P0 | 5/5 | 21/15 | 10/10 | 10/10 |
| OK | m1-ratio-analysis | P0 | 5/5 | 21/15 | 10/10 | 10/10 |
| OK | m1-revenue-recognition | P1 | 3/3 | 12/10 | 8/8 | 9/8 |
| OK | m1-statement-linkages | P0 | 5/5 | 20/15 | 10/10 | 10/10 |
| OK | m1-three-statements | P0 | 5/5 | 20/15 | 10/10 | 10/10 |
| OK | m1-working-capital-ccc | P0 | 6/5 | 21/15 | 10/10 | 10/10 |
| OK | m11-jd-decoder | P0 | 6/5 | 17/15 | 10/10 | 10/10 |
| OK | m2-capital-budgeting | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-cfa-l1-overview | P2 | 2/2 | 7/6 | 5/5 | 6/6 |
| OK | m2-capm-wacc | P0 | 7/5 | 20/15 | 10/10 | 10/10 |
| OK | m2-cash-flow-types | P0 | 8/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-dcf-step-by-step | P0 | 6/5 | 15/15 | 10/10 | 10/10 |
| OK | m2-ev-equity-bridge | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-lbo-basics | P1 | 4/3 | 12/10 | 8/8 | 8/8 |
| OK | m2-precedent-transactions | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-sotp | P1 | 4/3 | 12/10 | 8/8 | 8/8 |
| OK | m2-terminal-value | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-trading-comps | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m2-tvm | P0 | 9/5 | 20/15 | 10/10 | 10/10 |
| OK | m2-valuation-multiples | P0 | 6/5 | 16/15 | 10/10 | 10/10 |
| OK | m3-ma-framework | P1 | 4/3 | 10/10 | 8/8 | 8/8 |
| OK | m4-excel-core-functions | P0 | 7/5 | 18/15 | 10/10 | 10/10 |
| OK | m4-excel-finance-functions | P0 | 7/5 | 24/15 | 10/10 | 10/10 |
| OK | m4-excel-guided-dcf-build | P0 | 5/5 | 15/15 | 10/10 | 10/10 |
| OK | m5-averages | P0 | 7/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-di-intro | P0 | 6/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-mixtures-alligation | P0 | 6/5 | 20/20 | 10/10 | 10/10 |
| OK | m5-number-system | P1 | 5/3 | 12/10 | 8/8 | 8/8 |
| OK | m5-percentages | P0 | 6/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-profit-loss | P0 | 8/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-ratio-proportion | P0 | 7/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-si-ci | P0 | 6/5 | 22/20 | 10/10 | 10/10 |
| OK | m5-time-work | P0 | 6/5 | 20/20 | 10/10 | 10/10 |
| OK | m5-tsd | P0 | 7/5 | 20/20 | 10/10 | 10/10 |
| OK | m6-blood-relations-direction | P0 | 7/5 | 20/20 | 10/10 | 10/10 |
| OK | m6-series-coding | P0 | 7/5 | 20/20 | 10/10 | 10/10 |
| OK | m7-grammar-sentence-correction | P0 | 6/5 | 30/15 | 10/10 | 10/10 |
| OK | m7-para-jumbles-vocabulary | P0 | 6/5 | 15/15 | 10/10 | 10/10 |
| OK | m7-reading-comprehension | P0 | 6/5 | 16/15 | 10/10 | 10/10 |

Every pilot lesson had an independent Haiku review pass, and every Batch 1 & Batch 2 lesson had an independent review pass (re-solving worked examples and questions); errors found were fixed.

## Needs human check

- Fictional company naming: "Kaveri Textiles" is reused across M1 lessons with different figures and clashes with generated "Kaveri Precision Components"; standardise names and confirm none are real companies.
- Ind AS / Schedule III references (Ind AS 1, 7, 33, 115; prepaid placement) written from memory — check against ICAI/MCA.
- Illustrative rates: 25% / 25.17% tax, 7.0% G-sec, 6.5% ERP (m2-capm-wacc) — in VERIFY callouts; check on the day.
- m2-capm-wacc ex. 4 relevers a food-company peer beta for a cement company; use a same-industry peer.
- m4 workbooks: Data Table and Pivot sheets are formula equivalents (openpyxl cannot write TABLE()/pivots).
- m11-jd-decoder: links to planned lessons are plain text; switch to <L> now that curriculum.json exists. CTC gap marked NEEDS HR CLARIFICATION. Rannlab internship details to be confirmed by student.
- Diagnostic answers recomputed in code, not blind-solved; m6-series-coding q09 difficulty tag (hard) is generous.
- SQL questions not executed yet (public/data/ps.db arrives with M8 in Phase 4).

