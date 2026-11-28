# AGENTS.md — Agent Control Plane

> The contract between you and the agents working in this repo. Read once per
> repo; re-read `AGENT-TRUST-SESSION-START.md` at the start of every session.
> Pairs with `specs/_constitution.md` (immutable principles) and `verify/SKILL.md`.

## 0. Standing orders

1. **Deterministic beats prose.** Any rule a machine can enforce must be a type, lint rule, or test — this file carries only what needs judgment.
2. **Code is memory.** You copy the nearest example. Make sure the nearest example is good.
3. **One way per task.** One owner per state, one supported path, internals hidden, old ways deleted.
4. **Reproduce before fixing.** No bug fix without a failing test or repro showing the real defect first.
5. **Done means proven.** "It compiles" / "I ran it" is not done; evidence (§5) is.
6. **Every correction becomes a check** (§6). Never let a correction stay chat text.
7. **Report regressions and improvements together.** Never a perf or behavior claim without the number and how it was measured.
8. **Don't block on the human.** Proceed, present results, reserve confirmation for irreversible actions (§8).

## 1. Repo map

Polyglot starter: the **same greeting behavior** implemented in Rust and Python,
each with a library, a CLI, and a web front-end. This is the reference for how a
portable harness spans two languages.

- `crates/core/` — Rust library `greetlib`: the single source of truth for greeting logic.
- `apps/cli/` — Rust CLI (`greet-cli`), depends on `greetlib`.
- `apps/web/` — Rust web (`greet-web`), stdlib-only HTTP server, depends on `greetlib`.
- `python/src/greetlib/` — Python library + CLI + FastAPI web, mirroring the Rust behavior.
- `python/tests/` — Python behavior tests (stdlib `unittest`).
- `specs/` — status-driven work items: constitution + `_templates` + `inbox`/`active`/`review`/`blocked`/`archived` (see `specs/README.md`).
- `features/` — feature map: user-POV index of what the app does and how to drive it.
- `verify/` — the verification harness contract; `scripts/verify.sh` implements it.
- `evals/` — project-local eval set (the trust ledger).
- `artifacts/` — evidence output (gitignored; attached to PRs).

## 2. Commands (the only supported entry points)

Agents run these; humans review their output. All are deterministic and exit
nonzero on failure. **Never invent your own command** if one here fits.

| What | Command |
|---|---|
| Install | `make install` |
| Full gate | `make check` — fmt + clippy + tests + compile (Rust + Python) |
| Lint (extra) | `make lint` — ruff + mypy (needs `make install-py`) |
| Spec gate | `make lint-specs` — spec readiness (EARS + no open `[NEEDS CLARIFICATION]`) |
| New spec | `make new-spec NAME=<slug>` — scaffold `inbox/<slug>/` from `specs/_templates` |
| Spec board | `make specs` — list work items grouped by status |
| Move spec | `make mv-spec FROM=<slug> TO=<status>` — move between status dirs (gates on →active/review) |
| Tests | `make test` |
| Verification | `make verify` — launch + drive + evidence + cleanup |
| Mutation (Rust) | `make mutate-rs` — verify the verifiers (needs `cargo install cargo-mutants`) |
| Clean | `make clean` |

- **Run `make check` locally before opening any PR.** CI runs the same `make check`.
- **Flaky test?** Fix or quarantine it before any overnight/autonomous run.

## 3. Architecture constraints (enforced)

- **One source of truth per behavior.** Greeting logic lives in `greetlib` (Rust crate + Python module). CLI and web are *thin* front-ends; they must not reimplement the logic. Enforced by: the logic exists in exactly one place per language; review rejects duplication.
- **Front-ends depend inward, never sideways.** `apps/*` and `python/.../cli.py`/`web.py` import the library; the library imports nothing from the front-ends.
- **No new dependency without a row in `docs/deps.md`** saying what it replaces and why the builtin wasn't enough.
- **No compatibility layers.** Migration = move all callers, then delete the old API, in the same wave.

## 4. Comment & documentation policy (enforced)

1. **Default: no comments.** Make the code and its names say it.
2. **Allowed:** a *why* that code cannot express (e.g. "protocol requires a 2s delay — see spec §x").
3. **Never:** narrative comments, changelog comments, `// TODO` without an issue link and owner, commented-out code, or justification comments ("this is fine because…").
4. **Exceptions:** inline `// <rule-id> reason / expires <yy-mm-dd> / approved-by <human>`, exactly on the offending line.

## 5. Verification standard — what "done" must show

A change is done when its **evidence** exists, not when its author believes it works.

- **Bug fix:** failing test reproducing the defect → fix → test passes → run the real surface and capture evidence.
- **Feature:** the new behavior driven through the real surface (CLI command / HTTP endpoint), capture **action + resulting state**; verify side effects.
- **Refactor:** the *entire existing test suite* passes unchanged, plus one new test proving preserved behavior.
- **Evidence lives in `artifacts/`**, attached to the PR. Artifacts survive cleanup.
- **Drive the real path**, never test-only endpoints or internal setters.

## 6. Corrections protocol

When a human corrects an agent:

1. **Group into classes** (a class counts once it has happened twice).
2. **Encode at the highest layer that works** — architecture → types → lint → test → docs last.
3. **Prove the new check** fails on the real past mistake, then passes on the fix.
4. **Clean existing instances** of the pattern.
5. **Update the rule table (§7)** in the same PR.

## 7. Rule table

Every rule pairs with what enforces it. A rule without an enforcer is a wish — delete it or enforce it.

| Rule | Enforced by |
|---|---|
| Greeting logic lives only in `greetlib` | review; duplication fails §6 |
| Front-ends never imported by the library | review of `crates/core` / `greetlib/core.py` |
| No comments by default | review convention; caught by §6 when violated |
| `make check` green before PR | CI gate (`.github/workflows/ci.yml`) |
| PR evidence required | PR template + `artifacts/` check |
| Tests: behavior, not implementation | review convention; caught by §6 |
| Specs enter `active/` only via the readiness gate | `make mv-spec` runs `spec_lint.py`; `make check` lints `active/`+`review/` |

## 8. Autonomy, escalation, and scope

- **Token budget:** expect most of the session to go to *verification*, not writing.
- **Bulk work goes to subagents**; the main thread keeps summaries.
- **Do not block on the human** except for: prod access, secret handling, destructive/irreversible commands, and changes to the library's public contract.
- **Never use prod credentials.** The sandbox has a no-network default.
- **Never kill by process name; kill what you started.**
- **Shipping:** never commit, push, open a PR, merge, or deploy unless the user explicitly names the target and action.

## 9. Session start

Re-read `AGENT-TRUST-SESSION-START.md` every session. Gates green → verification plan written *before* code → rules skimmed → then begin. If any §7 enforcer is missing or broken, fixing it is the first task.
