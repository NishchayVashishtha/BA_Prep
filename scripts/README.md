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
