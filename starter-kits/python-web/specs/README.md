# Specs — status-driven work items

Specs are **work items on a board**, not a flat pile of folders. Each item is a
directory `<status>/<slug>/` holding `spec.md` (plus `plan.md`, `tasks.md`, and
optional `research.md` / `data-model.md` / `contracts/` / `quickstart.md`).

| Status | Entry | Exit |
|---|---|---|
| `inbox/` | anyone adds an idea | spec written + readiness gate passes → `active/` |
| `active/` | spec approved | DoD met + PR open → `review/`; paused → `blocked/` |
| `review/` | evidence attached, PR open | merged → `archived/`; issues → `active/` |
| `blocked/` | paused (decision / dependency / credential) | unblocked → `active/`; abandoned → `archived/` |
| `archived/` | shipped or abandoned | terminal — kept for traceability |

- `_constitution.md` — immutable principles (not a work item).
- `_templates/` — `spec.md` / `plan.md` / `tasks.md`; copy to start an item.

## Commands

```
make new-spec NAME=<slug>              scaffold inbox/<slug>/ from _templates
make specs                             print the board (items grouped by status)
make mv-spec FROM=<slug> TO=<status>   move an item (git mv; gates on →active/→review)
make lint-specs                        readiness gate on active/ + review/ specs
```

## The readiness gate

`scripts/spec_lint.py` (Tier 3) fails if an `active/` or `review/` spec has an
open `[NEEDS CLARIFICATION]` marker, no acceptance criteria, or an AC missing
`SHALL`. `make mv-spec … TO=active` (or `TO=review`) runs it first and refuses to
move a spec that is not ready — so the gate is enforced **on the transition**,
not left to memory.

`inbox/`, `blocked/`, and `archived/` are exempt: `inbox/` is pre-triage (a rough
idea must not break `make check`), `blocked/` may be paused *on* an open
question, and `archived/` is terminal.