# Harness File Manifest

The list of files to include in a project so that **development, deployment,
testing, and workflow are defined deterministically** — the agent harness.

Each entry gives: **path** · **what it defines** · **layer** · **source**.
Paths are conventions; adapt to your stack (npm/uv/cargo, web/CLI/library).

> **How to read this:** §1 is the *minimum viable harness* (build this first).
> §2–§9 are the full manifest, grouped by the trust stack. §10 is the
> deployment/release layer. §11 is the meta/hygiene layer. A file marked
> **[MVP]** belongs to the minimum set.

---

## 1. Minimum viable harness (build these first)

Install in this order — foundations before factories. Everything here is
enforced or it is not part of the MVP.

| # | File | Defines | Layer |
|---|---|---|---|
| 1 | `AGENTS.md` | The control plane: commands, boundaries, verification standard, rule table | Prose (judgment) |
| 2 | `Makefile` / `package.json` scripts | The **only** supported commands (`make check`) | Static |
| 3 | `tsconfig.json` / type config | Typecheck gate | Static |
| 4 | Lint config (`.eslintrc`, `ruff.toml`, …) | Lint + banned-API rules | Static |
| 5 | Formatter config (`.prettierrc`, …) | Format gate | Static |
| 6 | `tests/` + test config | Unit/integration tests | Validation |
| 7 | `.github/workflows/ci.yml` | CI gate: typecheck + lint + format + tests | CI/CD |
| 8 | `verify-<app>/SKILL.md` (or `scripts/verify.sh`) | Launch → doctor → drive → evidence → cleanup | Validation |
| 9 | `features/` (feature map) | User-POV index of what the app does | Validation |
| 10 | `.gitignore` + `.env.example` | Secret hygiene, env template | Safety |
| 11 | `specs/_constitution.md` | Immutable principles every plan passes | Spec |
| 12 | `.github/pull_request_template.md` | Evidence section in every PR | CI/CD |

If you build only these twelve, you have a trustworthy inner loop.

---

## 2. Instruction & context layer (the control plane)

What the agent reads. Keep small (<~200 lines), imperative, pruned to what the
code *cannot* say.

| Path | Defines | Source |
|---|---|---|
| `AGENTS.md` **[MVP]** | Root control plane: standing orders, repo map, **commands table**, enforced architecture constraints, comment policy, verification standard, corrections protocol, **rule table**, autonomy/escalation | `AGENTS-TEMPLATE.md` |
| `AGENT-TRUST-SESSION-START.md` (or a `## Session start` section) | Per-session ritual: gates green → verification plan before code → corrections become checks | `AGENT-TRUST-SESSION-START.md`, `SESSION_KICKOFF.md` |
| `CLAUDE.md` / `.cursor/rules/*.md` / `.claude/rules/*.md` | Harness-specific extras; path-scoped rules (nearest file wins) | `HARNESS-WORKFLOW-PATTERNS.md` §3, `CONTEXT-ENGINEERING.md` §11 |
| `CONVENTIONS.md` | aider conventions, loaded read-only | `CONTEXT-ENGINEERING.md` §11 |
| `packages/*/AGENTS.md` | Nested per-package rules (monorepo); nearest wins | `SPEC-DRIVEN-WORKFLOWS.md` §6 |
| `docs/deps.md` | Dependency decision log: what each dep replaces and why the builtin wasn't enough | `AGENTS-TEMPLATE.md` §3 |
| `LESSONS.md` / `NOTES.md` | Agent scratchpad / discovered conventions (gitignore as needed) | `SPEC_AND_LOOP_ARCHITECTURE.md` §2 |

---

## 3. Spec & plan layer (how work enters)

Durable, versioned, in-repo. Specs that live only in chat die with the session.
Work items sit on a **status board** — `specs/{inbox,active,review,blocked,archived}/<feature>/`
— so state and history are explicit; `_constitution.md` and `_templates/` sit at
the root. Move items with `make mv-spec` (git mv; history preserved).

| Path | Defines | Source |
|---|---|---|
| `specs/_constitution.md` or `memory/constitution.md` **[MVP]** | Immutable principles (testing, simplicity, boundaries) applied to every plan; amendable, not editable | `SPEC-DRIVEN-WORKFLOWS.md` §1, §4 |
| `specs/_templates/{spec,plan,tasks}.md` | Copy to start a work item (`make new-spec NAME=<slug>`) | `SPEC-DRIVEN-WORKFLOWS.md` §1 |
| `specs/<status>/<feature>/spec.md` | WHAT users need and WHY — never HOW; user stories + **EARS** criteria (`WHEN … THE SYSTEM SHALL …`) | `SPEC-DRIVEN-WORKFLOWS.md` §1–2 |
| `specs/<status>/<feature>/plan.md` | HOW, with rationale: tech choices, data models, API contracts, test scenarios, quickstart | `SPEC-DRIVEN-WORKFLOWS.md` §1 |
| `specs/<status>/<feature>/tasks.md` | Discrete executable tasks, each with a demoable outcome; `[P]` for parallel | `SPEC-DRIVEN-WORKFLOWS.md` §1, §5 |
| `specs/<status>/<feature>/research.md` | Cross-requirement analysis: contradictions, vague quantities, missing edge cases | `SPEC-DRIVEN-WORKFLOWS.md` §2 |
| `specs/<status>/<feature>/data-model.md` | Data shapes before control flow | `SPEC-DRIVEN-WORKFLOWS.md` §4 |
| `specs/<status>/<feature>/contracts/` | API/event contracts; tests derive from these | `SPEC-DRIVEN-WORKFLOWS.md` §5 |
| `specs/<status>/<feature>/quickstart.md` | Key validation scenarios to run | `SPEC-DRIVEN-WORKFLOWS.md` §1 |
| `.cursor/plans/` or `SPEC.md` | Editable, reviewable plan artifact; resumption context | `HARNESS-WORKFLOW-PATTERNS.md` §1 |

**Convention:** `[NEEDS CLARIFICATION: question]` markers block progression —
never let the agent guess intent. The readiness gate (`scripts/spec_lint.py`)
enforces this deterministically on `active/` + `review/` specs and on promotion
(`make mv-spec … TO=active`).

---

## 4. Static analysis layer (what survives)

Deterministic gates. Same commands locally and in CI.

| Path | Defines | Source |
|---|---|---|
| Type config (`tsconfig.json`, `pyproject.toml`, `Cargo.toml`) **[MVP]** | Typecheck; make illegal states unrepresentable | `AGENT-TRUST-GUIDELINES.md` §3 |
| Lint config + **banned-API rules** **[MVP]** | Lint; agent-hazard APIs confined to framework code; error messages name the fix | `AGENT-TRUST-GUIDELINES.md` §3, `VERIFICATION_CONTROLS.md` §3.3 |
| Formatter config **[MVP]** | Format check | `AGENT-TRUST-GUIDELINES.md` §3 |
| Dependency/boundary analyzer (`dependency-cruiser`, `import-linter`, …) | Import-direction rules between boundaries; cross-layer imports fail CI | `AGENT-TRUST-GUIDELINES.md` §2, `VERIFICATION_CONTROLS.md` §2.1 |
| Comment-policy lint | Comments exceptional; justification comments fail; exceptions inline | `AGENT-TRUST-GUIDELINES.md` §3 |
| `Makefile` / `package.json` scripts **[MVP]** | The command table: install, typecheck, lint, format, test, verify, perf, `make check` | `AGENTS-TEMPLATE.md` §2 |

---

## 5. Test layer (does it actually work)

| Path | Defines | Source |
|---|---|---|
| `tests/` (unit / integration / e2e) **[MVP]** | Behavior tests: break behavior → fail; internal change → pass | `AGENT-TRUST-GUIDELINES.md` §4.3 |
| Test config (`vitest.config`, `pytest.ini`, …) **[MVP]** | Test runner | `AGENTS-TEMPLATE.md` §2 |
| Property-based tests (`Hypothesis`, `fast-check`, `proptest`) | Invariants: roundtrip, idempotence, conservation, reference equivalence | `ADVANCED_TESTING_FOR_AI_CODE.md` §1 |
| Mutation testing config (`Stryker`, `mutmut`, `Pitest`, `cargo-mutants`) | Verifies the verifier: surviving mutants = untested edge cases | `ADVANCED_TESTING_FOR_AI_CODE.md` §2 |
| Test fixtures / seed data | Deterministic, hermetic runs | `AGENT-TRUST-GUIDELINES.md` §3 |
| Formal verification (`verification/`, TLA+, Lean) | Model checking for stateful flows; proofs for subtle invariants | `AGENT-TRUST-GUIDELINES.md` §4.4, `VERIFICATION_CONTROLS.md` §2.6 |

---

## 6. Verification & evidence layer (the proof machine)

| Path | Defines | Source |
|---|---|---|
| `verify-<app>/SKILL.md` or `scripts/verify.sh` **[MVP]** | **Launch** (exact command + readiness signal + teardown) · **Doctor** (read-only health check) · **Drive** (real selectors/commands) · **Evidence** (action + resulting state + side effects) · **Cleanup** (only what the run started) | `VERIFICATION_CONTROLS.md` §2.4, `AGENT-TRUST-GUIDELINES.md` §4.1 |
| `features/` (feature map) **[MVP]** | One file per user-facing feature: sub-features, how to reach (user POV), how to drive, gotchas; `README.md` index with sweep order | `VERIFICATION_CONTROLS.md` §2.5, `AGENT-TRUST-GUIDELINES.md` §4.2 |
| `artifacts/` | Evidence output: screenshots, videos, traces, charts; survives cleanup | `AGENTS-TEMPLATE.md` §5 |
| `verification/` maintenance skill | Re-derives map from source; classifies drift vs bug | `VERIFICATION_CONTROLS.md` §2.7 |

---

## 7. CI/CD & deployment layer

| Path | Defines | Source |
|---|---|---|
| `.github/workflows/ci.yml` **[MVP]** | Gate: typecheck + lint + format + unit + e2e; same as `make check` | `AGENT-TRUST-GUIDELINES.md` §10 |
| `.github/workflows/release.yml` | Fast, small release train; tag known-good states | `AGENT-TRUST-GUIDELINES.md` §8 |
| `.github/workflows/autofix.yml` | CI autofix: read-only repro → patch artifact → separate write job → PR → human merge | `HARNESS-WORKFLOW-PATTERNS.md` §6 |
| `.github/workflows/evals.yml` | Eval suite; fail build on score drop | `GUARDRAILS-AND-EVALS.md` §5 |
| `Dockerfile` / `devcontainer.json` | Sandboxed, reproducible run environment | `GUARDRAILS-AND-EVALS.md` §1 |
| `.github/CODEOWNERS` | Branch protection + required checks on default branch | `GUARDRAILS-AND-EVALS.md` §2 |
| `.github/pull_request_template.md` **[MVP]** | Evidence section: artifacts, how reproduced, gates passed, terminal state (`verified`/`partial`/`failed`) | `AGENTS-TEMPLATE.md` §5, `SPEC-DRIVEN-WORKFLOWS.md` §7 |
| `scripts/perf:check` | Performance baseline; "explain the number" rule | `AGENT-TRUST-GUIDELINES.md` §10 |

---

## 8. Safety & guardrails layer (the envelope)

| Path | Defines | Source |
|---|---|---|
| `.gitignore` **[MVP]** | Exclude secrets, artifacts, scratch state | `GUARDRAILS-AND-EVALS.md` §2 |
| `.env.example` **[MVP]** | Env template, no real secrets | `AGENTS-TEMPLATE.md` §8 |
| Sandbox config (devcontainer, network allowlist) | Deny-by-default network; empty allowlist; loopback/private blocked | `GUARDRAILS-AND-EVALS.md` §1 |
| Hooks (`.claude/settings.json`, pre-commit) | PreToolUse (block destructive cmds, fence writes) · PostToolUse (format) · Stop (gate done on typecheck/tests) | `DETERMINISTIC_GUARDRAILS_AND_HOOKS.md` §2 |
| Deny rules | Never read `.env`; protect `migrations/`, `main` | `HARNESS-WORKFLOW-PATTERNS.md` §4 |
| `SECURITY.md` | Vulnerability reporting; security gotchas | `SPEC-DRIVEN-WORKFLOWS.md` §6 |

---

## 9. Metrics & eval layer (trust is measured)

| Path | Defines | Source |
|---|---|---|
| `evals/` (task set, golden tests, rubrics) | Project-local eval: your contract of "good"; regression harvest from real failures | `BENCHMARKS_AND_EVALS.md` §2, `GUARDRAILS-AND-EVALS.md` §5 |
| Perf baseline (`scripts/perf:check`) | Before/after numbers on frozen fixture | `AGENT-TRUST-GUIDELINES.md` §8 |
| Metrics dashboard config | Revert rate, CI failure rate, verification coverage — with denominators | `BENCHMARKS_AND_EVALS.md` §3 |
| `docs/adr/` (architecture decision records) | Decision trail for anything you'll be asked to trust later | `VERIFICATION_CONTROLS.md` §3.4 |

---

## 10. Meta & hygiene layer

| Path | Defines | Source |
|---|---|---|
| `README.md` | Human-facing: what this is, how to build/test/run | `SPEC-DRIVEN-WORKFLOWS.md` §6 |
| `CONTRIBUTING.md` | How to contribute; conventions | `SPEC-DRIVEN-WORKFLOWS.md` §6 |
| `LICENSE` | License | — |
| `.editorconfig` | Consistent formatting across editors | — |
| `docs/` | Architecture docs the code can't express | `AGENTS-TEMPLATE.md` §4 |

---

## 11. The rule table (the ledger)

Not a file — a **section inside `AGENTS.md`** that pairs every rule with what
enforces it. A rule without an enforcer is a wish: delete it or enforce it.

| Rule | Enforced by |
|---|---|
| No `useEffect` in product code | `no-restricted-syntax` lint, message points at framework API |
| No main↔renderer imports | dependency-lint in CI |
| No comments (default) | comment-count lint; exceptions inline |
| External input validated at boundary | schema-validate lint + type check |
| PR evidence required | PR template + CI gate that fails without `artifacts/` |
| Tests: behavior, not implementation | review convention; caught by §6 when violated |

Source: `AGENTS-TEMPLATE.md` §7, `AGENT-TRUST-GUIDELINES.md` §5.

---

## 12. File-count summary

| Group | Files | MVP |
|---|---|---|
| Instruction & context | 7 | 1 (`AGENTS.md`) |
| Spec & plan | 9 | 1 (constitution) |
| Static analysis | 6 | 5 |
| Test | 6 | 2 |
| Verification & evidence | 4 | 2 |
| CI/CD & deployment | 8 | 2 |
| Safety & guardrails | 6 | 2 |
| Metrics & eval | 4 | 0 |
| Meta & hygiene | 5 | 0 |
| **Total** | **~55** | **~15** |

Adopt the MVP first; add layers as the codebase and agent trust mature. The
guidelines are explicit: **automating a sloppy inner loop just produces slop
faster** — earn each layer before adding the next.