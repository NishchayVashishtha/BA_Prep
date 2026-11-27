# scripts/

All scripts run with the repo venv from the repo root: `.venv/bin/python scripts/<name>.py`.

| Script | Purpose |
|---|---|
| `solvers/` | Reference math (TVM, appraisal, valuation, ratios, quant, probability). `from solvers import *` (also exports `math`). Names/conventions are listed in `CLAUDE.md` "Solvers". Tests: `.venv/bin/python scripts/solvers/test_solvers.py` |
| `gen_companies.py` | Seeded generator for 6 fictional Indian companies, FY22-FY26, INR crore: income statement, balance sheet, indirect cash flow, opening balance sheet, ratios. Asserts BS balances, CFS reconciles to cash, retained-earnings and PP&E roll-forwards. Writes `src/data/companies/<slug>.json` + `index.json`. `kaveri-precision` (receivables/earnings quality) and `vasudha-retail` (inventory build, supplier stretch, debt-funded dividends) carry deliberate red flags listed under `redFlags`. `check_company()` is reused by the validator. |
| `gen_comps.py` | Seeded 10 fictional trading peers + 6 precedent transactions, EV and multiples via solvers. Writes `comps.json`, `precedents.json` in `src/data/companies/`. |
| `validate.py` | All quality gates (see below). `npm run validate` calls it. |
| `out/report.json` | Machine-readable output of the last validate run. |

## validate.py
```
.venv/bin/python scripts/validate.py                 # everything; exit 1 on any failure
.venv/bin/python scripts/validate.py --lesson m2-tvm  # one lesson's mdx + questions + flashcards + interview JSON
.venv/bin/python scripts/validate.py --report-only    # counts/targets table, never fails
.venv/bin/python scripts/validate.py --root DIR       # validate another tree (fixtures); also --quiet to hide warnings
```
Gates: question schema + every numeric/mcq `check` evaluated in a sandbox (solvers + math, safe builtins, no `__`) and compared with
`answer` or the first number of the correct option (handles rupee sign, commas, %, "crore", negatives); SQL executed on
`public/data/ps.db` (warning if absent), pandas code executed with CSVs from `public/data/*.csv`; lesson frontmatter, exactly 11 H2s in order,
non-empty sections, no `import`, every `<Result>` recomputed, component `lesson` attributes and companion JSON, `<L>` targets (curriculum.json),
FurtherReading ids and every external URL against `links.json`; flashcard/interview/mock/case shape; banned strings; financial integrity of all
company JSON, comps and precedents; counts per module and per lesson against priority targets (under target on an existing lesson = FAIL).
Explicit question `tolerance` is absolute; default `max(0.01, 0.5% of |answer|)`.

## gen_sql.py and gen_sql_questions.py
`gen_sql.py` (seed fixed) writes `public/data/ps.db` (about 200 KB) and `public/data/csv/<table>.csv` for a fictional advisory portfolio dataset:

| table | rows | columns |
|---|---|---|
| `portfolio_companies` | 12 | company_id PK, name, sector, city, founded_year, stage, invested_cr, stake_pct, entry_date |
| `monthly_kpis` | 362 | company_id, month (YYYY-MM, 2024-01..2026-06), revenue_cr, gross_margin_pct, ebitda_cr, headcount, cash_cr |
| `customers` | 314 | customer_id PK, company_id, name, email, segment, city, signup_date, churn_date (NULL = active), acquisition_channel |
| `transactions` | 3127 | txn_id, customer_id, txn_date, amount_inr (rupees), status (Success/Failed/Refunded), product |
| `deals` | 40 | deal_id PK, company_id, deal_type, announced_date, value_cr, stage, owner_analyst |

Deliberate traps: 2 fully duplicated `monthly_kpis` rows; 9 NULL `cash_cr` and 1 NULL `gross_margin_pct`; 14 exact duplicate `transactions` rows (same txn_id) and 12 NULL `amount_inr`; 14 people registered twice in `customers` (same email, new customer_id, later signup_date); NULL `city`; NULL `value_cr` on some deals. `monthly_kpis` and `transactions` have no primary key on purpose.

`gen_sql_questions.py` writes `src/content/questions/m8/m8-sql-starter.json` (12 SQL practice questions) and `m8-pandas-starter.json` (5 pandas questions). Solutions are in the script; `expected` is produced by executing them against the db / CSVs. Re-run it after changing `gen_sql.py`. Pandas questions run with every CSV loaded as a DataFrame named after its table, plus `pd` and `np`; the code sets `result`.

## validate.py extras
Also validates cases (`src/content/cases`: schema, `modelSolution.math` exprs evaluated, scorecard weights = 100), mock interviews (`mockinterviews`: shape, rubric weights = 100), cheat sheets (`cheatsheets/*.mdx`: frontmatter, links, `<Result>` evaluated), checklists, and `src/data/hr-templates.json` (required template ids, exactly 2 samples and 10 story slots, tokens limited to name, degree, university, cgpa, internship, certificates, skills). SQL execution against `ps.db` is a hard failure when the db is missing. Question banks without an MDX lesson (m8-sql-starter, m8-pandas-starter, m12-diagnostic) are counted but are not subject to lesson targets.
