# Project Bootstrap — Harness Definition

Answers two questions:

1. **What is this called?** — the set of files that define how development,
   deployment, testing, and workflow happen is the **agent harness** (a.k.a.
   **agent environment**). Designing it is **harness engineering**. The list
   itself is a **harness manifest** / **bootstrap checklist**.
2. **Which files belong in it?** — see `FILE-MANIFEST.md`.

---

## Contents

| File | What it answers |
|---|---|
| [`HANDOVER.md`](./HANDOVER.md) | **Start here for a fresh context**: current state, key decisions, the status-driven spec workflow (implemented), environment notes, next actions |
| [`VOCABULARY.md`](./VOCABULARY.md) | What this is called; term-by-term definitions; what it is *not*; the trust-stack and lifecycle vocabulary |
| [`GLOSSARY.md`](./GLOSSARY.md) | **A–Z of the macro/process concepts** (no code): harness, trust stack, inner/outer loop, EARS, evidence, mutation testing, … |
| [`FILE-MANIFEST.md`](./FILE-MANIFEST.md) | **The list of files** to include, grouped by layer, with purpose and source; MVP subset; rule table |
| [`PROCESS-REFERENCE.md`](./PROCESS-REFERENCE.md) | **The normative process reference + conformance audit guide**: roles, phases, deterministic controls, evidence standard, definition of done, and an auditor's checklist |
| [`PROCESS.md`](./PROCESS.md) | Narrative overview of how the files are used: bootstrap → session start → spec → inner loop → done gate → review → deploy → correction loop → outer loop |
| [`starter-kits/`](./starter-kits/) | Five runnable starter repos (Python / Rust / polyglot; CLI / web / library) implementing the harness |

---

## The 30-second version

**Name:** the **agent harness** — everything around the model that makes
agentic development deterministic and trustworthy (`Agent = Model + Harness`).

**Files (MVP, build in this order):**

1. `AGENTS.md` — the control plane (commands, boundaries, rule table)
2. `Makefile` / `package.json` — the only supported commands (`make check`)
3. Typecheck + lint + format config — static gates
4. `tests/` — behavior tests
5. `.github/workflows/ci.yml` — the CI gate
6. `verify-<app>/SKILL.md` — launch / doctor / drive / evidence / cleanup
7. `features/` — the feature map
8. `.gitignore` + `.env.example` — secret hygiene
9. `specs/_constitution.md` — immutable principles
10. `.github/pull_request_template.md` — evidence section

**Principle that governs all of it:**

> **Deterministic beats prose.** Anything a machine can enforce must not live
> in a comment, a doc, or someone's memory. Push every constraint as far up the
> stack (toward architecture and types) as it will go.

---

## Provenance

Synthesized from the three guidelines folders:

- `0. Guidelines/` — `AGENT_TRUST_GUIDELINES.md`, `VERIFICATION_AND_CONSTRAINTS_PATTERNS.md`, `additional/` (testing, guardrails, spec & loop architecture)
- `0_Guidelines-dsh/` — `agent-trust-guidelines/` (guidelines, verification controls, session kickoff, workflows)
- `0_Guidelines-glm-5.3/` — `AGENT-TRUST-GUIDELINES.md`, `AGENT-TRUST-SESSION-START.md`, `additional/` (AGENTS template, spec-driven, harness patterns, guardrails & evals, context engineering)

Per-term source mapping is in `VOCABULARY.md` §6.