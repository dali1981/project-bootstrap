# AGENTS.md — Agent Control Plane

> The contract between you and the agents working in this repo. Read once per
> repo; re-read `AGENT-TRUST-SESSION-START.md` at the start of every session.

## 0. Standing orders

1. **Deterministic beats prose.** Any rule a machine can enforce must be a type, lint rule, or test.
2. **Code is memory.** You copy the nearest example. Make sure the nearest example is good.
3. **One way per task.** One owner per state, one supported path, old ways deleted.
4. **Reproduce before fixing.** No bug fix without a failing test or repro first.
5. **Done means proven.** "It compiles" is not done; evidence (§5) is.
6. **Every correction becomes a check** (§6).
7. **Report regressions and improvements together.**
8. **Don't block on the human** except for irreversible actions (§8).

## 1. Repo map

A tiny Rust greeting library + CLI. The reference for a portable single-language harness.

- `src/lib.rs` — the `greetlib` library: the single source of truth for greeting logic.
- `src/main.rs` — thin CLI front-end (`greet` binary).
- `tests/cli.rs` — integration tests that drive the real binary.
- `specs/` — status-driven work items: constitution + `_templates` + `inbox`/`active`/`review`/`blocked`/`archived` (see `specs/README.md`).
- `features/` — feature map (user-POV, how to drive).
- `verify/` — verification harness contract; `scripts/verify.sh` implements it.
- `evals/` — project-local eval set.
- `artifacts/` — evidence output (gitignored).

## 2. Commands (the only supported entry points)

| What | Command |
|---|---|
| Install | `make install` |
| Full gate | `make check` — fmt + clippy + tests |
| Lint | `make lint` — clippy `-D warnings` |
| Tests | `make test` |
| Verification | `make verify` — doctor + drive + evidence |
| Mutation | `make mutate` — verify the verifiers (needs `cargo install cargo-mutants`) |
| Spec gate | `make lint-specs` — spec readiness (EARS + no open `[NEEDS CLARIFICATION]`) |
| New spec | `make new-spec NAME=<slug>` — scaffold `inbox/<slug>/` from `specs/_templates` |
| Spec board | `make specs` — list work items grouped by status |
| Move spec | `make mv-spec FROM=<slug> TO=<status>` — move between status dirs (gates on →active/review) |
| Clean | `make clean` |

- **Run `make check` locally before opening any PR.** CI runs the same `make check`.
- **Never invent your own command** if one here fits.

## 3. Architecture constraints (enforced)

- **One source of truth per behavior.** Greeting logic lives in `src/lib.rs` (`greetlib`). The CLI is thin and must not reimplement it.
- **The library imports nothing from the binary.** Front-ends depend inward.
- **No new dependency without a row in `docs/deps.md`.**
- **No compatibility layers.** Migrate callers, then delete the old API in the same wave.

## 4. Comment & documentation policy (enforced)

1. **Default: no comments.** Make the code and its names say it.
2. **Allowed:** a *why* that code cannot express.
3. **Never:** narrative comments, commented-out code, or justification comments ("this is fine because…").
4. **Exceptions:** inline `// <rule-id> reason / expires <yy-mm-dd> / approved-by <human>`, on the offending line.

## 5. Verification standard — what "done" must show

- **Bug fix:** failing test reproducing the defect → fix → test passes → run the CLI and capture evidence.
- **Feature:** the new behavior driven through the real CLI, capture **action + resulting state**.
- **Refactor:** the *entire existing test suite* passes unchanged, plus one new test proving preserved behavior.
- **Evidence lives in `artifacts/`**, attached to the PR.

## 6. Corrections protocol

1. **Group into classes** (a class counts once it has happened twice).
2. **Encode at the highest layer that works** — architecture → types → lint → test → docs last.
3. **Prove the new check** fails on the real past mistake, then passes on the fix.
4. **Clean existing instances.**
5. **Update the rule table (§7)** in the same PR.

## 7. Rule table

| Rule | Enforced by |
|---|---|
| Greeting logic lives only in `src/lib.rs` | review; duplication fails §6 |
| The library never imports the binary | review |
| No comments by default | review convention; caught by §6 |
| `make check` green before PR | CI gate (`.github/workflows/ci.yml`) |
| PR evidence required | PR template + `artifacts/` check |
| Tests: behavior, not implementation | review convention; caught by §6 |
| Specs enter `active/` only via the readiness gate | `make mv-spec` runs `spec_lint.py`; `make check` lints `active/`+`review/` |
| Tests kill real faults (not just cover lines) | `make mutate` (mutation testing) |

## 8. Autonomy, escalation, and scope

- **Token budget:** expect most of the session to go to *verification*, not writing.
- **Bulk work goes to subagents**; the main thread keeps summaries.
- **Do not block on the human** except for: prod access, secret handling, destructive/irreversible commands, and changes to the library's public contract.
- **Never use prod credentials.** The sandbox has a no-network default.
- **Shipping:** never commit, push, open a PR, merge, or deploy unless the user explicitly names the target and action.

## 9. Session start

Re-read `AGENT-TRUST-SESSION-START.md` every session. Gates green → verification plan written *before* code → rules skimmed → then begin.
