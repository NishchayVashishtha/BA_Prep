# PS Launchpad — project rules (read fully before touching anything)

Static, offline-capable study site for ONE goal: Business Analyst interview at Preferred Square (PS), Gurugram.
Full spec: `master_prompt.md` (source of truth). This file is the **binding contract** between all agents.

**Current phase:** Platform completion (all app features) on top of the pilot content (Days 1–3 + diagnostic).

## Team structure
- Orchestrator (Opus): plans, owns this file, integrates, final checks.
- Managers (Sonnet): own a workstream; plan outlines; dispatch Haiku workers; review; run validators.
- Workers (Haiku): write lessons/questions, review, fix.
- Scripts: generation (`/scripts/gen_*.py`), solvers (`/scripts/solvers/`), validation (`/scripts/validate.py`).

## Stack
Astro 7 (static) + @astrojs/mdx + React islands + Tailwind CSS 4 + KaTeX (remark-math/rehype-katex) + Pagefind + sql.js.
Python: `.venv/` at repo root (numpy, pandas, scipy, openpyxl). Always run Python as `.venv/bin/python`.
No backend, no paid APIs. Storage = localStorage (+ export/import JSON).

## Folder map
```
src/
  content.config.ts          Zod schemas for all collections (single source of schema truth)
  content/
    lessons/<module>/<lessonId>.mdx
    questions/<module>/<lessonId>.json      practice + quiz for one lesson (or a bank)
    flashcards/<module>/<lessonId>.json
    interview/<module>/<lessonId>.json      L3 interview-angle Qs / HR banks
    cases/<caseId>.json
    mocks/<mockId>.json
  data/
    profile.json  curriculum.json  plan.json  links.json  companies/*.json  di/*.json
  components/ layouts/ pages/ lib/ islands/
public/  (sql db, xlsx downloads, icons, manifest)
scripts/
  solvers/__init__.py  (+ modules)   reference math — exported names below
  gen_companies.py gen_comps.py gen_di.py gen_sql.py gen_excel.py
  validate.py                        all quality gates (npm run validate)
```

## Module ids
m1 Accounting · m2 Corporate finance & valuation · m3 Consulting · m4 Excel & PowerPoint · m5 Quant + DI ·
m6 Logical reasoning · m7 Verbal & communication · m8 Data skills · m9 AI for finance · m10 Indian economy ·
m11 Interview readiness · m12 Mocks & vault

Lesson id = `<module>-<kebab-slug>`, e.g. `m1-accounting-equation`. Question id = `<lessonId>-p01` (practice) / `<lessonId>-q01` (quiz). Flashcard id = `<lessonId>-f01`. Interview id = `<lessonId>-i01`.

## Pilot slice (fixed ids — do not rename)
| id | title | P | days |
|---|---|---|---|
| m1-accounting-equation | The Accounting Equation | P0 | 1 |
| m1-journal-entries | Journal Entries & Double Entry | P0 | 1 |
| m1-three-statements | The Three Financial Statements | P0 | 1 |
| m1-statement-linkages | How the Three Statements Link | P0 | 2 |
| m1-ratio-analysis | Ratio Analysis & DuPont | P0 | 2 |
| m1-working-capital-ccc | Working Capital & Cash Conversion Cycle | P0 | 2 |
| m2-tvm | Time Value of Money | P0 | 3 |
| m2-cash-flow-types | CFO, FCFF and FCFE | P0 | 3 |
| m2-capm-wacc | CAPM and WACC | P0 | 3 |
| m4-excel-core-functions | Excel Core Functions (lookups, logic, pivots) | P0 | 2 |
| m4-excel-finance-functions | Excel Finance Functions | P0 | 3 |
| m5-percentages | Percentages | P0 | 1 |
| m5-ratio-proportion | Ratio & Proportion | P0 | 1 |
| m5-profit-loss | Profit & Loss | P0 | 2 |
| m5-averages | Averages | P0 | 2 |
| m5-si-ci | Simple & Compound Interest | P0 | 2 |
| m5-di-intro | Data Interpretation: Tables & Bar Charts | P0 | 3 |
| m6-series-coding | Series & Coding-Decoding | P0 | 3 |
| m6-blood-relations-direction | Blood Relations & Direction Sense | P0 | 3 |
| m11-jd-decoder | Decoding the PS Job Description | P0 | 1 |
| m12-diagnostic | Diagnostic Test (40 min) | P0 | 1 | (mock json + question bank only, no lesson mdx) |

## Per-lesson targets
P0: ≥5 worked examples, ≥15 practice (≥20 for m5/m6 aptitude), 10 flashcards, 10 quiz Qs, 3–5 interview Qs.
P1: 3 / 10 / 8 / 8. P2: 2 / 6 / 6 / 5. (m11 non-numeric lessons: practice may be type `text`.)

## Lesson MDX format (STRICT)
Frontmatter:
```yaml
---
id: m1-accounting-equation
module: m1
title: The Accounting Equation
priority: P0
estMinutes: 60
prerequisites: []
days: [1]
jd: "Analyse financial and operating data for trends and risks"   # the JD line this serves
summary: One sentence.
---
```
Body = exactly these 11 H2 headings, in order, each non-empty:
```
## TL;DR
## Learning objectives
## Why this matters at PS
## L0 Intuition
## L1 Mechanics
## L2 Worked examples
## Common mistakes
## Practice questions
## Mini quiz
## L3 Interview angle
## Further reading
```
- **No `import` lines.** These components are injected globally:
  - `<TLDR>…markdown bullets + key formulas…</TLDR>` (inside `## TL;DR`)
  - `<Callout type="tip|hinglish|alert|mistake|example|verify" title="optional">…</Callout>`
    (`verify` = VERIFY ON THE DAY: say what to check and where.)
  - `<WorkedExample title="…" time="3 min" difficulty="easy|medium|hard">` problem, step-by-step solution, then
    `<Result expr="cagr(100, 161.05, 5)*100" value={10} unit="%" />` `</WorkedExample>` — every numeric worked example ends with ≥1 `<Result>`; the validator evaluates `expr` and compares with `value`.
  - `<PracticeSet lesson="<lessonId>" />` (only content of `## Practice questions`, optionally one intro line)
  - `<MiniQuiz lesson="<lessonId>" />` (inside `## Mini quiz`)
  - `<InterviewAngle lesson="<lessonId>" />` (inside `## L3 Interview angle`, after 2–4 lines on how interviewers push)
  - `<FurtherReading items={[{ link: "zerodha-varsity", note: "Module 3 – Fundamental Analysis" }]} />`
  - `<L id="m1-three-statements">text</L>` for internal links to a lesson (never raw `/learn/...` markdown links — base path differs on GitHub Pages).
  - `<Download file="m4-excel-core-functions-starter.xlsx">Starter workbook</Download>` for files in `public/downloads/`.
  - `<Formula>` not needed: use KaTeX `$…$` inline and `$$…$$` display.
- MDX gotchas: never write bare `<` or `{` `}` in prose (write "less than", or use KaTeX). In KaTeX braces are fine. Use `₹` and "crore"/"lakh". Escape nothing else. Tables = GFM markdown tables.
- Hinglish tips: short, only where they genuinely help.
- All examples ORIGINAL; fictional companies/people only. No real-company current financials. No invented PS facts.

## Question JSON (`src/content/questions/<module>/<lessonId>.json`)
```json
{ "lesson": "m5-percentages", "module": "m5",
  "practice": [ Question, ... ], "quiz": [ Question, ... ] }
```
Question:
```json
{ "id": "m5-percentages-p01", "module": "m5", "topic": "percentages", "priority": "P0",
  "difficulty": "easy|medium|hard", "type": "mcq|numeric|sql|pandas|dax|text",
  "question": "markdown; KaTeX ok",
  "data": { "kind": "table|bar|line|pie|stacked-bar", "title": "", "columns": ["Year","Sales"], "rows": [["2022", 120]], "unit": "₹ cr" },
  "options": ["₹1,200", "₹1,250", "₹1,300", "₹1,350"], "correctIndex": 1,
  "answer": 1250, "check": "1000*1.25", "tolerance": 0.01, "unit": "₹",
  "hint": "...", "solutionSteps": ["step 1", "step 2"], "commonMistake": "...",
  "interviewFrequency": "low|medium|high", "estimatedSeconds": 60, "tags": ["speed-maths"] }
```
Rules:
- `data` optional. For multi-series charts: columns = [label, series1, series2…].
- `mcq`: options (4, or 5) + correctIndex required. If the correct option is numeric, also give `check`; validator parses the first number in options[correctIndex] and compares with `check`.
- `numeric`: `answer` (number) + `check` required. `check` must produce the value in the SAME unit as `answer` (percent answers: 12.5 not 0.125).
- `check` = Python expression evaluated with all solver functions + `math` in scope. Never compute by hand — write the expression.
- Tolerance default = max(0.01, 0.5% of |answer|). Set `tolerance` explicitly for rounded answers.
- `text`: `answer` is a model answer string; no check.
- `sql`: `answer` = solution SQL; `expected` = rows array (validator executes against public/data/ps.db). `pandas`: `answer` = code that sets variable `result`; `expected` optional.
- `solutionSteps` ≥2 items, non-empty. `hint` and `commonMistake` non-empty.

## Flashcards JSON
`{ "lesson": "...", "module": "m1", "cards": [ { "id": "m1-accounting-equation-f01", "topic": "...", "deck": "concept|formula|numbers", "priority": "P0", "front": "...", "back": "..." } ] }`

## Interview JSON
`{ "lesson": "...", "module": "m1", "questions": [ { "id": "...-i01", "category": "technical|case|hr|fit|resume", "question": "...", "whatInterviewerIsTesting": "...", "modelAnswer": "...", "followUps": [ {"q": "...", "a": "..."} ], "commonMistakes": ["..."], "priority": "P0" } ] }`

## Mock JSON (`src/content/mocks/<id>.json`)
`{ "id": "m12-diagnostic", "title": "...", "minutes": 40, "sections": [ { "name": "Quant", "minutes": 12, "questionIds": ["..."] } ], "timeStrategy": "markdown" }`
Question ids must exist in some questions file (the diagnostic's own bank: `questions/m12/m12-diagnostic.json`, use `quiz` array, `practice: []`).

## Routes
`/` dashboard · `/roadmap/` · `/outline/` · `/learn/` · `/learn/<lessonId>/` · `/flashcards/` · `/errors/` · `/mock/<mockId>/` · `/profile/`

## curriculum.json (`src/data/curriculum.json`) — full outline of ALL modules
```json
{ "modules": [ { "id": "m1", "title": "Accounting from zero", "priority": "P0", "summary": "...",
    "lessons": [ { "id": "m1-accounting-equation", "title": "...", "priority": "P0", "estMinutes": 60,
                   "days": [1], "prerequisites": [], "topics": ["assets", "liabilities"], "outline": ["key point", "..."] } ],
    "extras": [ { "kind": "case|mock|bank|cheatsheet|workbook|interview", "id": "...", "title": "...", "days": [8] } ] } ] }
```
A lesson is "ready" iff its MDX exists (the app checks); otherwise shown as Planned. Never write "coming soon".

## plan.json (`src/data/plan.json`) — 13-day roadmap (8 h/day base)
```json
{ "startDate": "2026-11-28", "baseHours": 8, "events": [ { "id": "ppt", "label": "Pre-Placement Talk", "start": "2026-12-07T11:30:00+05:30", "end": "2026-12-07T12:30:00+05:30" } ],
  "days": [ { "day": 1, "date": "2026-11-28", "weekday": "Sat", "theme": "...",
    "blocks": [ { "id": "d1-b01", "start": "08:00", "minutes": 40, "title": "Diagnostic test", "priority": "P0",
                  "kind": "lesson|practice|mock|test|fixed|event|review|break", "ref": "m12-diagnostic" } ],
    "eodTest": { "minutes": 30, "lessons": ["m1-accounting-equation"] } } ] }
```
`ref` = lesson id, mock id, case id or omitted. Fixed daily blocks (kind `fixed`): 20 min flashcards, 15 min Error Notebook, 20 min current affairs, 15 min review; plus 30-min end-of-day test (kind `test`).


## Platform schemas (added for platform completion)
**Case** `src/content/cases/<case-NN>.json`:
```json
{ "id": "case-01", "title": "...", "type": "profitability|market-entry|M&A|pricing|growth|investment|valuation|DD|benchmarking",
  "priority": "P0", "difficulty": "easy|medium|hard", "estimatedMinutes": 20, "days": [8],
  "prompt": "markdown",
  "data": [ { "title": "Exhibit 1", "columns": ["..."], "rows": [["..."]], "unit": "₹ cr" } ],
  "interviewerScript": [ { "say": "what interviewer says/asks", "expect": "what a good candidate does", "hint": "nudge if stuck", "reveal": "data/exhibit title or info released at this step (optional)" } ],
  "modelSolution": { "structure": "markdown issue tree", "math": [ { "step": "text", "expr": "python expr (optional)", "value": 12.5, "unit": "%" } ], "recommendation": "markdown, answer-first" },
  "scorecard": [ { "criterion": "Structure", "weight": 25, "excellent": "...", "poor": "..." } ] }
```
**Mock interview** `src/content/mockinterviews/<id>.json` (ids `mi-technical`, `mi-case-finance`, `mi-hr-fit`):
`{ "id", "title", "kind": "technical|case-finance|hr-fit", "minutes", "intro": "markdown", "questions": [ { "id", "q", "minutes", "whatTested", "modelAnswer", "followUps": [ {"q","a"} ] } ], "rubric": [ { "criterion", "weight", "good", "weak" } ] }`
**Cheat sheet** `src/content/cheatsheets/<id>.mdx`: frontmatter `id, title, order, module`; free-form MDX (KaTeX, tables, Callout allowed; NOT the 11-section rule); must fit ~1 printed page.
**Checklist** `src/content/checklists/<id>.json`: `{ "id", "title", "when": "markdown", "items": [ { "id", "group", "text" } ] }` (ids `cl-24h`, `cl-2h`, `cl-morning-d13`, `cl-ppt-etiquette`).
**HR templates** `src/data/hr-templates.json`:
`{ "templates": [ { "id", "question", "category", "template": "text with {{name}} {{degree}} {{university}} {{cgpa}} {{internship}} {{certificates}} {{skills}} tokens", "tips": ["..."] } ], "samples": [ { "id", "question", "candidate": "fictional name + profile line", "answer": "..." } ], "storySlots": [ { "id", "prompt", "star": true } ] }`
Tokens resolve from profile (localStorage override → profile.json). Required template ids: tmay-30s, tmay-60s, tmay-2min, why-ba, why-consulting, why-ps, why-cs-finance, strengths, weaknesses, five-year, why-hire. 2 samples. 10 story slots.
**SQL dataset** `public/data/ps.db` (+ `public/data/csv/*.csv`), generated by `scripts/gen_sql.py`; tables documented in `scripts/README.md`. SQL questions: `type: "sql"`, `answer` = solution SQL, `expected` = rows (list of lists, column order as in solution), optional `orderMatters`.
**SQL schema summary** (`scripts/gen_sql.py`; full detail in `scripts/README.md`): `portfolio_companies(company_id, name, sector, city, founded_year, stage, invested_cr, stake_pct, entry_date)`, `monthly_kpis(company_id, month, revenue_cr, gross_margin_pct, ebitda_cr, headcount, cash_cr)` (duplicates + NULLs), `customers(customer_id, company_id, name, email, segment, city, signup_date, churn_date, acquisition_channel)` (duplicate emails), `transactions(txn_id, customer_id, txn_date, amount_inr, status, product)` (duplicate rows, NULL amounts), `deals(deal_id, company_id, deal_type, announced_date, value_cr, stage, owner_analyst)`. Pandas questions get each CSV as a DataFrame named after its table (`public/data/csv/`). `orderMatters` defaults to true if the SQL has ORDER BY.

**New routes:** `/cases/`, `/cases/<id>/`, `/interviews/`, `/interviews/<id>/`, `/sql/`, `/cheatsheets/`, `/cheatsheets/<id>/`, `/checklists/`, `/hr/` (templates filled from profile + story bank), `/focus/` (Pomodoro 50/10, case timer, spoken-answer timer, 2-min pitch checklist), `/review/` (morning plan + end-of-day review form), `/downloads/`.

## Links (`src/data/links.json`)
`[ { "id": "zerodha-varsity", "title": "Zerodha Varsity", "url": "https://zerodha.com/varsity/", "topics": ["accounting","valuation"], "verify": true } ]`
Only stable home/official pages, never invented deep URLs. Starter ids (exist): damodaran-online, zerodha-varsity, khan-finance, khan-stats, cfi-resources, wall-street-prep, macabacus, mode-sql, case-interview-vc, preplounge, minto-pyramid, ms-excel-support, ms-dax-docs, dax-guide, sqlite-docs, pandas-docs, rbi-home, sebi-home, nse-home, bse-home, gst-portal, icai-home, cfa-institute, mospi-home.
In FurtherReading notes, name modules/chapters only when you are sure they exist; otherwise describe the section generically.

## Solvers (`scripts/solvers`, all importable as `from solvers import *`)
Conventions: rates as decimals (0.10). Money positive. Cash flow lists start at t=0.
```
pct(part, whole)            -> percent value (12.5)
pct_change(old, new)        -> percent
cagr(begin, end, years)     -> decimal
si(p, r, t)                 -> interest amount
ci_amount(p, r, t, n=1)     -> final amount;  ci_interest(p, r, t, n=1)
effective_rate(nominal, n)  -> decimal
fv(rate, n, pv=0, pmt=0, when=0)   pv(rate, n, fv=0, pmt=0, when=0)   pmt(rate, n, pv, fv=0)
annuity_pv(pmt, rate, n)  annuity_fv(pmt, rate, n)  perpetuity_pv(cf, r, g=0)
npv(rate, cfs)              (cfs[0] at t=0, undiscounted)
irr(cfs)  xirr(cfs, dates_iso)  mirr(cfs, finance_rate, reinvest_rate)
payback(cfs)  discounted_payback(rate, cfs)  profitability_index(rate, cfs)
capm(rf, beta, mrp)         wacc(e, d, re, rd, tax)   unlever_beta(bl, d_e, tax)  relever_beta(bu, d_e, tax)
fcff(ebit, tax_rate, da, capex, delta_nwc)   fcfe(fcff, interest, tax_rate, net_borrowing)
fcfe_from_ni(ni, da, capex, delta_nwc, net_borrowing)
tv_gordon(fcf_last, r, g)   tv_exit(metric, multiple)   pv_series(rate, flows_t1_onwards)
dcf_ev(rate, fcfs_t1_onwards, tv)   equity_from_ev(ev, debt, cash, minorities=0, preferred=0)
ev_from_equity(mcap, debt, cash, minorities=0, preferred=0)
current_ratio(ca, cl) quick_ratio(ca, inventory, cl) debt_equity(d, e) interest_cover(ebit, interest)
gross_margin(rev, cogs) ebitda_margin(ebitda, rev) net_margin(ni, rev) roe(ni, eq) roa(ni, assets) roce(ebit, capital_employed)
asset_turnover(rev, assets) dupont(ni, rev, assets, equity) -> (margin, turnover, leverage, roe)
dso(ar, revenue, days=365) dio(inv, cogs, days=365) dpo(ap, cogs, days=365) ccc(dso, dio, dpo)
sl_depreciation(cost, salvage, life)  wdv_depreciation(cost, rate, year)  (yearth-year charge)
break_even_units(fixed, price, var_cost)  break_even_revenue(fixed, cm_ratio)  contribution_margin(price, var_cost)
ltv(arpu, gross_margin, churn)  cac_payback_months(cac, arpu_monthly, gross_margin)
avg_speed(d_list, s_list)  relative_speed(s1, s2, same_dir)  combined_days(*days)  alligation(c1, c2, cmean) -> ratio q1/q2
ncr(n, r) npr(n, r) factorial(n)  weighted_avg(values, weights)  mean median mode
successive_pct(*pcts) -> net percent change   profit_pct(cp, sp)  markup_discount_sp(cp, markup_pct, discount_pct)
```
Plain arithmetic is always allowed in `check`.
Extra solvers (also exported): `emi(rate,n,pv)`(=pmt) `nper(rate,pmt,pv)` `loan_schedule(principal,rate,n)`->[(k,payment,interest,principal,closing)] `pv_annuity_due(pmt,rate,n)` `rule_of_72(rate_pct)`
`multiple(value,metric)` `implied_price(ev,debt,cash,shares,minorities=0,preferred=0)` `eps(ni,shares)` `pe_ratio(price,eps)` `payout_ratio(div,ni)` `retention_growth(roe,payout)` `ddm_gordon(d0,re,g)` `peg(pe,growth_pct)` `operating_leverage(contribution,ebit)`
`markup(cp,markup_pct)` `discount_pct(mp,sp)` `sp_from_profit(cp,profit_pct)` `cp_from_sp(sp,profit_pct)` `mp_from_discount(sp,discount_pct)` `pct_of(p,x)` `reverse_pct(final,change_pct)` `pct_points(old,new)`
`tsd_time(d,s)` `tsd_distance(s,t)` `tsd_speed(d,t)` `train_cross_time(len1,s1,len2=0,s2=0,same_dir=False)` `boat_speeds(down,up)`->(still,stream) `kmph_to_mps(v)` `mps_to_kmph(v)` `work_rate_days(total,*rates)` `pipes_time(*times)` (outlet = negative)
`variance(xs,sample=False)` `stdev(xs,sample=False)` `prob(fav,total)` `prob_union(pa,pb,pab=0)` `prob_cond(pab,pb)` `bayes(p_b_given_a,p_a,p_b)` `binom_pmf(n,k,p)` `expected_value(values,probs)` `gcd` `lcm`
Conventions: `fv/pv/pmt` use positive-sign money (no Excel sign flip). `payback`/`discounted_payback` return years (fractional, None if never). `alligation(c1,c2,cmean)` = (c2-cmean)/(cmean-c1). Explicit question `tolerance` is ABSOLUTE; default max(0.01, 0.5% of |answer|).
Validator note: `check` sandbox allows abs round min max sum len range float int pow sorted zip enumerate list tuple divmod any all map filter reversed bool set dict str ord chr + solvers + math. banned strings TODO/TBD are matched upper-case only (Hinglish "todo" = break); lorem/coming soon/placeholder case-insensitive. Single lesson: `.venv/bin/python scripts/validate.py --lesson <id>`.


## Quality gates (`npm run validate` → `.venv/bin/python scripts/validate.py` then `astro sync`)
Every numeric `check`/`<Result>` recomputed; SQL/pandas executed; generated statements balance & CFS reconciles;
schemas; all 11 sections non-empty and in order; banned strings (TODO, TBD, lorem, coming soon, placeholder);
external URLs only from links.json; internal links exist; counts vs targets report. Fail = fix, never weaken the check.

## Content quality checklist (reviewers apply)
Correct (CFA-level), original, simple English, India context (₹, crore), interview-useful, answer-first, every
number checkable, no invented facts about PS, no real-company "current" data, time-sensitive facts → `verify` callout.

## Logs
- `ASSUMPTIONS.md` — decisions made without asking.
- `CONTENT_STATUS.md` — counts vs targets, placements, "Needs human check".
