# Process — How the Harness Is Used

The file manifest (`FILE-MANIFEST.md`) defines *what* exists. This document
defines *how it is used*: the lifecycle from bootstrap to deploy, and the
per-session, per-task, and per-merge loops.

---

## 1. The one idea

> **Trust is not granted to agents by instructions — it is earned by the
> environment they operate in.**

The harness does the enforcing; prose only expresses judgment. Every process
below is a way of making that concrete.

---

## 2. Bootstrap (day one, before feature work)

Install the harness in trust-stack order. Foundations before factories.

1. **Baseline hygiene + API design pass** — clean the garden; no dead code,
   workarounds, or deprecated patterns for agents to copy.
2. **Boundaries + dependency enforcement** — module boundaries enforced
   mechanically; a shared module for shared types.
3. **Lint rules incl. banned-API catalogue** — agent-hazard APIs confined to
   framework code; error messages name the fix.
4. **Behavior-test discipline + CI** — `make check` green locally and in CI.
5. **Verify skill + feature map** — launch/doctor/drive/evidence/cleanup,
   proven end-to-end once; seed 3–5 top features.
6. **Formal verification** for the highest-risk area (concurrency, state,
   parsers) — only if such code exists.
7. **Only then:** thin prose rules (`AGENTS.md` rule table) and any
   outer-loop automation.

**Rule:** unreached layers substitute the human. That is the honest cost of
trusting agents early — not a failure, a decision.

---

## 3. Session start (every session, every agent)

A short ritual. If the repo lacks a gate below, installing it is the first task.

- [ ] **Re-read** `AGENT-TRUST-SESSION-START.md` (or the session-start section
      of `AGENTS.md`).
- [ ] **Gates green:** typecheck, lint, tests, verify harness — all pass, and
      the commands are the same locally as in CI.
- [ ] **Doctor pass:** if anything looks off, run the read-only doctor check
      before driving the app.
- [ ] **Classify the task:** bug fix / feature / refactor / perf /
      investigation — it decides the playbook and the gates.
- [ ] **Write the verification plan *before* the code:** what evidence will
      prove this done? Which feature-map entry covers it? What side effects get
      checked?
- [ ] **Skim the rule table:** which rules does today's work touch, and what
      enforces them?

---

## 4. How work enters (spec-driven development)

For any non-trivial change, work takes a four-phase path. A human reads each
artifact between phases; approval points are where intent enters. The work item
lives on a **status board** — `specs/inbox → active → review → blocked →
archived`; the paths below are shown in `inbox/`, and the item moves to `active/`
once its spec passes the readiness gate (`make mv-spec FROM=<slug> TO=active`).

```
specify  →  plan  →  tasks  →  implement
  │          │         │          │
  spec.md   plan.md   tasks.md   code + tests
```

| Phase | Artifact | Answers | Gate |
|---|---|---|---|
| 0. Constitution | `specs/_constitution.md` | What principles are immutable? | — |
| 1. Specify | `specs/inbox/<f>/spec.md` | WHAT users need and WHY — never HOW | Human reads spec |
| 2. Plan | `specs/inbox/<f>/plan.md` | HOW, with rationale | Human reads plan |
| 3. Tasks | `specs/inbox/<f>/tasks.md` | What order? | Human reads tasks |
| 4. Implement | `specs/active/<f>/` + code + tests | — | Gates green |

**Rules:**
- Acceptance criteria in **EARS** (`WHEN … THE SYSTEM SHALL …`) so each maps to
  a test.
- Ambiguity becomes `[NEEDS CLARIFICATION: …]` — progression blocks while
  markers remain. `make mv-spec … TO=active` enforces this: it runs the
  readiness gate and refuses to promote a spec with an open marker.
- Bug fixes get specs too: `WHEN … THE SYSTEM SHALL CONTINUE TO …` preserves
  unchanged behavior.
- Specs live on the feature branch, fully versioned. Regenerate, don't
  hand-patch: change spec → re-plan → re-derive tasks.
- Move items with `make mv-spec FROM=<slug> TO=<status>` (git mv; history kept);
  never hand-copy between status dirs.

---

## 5. The inner loop (per task)

The daily loop. This must be reliable before anything scales.

```
plan → execute → evidence → verify → (fix) → evidence
```

- **Plan before executing.** Produce an editable plan (file paths, approach);
  restart from the plan rather than patching a wrong build.
- **Give every task a pass/fail check** — test file, exit code, fixture-diff,
  screenshot-vs-mockup. The agent closes that loop itself.
- **TDD:** write tests → confirm they fail (red) → commit tests → implement
  without touching tests → iterate to green → commit separately.
- **Verifiable units:** small commits, each ending in a state a check can
  prove; check before starting the next.
- **Reproduce before fixing.** No bug fix without a failing test or repro
  showing the real defect first.
- **Root causes, not guards.** A guard is a fix only when the state it handles
  is legitimate.
- **Bulk work to subagents; summaries, not raw payloads, in the main thread.**
- **Don't block on the human** except for irreversible actions.

---

## 6. The done gate (definition of done)

A change is done when its **evidence** exists, not when its author believes it
works.

| Change type | Required evidence |
|---|---|
| Bug fix | Failing test reproducing defect → fix → test passes → run the app like a user, capture evidence |
| Feature | New behavior driven through the real surface; capture **action + resulting state**; verify side effects |
| Refactor | Entire existing suite passes unchanged + one new test proving preserved behavior |
| Perf | Before/after numbers on same machine/load; the limiter named; regressions reported with improvements |

**The Iron Law completion gate:** Identify (name the command) → Run (fresh,
against current `HEAD`) → Read (full output, exit code) → Verify (output
quantitatively proves the claim, attached to the report).

Evidence lives in `artifacts/`, attached to the PR. Artifacts survive cleanup.

---

## 7. Review & merge

- **Evidence first, then diff.** Review the PR's validation artifacts before
  the code. If artifacts don't show the agent understood the requirement, that
  is the finding.
- **Fresh reviewer ≠ writer.** A separate agent that never saw the conversation
  reviews the diff *against the spec*, skipping style.
- **Adversarial pass** for risky changes: a second model tries to break it;
  keep only findings a run proves.
- **Merge gates:** typecheck + lint + tests + attached evidence. Branch
  protection + CODEOWNERS + required checks on the default branch.
- **Terminal states are named:** `verified` / `partial` / `failed` — never
  "done" as prose.

---

## 8. Release & deploy

- **Fast, small release train** (near-daily is achievable). Small releases are
  provable releases.
- **Tag known-good states.**
- **Measure before/after on every perf change**; report improvements *and*
  regressions together.
- **Production feeds back into specs:** incidents and security findings update
  the spec and constitution for the next regeneration.

---

## 9. The correction loop (how trust compounds)

Every time you correct an agent:

1. **Mine history for the class** — group mistakes; a class counts once it has
   happened twice.
2. **Fix at the highest layer that works**, in order:
   architecture → types → lint/CI → test → **prose last**.
3. **Prove the new check** fails on a real past mistake, then passes on the fix.
4. **Clean existing instances** so the repo stops teaching the pattern.
5. **Update the rule table** in `AGENTS.md` in the same PR.

Higher layers win because they need no remembering.

---

## 10. The outer loop (only after the inner loop is trusted)

- **Trust curve:** each added agent multiplies output — good output with trust,
  slop without it.
- **Per release:** an orchestration agent spins up the project, drives and
  fuzz-tests the real app end-to-end, opens fix PRs, and — only once gates have
  earned it — auto-merges.
- **Five pre-flight questions** before any unattended run:
  1. Does it know what done looks like?
  2. Can it check its own work?
  3. What is it allowed to touch?
  4. What stops it? (turn/budget caps)
  5. Where does the result go, and who signs off?
- **Never unsupervised on prod.** No prod credentials in scope; deny rules run
  before any classifier.

---

## 11. Metrics — how you know trust is real

| Metric | Meaning |
|---|---|
| **Revert rate** | Reverted commits / total commits — *the* trust metric; keep low and stable while volume grows |
| CI failure rate before merge | Gate quality + agent discipline; should fall as coverage rises |
| Verification coverage | Which changes shipped with runtime/formal evidence |
| Eval pass rate | Project-local eval score; alarm on drift |

State the denominator, period, and comparison basis for every number.

---

## 12. Process at a glance

```
BOOTSTRAP (once)          foundations → boundaries → lint → tests → verify → rules → automate
   │
SESSION START (daily)     re-read → gates green → classify → write verification plan
   │
WORK ENTERS (per change)  spec → plan → tasks → [human gates] → implement
   │
INNER LOOP (per task)     plan → execute → evidence → verify → fix
   │
DONE GATE                 evidence exists → Iron Law → artifacts attached
   │
REVIEW & MERGE            evidence first → fresh reviewer → gates → merge
   │
RELEASE & DEPLOY          small train → tag → measure → feed back into specs
   │
CORRECTION LOOP (always)  mistake class → highest layer → prove → clean → rule table
   │
OUTER LOOP (later)        orchestrate → drive real app → fix PRs → earned auto-merge
   │
METRICS (continuous)      revert rate · CI failures · verification coverage · evals
```