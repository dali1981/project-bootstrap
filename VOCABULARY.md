# Vocabulary — What This Is Called

This document settles the terminology for "the set of files that define how a
project's development, deployment, testing, and workflow happen." It is the
reference for the rest of this folder.

> **Canonical term list:** the full A–Z of every concept (including the process
> terms) is in [`GLOSSARY.md`](./GLOSSARY.md). This essay answers *"what is this
> called"*; the glossary is the reference.

---

## 1. The short answer

The collection of files, scripts, configs, and gates that define how
development, deployment, testing, and workflow happen in an agent-driven
project is called the **agent harness** (also: **agent environment**).

The practice of designing that collection is **harness engineering**.

The document that *lists* those files (this folder's `FILE-MANIFEST.md`) is a
**harness manifest** — also reasonably called a **bootstrap checklist** or
**project scaffold**.

> One-line formula used throughout the guidelines:
> **`Agent = Model + Harness`**
> The model writes code; the harness is everything around it that makes the
> output trustworthy.

---

## 2. Why "harness" and not the alternatives

People reach for several names. Here is how they differ, so we use the right
one:

| Term | What it actually means | Is it the whole thing? |
|---|---|---|
| **Agent harness / agent environment** | Everything around the model: instruction files, specs, lint/type config, tests, verify scripts, CI gates, sandbox, evals | **Yes — this is the umbrella term** |
| **Harness engineering** | The *practice* of designing the harness | The verb form |
| **Control plane** (`AGENTS.md`) | The single instruction file agents read | No — one file inside the harness |
| **CI/CD pipeline** | The automated build/test/deploy gates | No — one layer of the harness |
| **Verification harness / verify skill** | The scripted launch→doctor→drive→evidence→cleanup loop | No — one component |
| **Context engineering** | The subset about *what the agent sees* (durable files, fresh context, subagent isolation) | No — a discipline within harness engineering |
| **Trust stack / trust pyramid** | The layered model of *where* a constraint is enforced (architecture → types → lint → test → prose → human) | The mental model the harness implements |
| **Definition of Done** | The evidence standard a change must meet | A policy the harness enforces |
| **Project template / scaffold** | A reusable starting layout | The *vehicle*; a scaffold is a harness pre-installed |
| **Documentation** | Prose humans read | No — docs are the weakest layer; the harness is *enforced*, not described |

**Rule of thumb:** if a constraint only lives in prose, it is documentation,
not harness. The harness is the part that *fails the build*.

---

## 3. The layered vocabulary (the trust stack)

The guidelines describe trust as a stack. Learn these six nouns; every file in
the manifest maps to one of them.

| Layer | Name | Question it answers | Example artifacts |
|---|---|---|---|
| 0 | **Codebase & architecture** | What *can* be written? | Directory layout, module boundaries, public APIs |
| 1 | **Static analysis** | What survives? | Typechecker, linter, formatter, banned-API rules |
| 2 | **Validation** | Does it actually work? | Unit/integration/e2e tests, property tests, runtime evidence |
| 3 | **Prose rules** | Judgment calls | `AGENTS.md`, rules files, skills |
| 4 | **Human review** | Is this the right intent? | PR review, adversarial pass |

(A parallel formulation in `0_Guidelines-dsh` numbers these 0–6 and splits
"runtime verification" and "formal verification" into their own layers. Same
idea, finer grain.)

Key principle that drives the whole design:

> **Deterministic beats prose.** Anything a machine can enforce must not live
> in a comment, a doc, or someone's memory. Push every constraint as far *up*
> the stack (toward architecture/types) as it will go.

---

## 4. The lifecycle vocabulary (the process)

These are the nouns and verbs of the workflow the harness supports:

| Term | Meaning |
|---|---|
| **Bootstrap** | Installing the harness on day one, before feature work |
| **Session start / kickoff** | The per-session ritual: re-read rules, confirm gates green, write the verification plan *before* code |
| **Spec → Plan → Tasks → Implement** | The four-phase path work takes to enter the repo (spec-driven development) |
| **Constitution** | Immutable principles every plan must pass |
| **Phase gate** | Human approval point between spec / plan / tasks |
| **Inner loop** | Agent writes → verifies → fixes → produces evidence (must be reliable first) |
| **Outer loop** | Orchestrated overnight/CI runs that drive the real app and open fix PRs (only after the inner loop is trusted) |
| **Verifiable unit** | A small change that ends in a state a check can prove |
| **Evidence** | The artifact (transcript, screenshot, log, test output) that proves a claim |
| **Done means proven** | A task is done when its evidence exists, not when its author believes it works |
| **Correction loop** | Every mistake becomes a permanent check (architecture → types → lint → test → prose last) |
| **Rule table** | The ledger pairing every rule with what enforces it |
| **Feature map** | User-POV index of what the app can do and how to drive it |
| **Revert rate** | The trust metric: reverted commits / total commits |

---

## 5. How the pieces fit (one picture)

```
                    work request
                         │
          ┌──────────────┴───────────────┐
          │  SPEC-DRIVEN WORKFLOWS       │  spec → plan → tasks → gates
          │  (how work enters)           │  intent enters here
          └──────────────┬───────────────┘
                         │
          ┌──────────────┴───────────────┐
          │  CONTEXT ENGINEERING         │  what the agent is allowed to see
          │  (durable files, fresh ctx)  │  AGENTS.md, specs, feature map
          └──────────────┬───────────────┘
                         │
          ┌──────────────┴───────────────┐
          │  HARNESS / WORKFLOW          │  plan → execute → evidence → verify
          │  (the daily loop)            │  TDD, hooks, worktrees, subagents
          └──────────────┬───────────────┘
                         │
          ┌──────────────┴───────────────┐
          │  GUARDRAILS & EVALS          │  sandbox, credentials, red-team,
          │  (the safety envelope)       │  evals, budgets, fail-closed
          └──────────────┬───────────────┘
                         │
          ┌──────────────┴───────────────┐
          │  AGENTS.md + TRUST GUIDELINES│  the contract the repo enforces
          │  (the control plane)         │  + per-session reinforcement
          └──────────────────────────────┘
```

The core guidelines answer *"what must always be true of the repo"*;
the harness answers *"what workflow, context, and safety practices make
autonomous agents produce trustworthy output inside it."*

---

## 6. Source map — where each term comes from

| Term | Primary source in the guidelines folders |
|---|---|
| Agent harness, `Agent = Model + Harness`, trust stack | `0_Guidelines-glm-5.3/AGENT-TRUST-GUIDELINES.md`, `0_Guidelines-dsh/.../AGENT_TRUST_GUIDELINES.md` |
| Control plane / `AGENTS.md`, rule table, commands table | `0_Guidelines-glm-5.3/additional/AGENTS-TEMPLATE.md` |
| Spec → plan → tasks, constitution, EARS, phase gates | `0_Guidelines-glm-5.3/additional/SPEC-DRIVEN-WORKFLOWS.md`, `0. Guidelines/additional/SPEC_AND_LOOP_ARCHITECTURE.md` |
| Verify skill (launch/doctor/drive/evidence/cleanup), feature map | `0_Guidelines-dsh/.../VERIFICATION_CONTROLS.md`, `0_Guidelines-glm-5.3/AGENT-TRUST-GUIDELINES.md` §4 |
| Inner/outer loop, TDD, hooks, subagents, worktrees, ACI | `0_Guidelines-glm-5.3/additional/HARNESS-WORKFLOW-PATTERNS.md` |
| Sandboxing, anti-slop, evals, fail-closed | `0_Guidelines-glm-5.3/additional/GUARDRAILS-AND-EVALS.md` |
| Context engineering, file layout | `0_Guidelines-glm-5.3/additional/CONTEXT-ENGINEERING.md` |
| Property-based & mutation testing | `0. Guidelines/additional/ADVANCED_TESTING_FOR_AI_CODE.md` |
| Deterministic hooks, completion gate, fresh reviewer | `0. Guidelines/additional/DETERMINISTIC_GUARDRAILS_AND_HOOKS.md` |
| Session-start ritual | `0_Guidelines-glm-5.3/AGENT-TRUST-SESSION-START.md`, `0_Guidelines-dsh/.../SESSION_KICKOFF.md` |