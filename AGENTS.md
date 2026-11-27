# AGENTS.md

Any coding agent working in this repo: read `HANDOFF.md` first (state + workflow + next steps), then follow
`CLAUDE.md` — it is the binding contract for every agent regardless of vendor (content formats, components,
schemas, solver names, quality gates). Spec: `master_prompt.md`.

Non-negotiables:
- Never hand-compute numbers: use `check` / `<Result expr>` backed by `scripts/solvers`.
- Independent review pass on all new content; then `npm run validate && npm run build` must pass.
- Never invent facts about Preferred Square; time-sensitive facts go in a `verify` callout.
- Update `CONTENT_STATUS.md` and commit after each unit of work.
