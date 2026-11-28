# Harness Process Reference

**Document type:** Normative process reference (SOP) + conformance audit guide
**Applies to:** any project that adopts the agent harness (see `starter-kits/`)
**Normative language:** RFC 2119 — **SHALL** (mandatory), **SHOULD** (recommended), **MAY** (optional)
**Companion documents:** `VOCABULARY.md` (what it is called), `GLOSSARY.md` (A–Z terms), `FILE-MANIFEST.md` (files), `PROCESS.md` (narrative overview)

> How to read this document. **Part I** defines the standard workflow — what
> SHALL happen, who does it, and which deterministic control enforces it. **Part
> II** is the audit guide — how an auditor verifies that a project conforms.
> Every check in Part I names its enforcement tier; if a check can be a script or
> hook, it is not left to a skill or prose.

---

# Part I — Process Reference (the SOP)

## 1. Purpose and scope

This document defines the **harness process**: the repeatable workflow by which
work enters a repository, is implemented and verified by agents, reviewed, and
released — such that the output is trustworthy without line-by-line human
reading.

It applies to every phase of a project's life: bootstrap, day-to-day
development, review, release, and the automated (outer) loop. It is
**stack-agnostic**: the same process applies to a Python CLI, a Rust web API, or
a polyglot repo; only the recipe bodies under `make` differ.

**Out of scope:** language idioms, framework choice, and the contents of any
specific feature. Those live in the project's own `specs/` and code.

## 2. Normative language

- **SHALL** — a mandatory requirement. A project that omits it does not conform.
- **SHOULD** — a strong recommendation. Deviation requires a recorded rationale.
- **MAY** — genuinely optional.

## 3. Roles and responsibilities

| Role | Who | Responsibility |
|---|---|---|
| **Operator** | Human project owner | Owns the standard; approves specs/plans and irreversible actions; judges evidence and intent. |
| **Agent** | AI agent (author) | Implements work in verifiable units; produces evidence; never self-certifies. |
| **Reviewer** | Fresh agent or human | Independently checks a change against the spec and the evidence. Must not be the author. |
| **Auditor** | Human (or agent) assessing conformance | Verifies, using Part II, that the project's harness meets this standard. |
| **Approver** | Human | The only role that may authorize irreversible actions (merge to `main`, deploy, secret handling). |

**Separation of duties:** the Agent SHALL NOT approve its own work; the Reviewer
SHALL NOT be the author; the Auditor SHALL NOT be the Operator being audited.

## 4. The determinism ladder (control preference order)

Every rule, check, or constraint is enforced at some tier. **Higher tiers need no
remembering; lower tiers depend on someone recalling them.** Push every constraint
as high as it will go.

| Tier | Mechanism | Enforced by | Determinism | Examples |
|---|---|---|---|---|
| **1** | Type system | Compiler | Deterministic | branded types, exhaustive variants, schemas as source of truth |
| **2** | Lint / static analysis | Linter + CI | Deterministic | banned-API rules, import-boundary rules, comment policy |
| **3** | Script / hook | Exit code | Deterministic | `make check`, `verify.sh`, `syntax_check.py`, pre-commit hook, Stop hook, CI step, mutation testing |
| **4** | Skill | Agent discretion | **Non-deterministic** | `verify/SKILL.md` (procedure documentation) |
| **5** | Prose | Nothing | **Non-deterministic** | `AGENTS.md`, README, docs |

### Normative rules

- **D1.** A check that can be expressed as a Tier 1–3 control **SHALL NOT** be
  left to a Tier 4–5 control. If a machine can enforce it, it must not live only
  in a skill or a comment.
- **D2.** **Prefer a hook or script (Tier 3) to a skill (Tier 4) whenever the
  check is deterministic.** A skill is reserved for procedures that require
  judgment (e.g., *how* to drive an unfamiliar UI). Even then, the *verification
  of the skill's outcome* SHALL be a script (e.g., `verify.sh` asserts the
  output).
- **D3.** A skill SHALL NOT be the sole enforcement of a pass/fail condition. If
  the condition is pass/fail, it is a script, a hook, or a CI gate.
- **D4.** Every correction (Phase 7) SHALL be encoded at the highest feasible
  tier, in the order 1 → 2 → 3 → 4 → 5.

## 5. The Harness Standard (what must always be true)

A project conforms when all of the following hold. Each is expanded in the phase
that establishes it.

- **S1 — One command surface.** All build/test/verify actions are reachable
  through a single `make` interface (`install`, `check`, `lint`, `test`,
  `mutate`, `verify`). Agents SHALL NOT invent ad-hoc commands.
- **S2 — Same gate locally and in CI.** `make check` locally and in CI SHALL run
  the same commands.
- **S3 — One source of truth per behavior.** A behavior is defined once (in the
  library); front-ends are thin.
- **S4 — Done means proven.** A change is done only when its evidence exists and
  is attached (Phase 4).
- **S5 — Every correction becomes a check.** Corrections SHALL be encoded at the
  highest feasible tier in the same change (Phase 7).
- **S6 — Deterministic beats prose.** No pass/fail condition SHALL live only in
  prose or a skill (D1–D3).
- **S7 — Evidence before diffs.** Reviewers SHALL read evidence before code.
- **S8 — Irreversible actions are human-gated.** Merge to `main`, deploy, and
  secret handling SHALL require an Approver.

## 6. Process phases

Each phase lists: **Purpose · Roles · Inputs · Activities · Outputs · Deterministic
controls · Evidence.** The deterministic controls are the enforceable part; the
activities are the human/agent judgment.

### Phase 0 — Bootstrap (once, before feature work)

- **Purpose:** install the harness in trust-stack order.
- **Roles:** Operator, Agent.
- **Activities:** baseline hygiene → boundaries → lint → tests → verify harness →
  feature map → rules → (only then) automation.
- **Outputs:** `AGENTS.md`, `Makefile`, CI workflow, `verify/`, `specs/`,
  `features/`, `evals/`, `scripts/`.
- **Deterministic controls:**
  - CI gate: typecheck + lint + format + tests (Tier 2–3).
  - Boundary/import lint (Tier 2).
  - Banned-API lint (Tier 2).
  - `make check` (Tier 3).
  - `verify.sh` proven end-to-end once (Tier 3).
- **Evidence:** CI green on a trivial change; `make verify` runs launch → drive →
  evidence → cleanup once.

### Phase 1 — Session start (every session)

- **Purpose:** re-anchor on the rules; confirm gates green; plan verification
  before code.
- **Roles:** Agent, Operator.
- **Activities:** re-read the session-start ritual; run `make check`; doctor;
  classify the task; **write the verification plan before the code**; skim the
  rule table.
- **Deterministic controls:**
  - `make check` SHALL pass before any edit (Tier 3).
  - `verify.sh` doctor (Tier 3).
- **Non-deterministic (judgment only):** re-reading the ritual, classifying the
  task, writing the plan. These are Tier 4–5 and SHALL NOT be the sole
  enforcement of any pass/fail condition.
- **Evidence:** the written verification plan (a file or PR description), dated
  before the first code change.

### Phase 2 — Work intake (spec-driven)

- **Purpose:** define *what* to build and *how success is checked* before code
  exists.
- **Roles:** Agent (drafts), Operator (approves at each phase gate).
- **Activities:** specify → plan → tasks, one phase at a time, with a human
  approval between phases. Work items live on a **status board**:
  `specs/inbox → active → review → blocked → archived` (each `<status>/<slug>/`
  holds `spec.md`, `plan.md`, `tasks.md`, + optional research / data-model /
  contracts / quickstart). `make new-spec` scaffolds an item; `make mv-spec`
  transitions it.
- **Outputs:** `specs/<status>/<feature>/spec.md`, `plan.md`, `tasks.md`, plus
  `research.md`, `data-model.md`, `contracts/`, `quickstart.md`.
- **Deterministic controls:**
  - **Spec readiness gate** — a script SHALL fail if any requirement lacks a
    testable acceptance criterion (EARS) or if any `[NEEDS CLARIFICATION]` marker
    remains (Tier 3). *(Recommended control: `scripts/spec_lint.py`; it lints the
    committed states `active/` + `review/`.)*
  - **Transition gate** — `make mv-spec … TO=active` (or `review`) SHALL run the
    readiness gate first and refuse to move a spec that is not ready (Tier 3).
    This is what makes "readiness gate passes → active" deterministic rather
    than a memory rule; `inbox/`, `blocked/`, and `archived/` are exempt (pre-
    triage, paused-on-a-question, and terminal respectively).
  - Phase-gate approvals recorded in the spec status line (Tier 5, but the gate
    itself is auditable).
- **Evidence:** approved spec/plan/tasks committed under `specs/<status>/<feature>/`.

### Phase 3 — Inner loop (implement + verify)

- **Purpose:** implement in small, verifiable units, each ending in a state a
  check can prove.
- **Roles:** Agent.
- **Activities:** plan → execute → evidence → verify; test-first (red → green);
  one verifiable unit per commit.
- **Deterministic controls:**
  - `make check` — fmt + lint + typecheck + tests (Tier 2–3).
  - `verify.sh` — drive the real surface, capture evidence (Tier 3).
  - `make mutate` — mutation testing, "verify the verifiers" (Tier 3).
- **Evidence:** command output + exit codes; artifacts in `artifacts/`.

### Phase 4 — Done gate

- **Purpose:** prove the change works against the real artifact.
- **Roles:** Agent (produces evidence), Reviewer (checks it).
- **Activities:** run the Iron Law — **Identify** the command → **Run** it fresh
  on current `HEAD` → **Read** the full output → **Verify** it proves the claim.
- **Deterministic controls:**
  - `make check` SHALL pass (Tier 3).
  - `make verify` SHALL pass and produce artifacts (Tier 3).
  - Evidence files SHALL exist in `artifacts/` (Tier 3 — a CI step can assert
    non-empty artifacts).
- **Evidence:** artifacts attached to the PR; the command + output pasted.

### Phase 5 — Review & merge

- **Purpose:** independent review; merge only behind gates.
- **Roles:** Reviewer (fresh), Operator/Approver.
- **Activities:** reviewer reads **evidence first, then diff**, against the spec;
  adversarial pass for risky changes.
- **Deterministic controls:**
  - CI required checks (typecheck + lint + tests + evidence) (Tier 2–3).
  - Branch protection + CODEOWNERS on `main` (Tier 3).
  - PR template with an evidence section (Tier 5, but the CI evidence check is
    Tier 3).
- **Evidence:** PR with artifacts, gates passed, terminal state
  (`verified` / `partial` / `failed`).

### Phase 6 — Release & deploy

- **Purpose:** ship small, provable releases.
- **Roles:** Operator/Approver.
- **Deterministic controls:**
  - Release CI (build + test + package) (Tier 3).
  - Tag known-good states (Tier 3).
  - Perf check with before/after numbers (Tier 3).
- **Evidence:** release notes with the gate results and perf numbers.

### Phase 7 — Correction loop (continuous)

- **Purpose:** every correction becomes a permanent check.
- **Roles:** Agent, Operator.
- **Activities:** group mistakes into classes (a class = happened twice) → encode
  at the highest feasible tier → prove the check fails on the real past mistake →
  clean existing instances → update the rule table.
- **Deterministic controls:** the new check itself (Tier 1–3), added in the same
  PR.
- **Evidence:** the new lint rule / test / type, plus a demonstration that it
  fails on the old mistake.

### Phase 8 — Outer loop (automation, only after the inner loop is trusted)

- **Purpose:** automated runs that drive the real app and open fix PRs.
- **Roles:** Orchestrator agent, Approver.
- **Deterministic controls:**
  - Sandbox with deny-by-default network (Tier 3).
  - Deny rules for forbidden surfaces (Tier 3).
  - Budget/turn caps (Tier 3).
  - Branch protection — automation SHALL NOT rewrite shared history (Tier 3).
- **Evidence:** run logs, PRs with evidence, revert rate.

### Phase 9 — Metrics (continuous)

- **Purpose:** measure trust rather than assert it.
- **Deterministic controls:**
  - CI metrics: revert rate, CI failure rate, verification coverage (Tier 3).
  - Eval gate: agent/prompt/skill changes SHALL NOT regress the eval set (Tier 3).
- **Evidence:** the metrics dashboard with denominators stated.

## 7. Evidence standard

A claim is only as good as its evidence. The evidence type SHALL match the claim
type.

| Claim | Required evidence | Invalid "proof" |
|---|---|---|
| "Types/lint are clean" | typechecker + linter output, 0 errors | "I checked manually" |
| "Logic/bug fix works" | failing test before → passing test after | "it compiles" |
| "Feature works end-to-end" | run transcript / HTTP response / log / screenshot | unit tests with mocked boundaries only |
| "Refactor preserves behavior" | entire suite passes unchanged + one new test | "I only moved code" |
| "Performance improved" | before/after numbers on a frozen fixture | "should be faster" |
| "Subagent finished" | parent re-ran authoritative checks on current `HEAD` | the subagent's summary |

## 8. Definition of Done (normative)

A task is done **only** when all of the following hold:

1. The change is the smallest that meets the goal.
2. `make check` passes on current `HEAD`.
3. `make verify` passes and its artifacts exist in `artifacts/`.
4. The behavior was driven through the real surface; side effects were checked.
5. No hidden workarounds, dead code, or justification comments.
6. Every new correction class is encoded as a check (Phase 7) and the rule table
   is updated.
7. The PR states a terminal state: `verified` / `partial` / `failed`.

---

# Part II — Conformance Audit Guide

## 9. Audit scope and method

The auditor answers one question: **does this project's harness conform to Part
I?** The audit is evidence-based, not opinion-based.

**Method:**
1. **Collect** the artifacts (Part I outputs) and the deterministic controls.
2. **Re-run** the controls the project claims are green (`make check`,
   `make verify`, `make mutate`) — do not trust recorded output; reproduce it.
3. **Sample** evidence for recent changes (Phase 4 artifacts).
4. **Classify** each control as conform / minor / major ( §12).
5. **Report** findings with the specific file/command that evidences them.

**Rule:** the auditor SHALL NOT accept a self-report as evidence. If a control
cannot be re-run, that is a finding.

## 10. Evidence to sample

| Area | Evidence to request |
|---|---|
| Command surface | `Makefile` + `AGENTS.md` commands table |
| Gates | A fresh `make check` run (paste output) |
| Verification | `artifacts/` from a recent `make verify` |
| Spec process | `specs/{active,review}/<feature>/` with EARS criteria and no open `[NEEDS CLARIFICATION]` |
| Corrections | The rule table + the check added for the last correction |
| Determinism | For each pass/fail rule, its enforcement tier (D1–D3) |
| Safety | Branch protection, deny rules, sandbox config |
| Metrics | Revert rate, CI failure rate, eval results |

## 11. Conformance checklist

Each row is a control the auditor verifies. **Finding** is `C` (conform),
`m` (minor), or `M` (major).

| # | Control | How to verify (evidence) | Conform if | Finding |
|---|---|---|---|---|
| 1 | Single command surface (S1) | `Makefile` + `AGENTS.md` §2 | all actions reachable via `make` | |
| 2 | Same gate local/CI (S2) | compare `make check` with CI workflow | identical commands | |
| 3 | CI gate exists (Phase 0) | `.github/workflows/ci.yml` | runs typecheck+lint+format+tests | |
| 4 | `make check` green (Phase 1/4) | re-run it | exit 0 | |
| 5 | Verify harness exists & proven (Phase 0/4) | `verify/SKILL.md` + `scripts/verify.sh` + `artifacts/` | launch/doctor/drive/evidence/cleanup present; artifacts exist | |
| 6 | Feature map seeded (Phase 0) | `features/` | ≥1 feature with how-to-reach + how-to-drive | |
| 7 | Spec process (Phase 2) | `specs/{active,review}/<feature>/` | spec has EARS criteria; no open `[NEEDS CLARIFICATION]`; transitions gated by `make mv-spec` | |
| 8 | Spec readiness gate is deterministic (D1) | `scripts/spec_lint.py` + `make mv-spec` | a script fails on missing criteria/markers, and blocks promotion to `active`/`review` | |
| 9 | Tests are behavior tests (Phase 3) | sample a test | fails when behavior breaks, passes on internal change | |
| 10 | Mutation testing wired (Phase 3) | `make mutate` target + config | runs; surviving mutants triaged | |
| 11 | Done gate evidence (Phase 4) | recent PR + `artifacts/` | evidence attached; terminal state stated | |
| 12 | Reviewer ≠ author (Phase 5) | PR history | review by a fresh agent/human | |
| 13 | Branch protection (Phase 5/8) | repo settings | `main` protected; required checks | |
| 14 | Corrections encoded (Phase 7) | rule table + last correction | each correction has a Tier 1–3 check | |
| 15 | Determinism (D1–D3) | for each pass/fail rule | enforcement is Tier 1–3, not skill/prose | |
| 16 | No prod credentials (Phase 8) | sandbox config | deny-read creds; no-network default | |
| 17 | Metrics (Phase 9) | dashboard / CI | revert rate, CI failures, eval results with denominators | |
| 18 | Rule table maintained (S5) | `AGENTS.md` §7 | every rule paired with an enforcer | |

## 12. Findings classification and reporting

- **Conform (C)** — the control is present and re-runnable green.
- **Minor (m)** — present but with a gap that does not break trust (e.g., a
  SHOULD not met, or evidence stale but reproducible). Fix within the normal
  cycle.
- **Major (M)** — a SHALL is not met, or a claimed control cannot be reproduced
  (e.g., `make check` is red, no verify harness, a pass/fail rule left to prose).
  Fix before the next release.

**Report format:**

```
Finding #<n>: <control name> — <C/m/M>
Evidence: <file path / command / output>
Gap: <what is missing or not reproducible>
Required action: <the Tier 1–3 control to add, or the fix>
```

**Escalation:** any **Major** finding SHALL be resolved before the project is
considered agent-ready, and before any outer-loop automation is enabled.

---

## Appendix A — Control-to-enforcement mapping

| Harness artifact | Tier | Deterministic? | Enforces |
|---|---|---|---|
| Type system (branded types, variants) | 1 | Yes | illegal states unrepresentable |
| Lint / banned-API rules | 2 | Yes | architecture & API constraints |
| `make check` | 3 | Yes | fmt + lint + typecheck + tests |
| `scripts/verify.sh` | 3 | Yes | runtime behavior + evidence |
| `scripts/syntax_check.py` | 3 | Yes | syntax (write-free) |
| `make mutate` (mutmut / cargo-mutants) | 3 | Yes | tests kill real faults |
| `scripts/spec_lint.py` (recommended) | 3 | Yes | spec readiness (EARS, no open markers) |
| CI workflow | 3 | Yes | the merge gate |
| Pre-commit / Stop hook | 3 | Yes | per-edit / done-gate enforcement |
| `verify/SKILL.md` | 4 | No | procedure documentation (how to drive) |
| `AGENTS.md` | 5 | No | judgment calls only |
| README / docs | 5 | No | human context |

**Reading the table:** if a row is Tier 4–5 but describes a pass/fail condition,
that is a D1 violation — move it to Tier 1–3.

## Appendix B — Artifact index (what the auditor asks for)

| Artifact | Path | Produced in |
|---|---|---|
| Control plane | `AGENTS.md` | Phase 0 |
| Session ritual | `AGENT-TRUST-SESSION-START.md` | Phase 0 |
| Command surface | `Makefile` | Phase 0 |
| CI gate | `.github/workflows/ci.yml` | Phase 0 |
| Verify contract | `verify/SKILL.md` | Phase 0 |
| Verify script | `scripts/verify.sh` | Phase 0 |
| Feature map | `features/` | Phase 0 |
| Constitution | `specs/_constitution.md` | Phase 0 |
| Specs | `specs/<status>/<feature>/` | Phase 2 |
| Evidence | `artifacts/` | Phase 3–4 |
| Rule table | `AGENTS.md` §7 | Phase 0, updated in Phase 7 |
| Evals | `evals/` | Phase 9 |
| Dependency log | `docs/deps.md` | Phase 0 |
| Decision records | `docs/adr/` | Phase 0 |