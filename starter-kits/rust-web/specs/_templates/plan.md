# Plan — <Feature Name>

**Status:** inbox
**Derives from:** `spec.md` (+ `research.md`, `contracts/`, `data-model.md` as needed)

## 1. Approach

<How the change is structured — the shape of the solution, no code.>

## 2. Tech choices (with rationale)

| Choice | Rationale |
|---|---|
| <choice> | <why this over the alternative> |

## 3. API contracts

<Link to `contracts/` or summarize the interfaces this change adds or changes.>

## 4. Test scenarios (authored before implementation)

| Scenario | Level | Expected |
|---|---|---|
| <scenario> | unit / integration / e2e | <expected result> |

## 5. Test-first creation order

1. **Contracts** — <contract files>.
2. **Tests (red)** — add failing tests; confirm they fail for the right reason.
3. **Implementation (green)** — make them pass.
4. **Surface wiring** — CLI / web / caller.
5. **Proof** — extend `scripts/verify.sh`; update `features/`.

## 6. Phase -1 gates

- **Simplicity gate:** <one new unit, no new types — or justify>.
- **Anti-abstraction gate:** <no new abstraction layer — or justify>.
- **Integration-first gate:** <front-ends call the library; no fork>.

## 7. Rollout

<PR series; one verifiable unit per commit, each ending in a state `make check` proves.>