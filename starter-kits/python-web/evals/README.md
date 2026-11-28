# Evals — the trust ledger

Project-local evaluation: *your* contract of "good". Trust is measured here, not asserted.

## Structure

1. **Task set** — real past and anticipated tasks with acceptance criteria.
2. **Golden tests & rubrics** — observable success conditions derived from requirements.
3. **Regression set** — every production failure / reverted PR / corrected mistake becomes a case.
4. **Gate** — agent/prompt/skill/tool changes must not regress the set.

## Rules

- Score observable behavior, not implementation.
- Expected values derive from requirements, never from the code under test.
- Never weaken an eval to make a change pass; a failing case is a finding.

## Seed task

- `GET /greet?name=Ada` returns `{"message": "Hello, Ada!"}`.
- `GET /greet?name=Ada&shout=true` returns `{"message": "HELLO, ADA!"}`.
