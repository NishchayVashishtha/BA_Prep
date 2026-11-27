# Assumptions & decisions

- Pilot scope (2026-11-27): app + full outline (curriculum.json, plan.json) + ~25% content = all Day 1–3 lessons (20 lessons) + diagnostic test. Remaining phases follow after review.
- Astro 7 (latest stable at build time) instead of whichever version the spec author had in mind.
- Practice/quiz/flashcards/interview Qs live in JSON next to lessons (one file per lesson), rendered by injected MDX components; MDX has no imports.
- Numeric answers carry a `check` Python expression evaluated against `/scripts/solvers`; worked examples use `<Result expr value>`.
- Validation is Python (`scripts/validate.py`) + Astro's Zod schema check (`astro sync`).
- Default numeric tolerance = max(0.01, 0.5% of |answer|).
- Pilot lessons use self-contained illustrative numbers; dataset-based company exercises (from gen_companies.py) are wired in later phases.
- Day 1 = Sat 28 Nov 2026 (verified weekday). Times in IST.
- Git repo is local only; no remote push.
