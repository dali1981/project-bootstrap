# Tasks — <Feature Name>

Discrete, executable, each with a demoable outcome. `[P]` = can run in parallel.
Ordered test-first: contracts → tests (red) → implementation (green).

## Phase 1 — Contracts

- [ ] **T1** Write the contract(s).
  - *Demo:* <the contract file lists the new interface with examples>.

## Phase 2 — Library (test-first)

- [ ] **T2** [P] Add failing unit tests; confirm red.
  - *Demo:* <the test fails because the function/behavior is missing>.
- [ ] **T3** Implement; confirm green.
  - *Demo:* <the test passes>.

## Phase 3 — <Surface>

- [ ] **T4** Wire the <CLI/web> surface + test.
  - *Demo:* <drive the real surface, show the result>.

## Phase 4 — Proof & docs

- [ ] **T5** Extend `scripts/verify.sh` to drive the new behavior.
  - *Demo:* `make verify` shows the new behavior.
- [ ] **T6** Update `features/` with the new sub-feature.
  - *Demo:* the feature map lists it.