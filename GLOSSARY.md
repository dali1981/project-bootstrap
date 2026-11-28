# Glossary

A–Z definitions of the **macro concepts and processes** used in the harness — not
code, classes, or APIs. Where a term names a control, its **tier** is given (see
`PROCESS-REFERENCE.md` §4, the determinism ladder).

Related: `VOCABULARY.md` (the short "what is this called" essay),
`PROCESS-REFERENCE.md` (the normative process + audit guide), `FILE-MANIFEST.md`
(the files).

## How to use

- **New to the harness?** Read `VOCABULARY.md` first, then this glossary.
- **Auditing a project?** Use `PROCESS-REFERENCE.md` Part II; this glossary
  defines the terms it uses.
- **Each entry:** *term* — definition. *(Tier n)* where the term is a control.

---

## A

**Agent** — an AI system that writes and modifies code. In this harness the agent
is the *author*; it never approves its own work.

**Agent-computer interface (ACI)** — the tools, commands, and output formats an
agent uses to act on a repo. Good ACI (guarded edits, bounded output, succinct
search, explicit empty output) measurably improves results.

**Agent environment** — see *agent harness*.

**Agent harness** — everything around the model that makes agentic development
deterministic and trustworthy: instruction files, specs, lint/type config, tests,
verify scripts, CI gates, sandbox, evals. Formula: **Agent = Model + Harness**.
The *harness* is the portable artifact; the language is a detail behind a stable
command surface.

**Approver** — the human role that authorizes irreversible actions (merge to
`main`, deploy, secret handling). Only an Approver may do so.

**Artifact** — evidence output (transcript, screenshot, log, test output) that
proves a claim. Lives in `artifacts/`; attached to PRs; survives cleanup.

**Audit / conformance audit** — an evidence-based assessment of whether a
project's harness meets the standard in `PROCESS-REFERENCE.md`. The auditor
re-runs controls rather than trusting self-reports.

**Auditor** — the role that performs a conformance audit. Must be independent of
the Operator being audited.

**Autonomy** — the degree to which an agent may act without human confirmation.
Reversible work proceeds autonomously; irreversible work is human-gated.

## B

**Blast radius** — the maximum damage a single agent or run can do. Bounded by
sandbox, deny rules, and least privilege.

**Bootstrap** — installing the harness on day one, before feature work, in
trust-stack order (Phase 0).

**Branch protection** — a Tier 3 control preventing force-push/deletion on
`main` and requiring checks before merge.

## C

**Checkpoint** — a restorable snapshot (e.g., a commit or tag) that lets an agent
rewind a bad approach cheaply. Supplements git; does not replace it.

**CI gate / merge gate** — the automated checks (typecheck + lint + format +
tests + evidence) that must pass before merge. *(Tier 3)*

**Code is memory** — the principle that whatever stands in the repo becomes the
convention agents copy. Keep the nearest example good; delete old ways.

**Command surface** — the single `make` interface (`install`, `check`, `lint`,
`test`, `mutate`, `verify`) through which all build/test/verify actions are
reached. Agents SHALL NOT invent ad-hoc commands.

**Constitution** — the immutable principles (`specs/_constitution.md`) every plan
and change must pass. Amendable, not editable.

**Context engineering** — structuring what the agent reads: durable files over
chat memory, fresh context, subagent isolation, just-in-time retrieval.

**Context rot** — the degradation of agent performance as the context window
fills. Countered by fresh context per task and subagent delegation.

**Control plane** — the instruction file (`AGENTS.md`) agents read: commands,
boundaries, verification standard, rule table.

**Correction loop** — the practice of turning every agent mistake into a
permanent check at the highest feasible tier (Phase 7).

**Coverage (line vs mutation)** — line coverage proves a line *ran*; mutation
coverage proves a test would *catch a fault* on that line. Mutation testing is
the stronger measure.

## D

**Definition of Done (DoD)** — the normative standard a change must meet before
it is "done": smallest change, `make check` green, `make verify` green with
artifacts, real-surface drive, no workarounds, corrections encoded, terminal
state stated.

**Deny rule** — a Tier 3 control that forbids a surface (e.g., never read
`.env`, never touch `migrations/`) in every permission mode.

**Deterministic vs non-deterministic** — a deterministic control (type, lint,
script, hook, CI) runs every time regardless of what the model decides; a
non-deterministic control (skill, prose) depends on the agent recalling it.

**Determinism ladder** — the tier ordering (1 type → 2 lint → 3 script/hook →
4 skill → 5 prose). Push every constraint as high as it will go.

**Doctor** — a read-only health check answering "is this instance worth
driving?" (process up, right version, port owned by us). Part of the verify
harness.

**Drive** — exercising the real surface (CLI/HTTP/UI) the way a user would, using
stable handles (routes, selectors, prompt strings). Part of the verify harness.

## E

**EARS** — Easy Approach to Requirements Syntax: `WHEN <condition> THE SYSTEM
SHALL <behavior>`. Every requirement maps to a test case.

**Eval / eval set** — a project-local set of tasks with golden tests and rubrics
that defines "good" and gates agent/prompt/skill changes. The trust ledger.

**Evidence** — the artifact that proves a claim. Must match the claim type (see
`PROCESS-REFERENCE.md` §7). "It compiles" is not evidence.

## F

**Fail-closed** — a safety default: if a sandbox or check is unavailable, exit
rather than proceed unprotected.

**Feature map** — a user-POV index of what the app can do: one file per feature
with how-to-reach, how-to-drive, and gotchas. The completeness definition and
review surface.

**Fresh context** — starting a task in a clean context (new session) rather than
carrying a long history. Counters context rot.

## G

**Gate (phase gate)** — a human approval point between spec / plan / tasks, or a
machine check that must pass before the next step.

**Golden test** — a test whose expected value derives from the requirement, not
from a run of the code under test.

## H

**Harness engineering** — the practice of designing the agent harness.

**Harness manifest** — the document listing the files that make up the harness
(`FILE-MANIFEST.md`); also called a bootstrap checklist.

**Hook** — a Tier 3 script the harness runs on an event: *PreToolUse* (block
destructive commands), *PostToolUse* (format after edit), *Stop* (gate "done" on
typecheck/tests). Deterministic; the model does not run it.

## I

**Inner loop** — the per-task loop: agent writes → verifies → fixes → produces
evidence. Must be reliable before any automation.

**Iron Law** — the four-step done gate: **Identify** the command → **Run** it
fresh on `HEAD` → **Read** the output → **Verify** it proves the claim.

## L

**Lint rule** — a Tier 2 static check. A lint rule *is* a correction: every time
you correct an agent, encode it here. Error messages name the fix and root cause.

## M

**Merge gate** — see *CI gate*.

**Mutation testing** — a Tier 3 practice that injects small deliberate faults
(*mutants*) into the code and checks the test suite catches each one. "Verify the
verifiers."

**Mutant** — a small deliberate fault injected into code by a mutation tool.

**Surviving mutant** — a mutant the test suite did *not* catch; the covered code
is effectively untested. A finding, not a failure to hide.

## N

**[NEEDS CLARIFICATION]** — a marker in a spec for an unresolved question.
Progression is blocked while any remain; the agent SHALL NOT guess.

## O

**Operator** — the human project owner: owns the standard, approves specs/plans
and irreversible actions, judges evidence and intent.

**Outer loop** — automated runs (per release) that spin up the project, drive the
real app, open fix PRs, and — only once gates have earned it — auto-merge. Enabled
only after the inner loop is trusted.

## P

**Phase gate** — see *gate*.

**Plan** — the `specs/<status>/<feature>/plan.md` artifact: HOW, with rationale, data
models, contracts, and test scenarios.

**Proof machine** — the scripted verification harness (`verify.sh`) that launches
the app, drives it, captures evidence, and cleans up.

**Prose rule** — a Tier 5 rule in `AGENTS.md` or docs. Carries only judgment
calls; nothing that fails silently when skipped belongs here.

## R

**Regression set** — the part of the eval set built from real failures (reverted
PRs, corrected mistakes). Makes evals grow with the codebase.

**Revert rate** — reverted commits / total commits. *The* trust metric: keep it
low and stable while volume grows.

**Reviewer** — the role that independently checks a change against the spec and
evidence. Must not be the author.

**Rule table** — the ledger in `AGENTS.md` pairing every rule with what enforces
it. A rule without an enforcer is a wish — delete it or enforce it.

## S

**Sandbox** — an isolated environment (container/VM) with least privilege and
deny-by-default network, in which unattended agents run.

**Session start / kickoff** — the per-session ritual: re-read the rules, confirm
gates green, write the verification plan before code (Phase 1).

**Skill** — a Tier 4 packaged procedure (e.g., `verify/SKILL.md`). Non-
deterministic: reserved for judgment; SHALL NOT be the sole enforcement of a
pass/fail condition (D3).

**Spec** — the `specs/<status>/<feature>/spec.md` artifact: WHAT users need and WHY,
with EARS acceptance criteria. The review surface; code serves the spec.

**Spec-driven development (SDD)** — the pipeline spec → plan → tasks → implement,
with human approval between phases. Intent enters at the spec; code is generated
output.

**Spec readiness gate** — a Tier 3 script that fails if any requirement lacks a
testable criterion or any `[NEEDS CLARIFICATION]` marker remains.

## T

**Task** — a discrete, executable unit in `specs/<status>/<feature>/tasks.md`, each with a
demoable outcome. The checklist doubles as cross-session state.

**Terminal state** — the named end state of a change: `verified` / `partial` /
`failed`. Never "done" as prose.

**Tier** — a level in the determinism ladder (1 type … 5 prose). Higher tiers
need no remembering.

**Trust stack / trust pyramid** — the layered model of where a constraint is
enforced: codebase/architecture → static analysis → validation → prose → human
review. Build from the widest, cheapest layer down.

## V

**Verifiable unit** — a small change that ends in a state a check can prove.
Commit per verifiable unit.

**Verification harness / verify skill** — the scripted launch → doctor → drive →
evidence → cleanup loop (`scripts/verify.sh` + `verify/SKILL.md`). The repo's
proof machine.

## W

**Worktree** — a separate git checkout for an agent/task, so parallel or
unsupervised work does not collide. One worktree per agent.

---

## Quick map: concept → tier

| Concept | Tier |
|---|---|
| Type system, lint rule, CI gate, hook, script (`make check`, `verify.sh`, `make mutate`, `spec_lint.py`) | 1–3 (deterministic) |
| Skill (`verify/SKILL.md`) | 4 (non-deterministic) |
| Prose (`AGENTS.md`, README) | 5 (non-deterministic) |