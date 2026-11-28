# Evals — the trust ledger

Project-local evaluation: *your* contract of "good". This is where trust is
measured, not asserted.

## Structure

1. **Task set** — real past and anticipated tasks (bug fixes, features) with acceptance criteria.
2. **Golden tests & rubrics** — observable success conditions derived from requirements, never from a run of the code.
3. **Regression set** — every production failure / reverted PR / corrected mistake becomes a case.
4. **Gate** — agent/prompt/skill/tool changes must not regress the set.

## Rules

- Score observable behavior, not implementation.
- Expected values derive from requirements, never from the code under test.
- Never weaken an eval to make a change pass; a failing case is a finding.

## Seed task

- `greet("Ada")` returns `Hello, Ada!` (CLI and web, both languages).
- `greet("   ")` returns `Hello, world!`.
