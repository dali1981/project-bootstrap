# Handover — Agent Harness Project

**For:** a fresh agent/context picking this up with no prior conversation.
**Written by:** the previous context (model label `ERNIE-5.5-Flash-Preview`, though the environment reported `claude-opus-4-8`).
**Date:** 2026-11-18.

---

## TL;DR

We built a **harness definition kit**: vocabulary, a file manifest, a normative
process + audit guide, a glossary, and **five runnable starter repos** (Python /
Rust / polyglot; CLI / web / library) that implement the harness. Everything is
written and validated offline except mutation testing (needs a real environment).

**Status update (this session):** the **status-driven spec workflow** (§6) is now
**implemented across all five kits** — templates, status dirs, `spec.py`
(new/board/mv), the transition gate, and the migrated worked examples. See §6.

---

## 1. What this project is

The user wanted to name and define "the set of files that determine how
development, deployment, testing, and workflow happen" in a project. We settled
on the term **agent harness** (a.k.a. agent environment); designing it is
**harness engineering**; the file list is a **harness manifest**.

The governing principle (from the source guidelines): **deterministic beats
prose** — anything a machine can enforce must not live in a comment, doc, or
memory. Push every constraint as high as it will go (types → lint → script/hook
→ skill → prose).

Source material lives in three sibling folders (read-only inputs):
`0. Guidelines/`, `0_Guidelines-dsh/`, `0_Guidelines-glm-5.3/`.

---

## 2. Working constraints (important)

- **Work only inside** `1. Project bootstrap/ERNIE-5.5-Flash-Preview/`. This is
  "my" folder.
- **Do NOT read** the contents of `1. Project bootstrap/` (the user's other
  content). Only create/access the `ERNIE-5.5-Flash-Preview/` subtree.
- **Do not request network access** unless the user asks. The user explicitly
  said the local environment is enough; run `make install` / `make mutate` in
  their environment, not in the sandbox.
- Prefer **deterministic checks** (hooks, scripts, CI) over skills/prose
  whenever a check can be mechanized.

---

## 3. Deliverables (all in this folder)

### Root documents

| File | What it is |
|---|---|
| `README.md` | Index of everything below |
| `VOCABULARY.md` | The "what is this called" essay (harness, harness engineering, etc.) |
| `GLOSSARY.md` | A–Z of ~55 macro/process concepts (no code): trust stack, inner/outer loop, EARS, evidence, mutation testing, … |
| `FILE-MANIFEST.md` | The list of files to include in a project, grouped by layer, with MVP subset + rule table |
| `PROCESS.md` | Narrative overview of the workflow |
| `PROCESS-REFERENCE.md` | **Normative process reference + conformance audit guide** (SOP with roles/phases/deterministic controls, evidence standard, definition of done, 18-row audit checklist) |
| `HANDOVER.md` | This file |

### `starter-kits/` — five runnable repos

| Kit | Stack | Surfaces | Spec example | Mutation |
|---|---|---|---|---|
| `polyglot/` | Python + Rust | lib + CLI + web (each) | `specs/archived/shout-greeting/` | `make mutate-rs` (cargo-mutants) |
| `python-cli/` | Python | lib + CLI | — (constitution only) | `make mutate` (mutmut) |
| `rust-cli/` | Rust | lib + CLI | — (constitution only) | `make mutate` (cargo-mutants) |
| `rust-web/` | Rust (Axum) | web API | `specs/archived/greet-by-path/` | `make mutate` (cargo-mutants) |
| `python-web/` | Python (FastAPI) | web API | `specs/archived/greet-by-path/` | `make mutate` (mutmut) |

Every kit has the full harness: `AGENTS.md` (control plane + rule table),
`AGENT-TRUST-SESSION-START.md`, `Makefile` (uniform interface), `README.md`,
`.gitignore`, `.env.example`, `.github/` (CODEOWNERS, PR template, `ci.yml`),
`specs/`, `features/`, `verify/`, `scripts/`, `evals/`, `docs/` (deps + ADR).

**The portability contract:** every kit exposes the same `make` interface
(`install`, `check`, `lint`, `test`, `mutate`, `verify`). The harness files are
identical in shape; only recipe bodies differ. That is what makes the workflow
portable across languages.

### The uniform `make` interface

```
make install    set up dependencies
make check      the full gate (fmt + lint + typecheck + tests + syntax + specs)
make lint       static analysis (ruff/mypy or clippy)
make test       tests only
make mutate     mutation testing (verify the verifiers)   [mutate-rs in polyglot]
make verify     the scripted proof machine (doctor → drive → evidence → cleanup)
make clean      remove build artifacts
```

---

## 4. Key concepts / decisions (so you don't re-derive them)

- **Determinism ladder** (in `PROCESS-REFERENCE.md` §4): Tier 1 type → 2 lint →
  3 script/hook → 4 skill → 5 prose. Normative rules D1–D4: a pass/fail check
  SHALL NOT live only in a skill/prose; prefer a hook/script to a skill.
- **Trust stack**: codebase/architecture → static analysis → validation → prose →
  human review. Build widest/cheapest first.
- **Spec-driven pipeline**: `specs/<status>/<feature>/` with `spec.md` (EARS criteria) →
  `plan.md` → `tasks.md` → implement, moving across the status board
  (`inbox → active → review → blocked → archived`). Constitution at
  `specs/_constitution.md`.
- **Verify harness**: `scripts/verify.sh` = launch → doctor → drive → evidence →
  cleanup. `verify/SKILL.md` documents it; the *script* is the enforcement.
- **spec_lint.py**: a Tier-3 gate that fails if a spec has an open
  `[NEEDS CLARIFICATION]` marker, no acceptance criteria, or an AC missing
  `SHALL`. Default glob `specs/*/spec.md`.
- **Mutation testing**: mutmut (Python) / cargo-mutants (Rust). "Verify the
  verifiers." Scheduled in CI, not per-PR.
- **Rule table**: in every `AGENTS.md` §7 — each rule paired with its enforcer.

---

## 5. Validation status (what is proven)

- **polyglot, python-cli, rust-cli** — `make check` + `make verify` pass fully
  offline (Rust stdlib-only; Python stdlib `unittest`).
- **rust-web** — builds with axum 0.7.9; clippy clean; **6 unit + 5 HTTP tests**
  (tower `oneshot`) pass. (Validated earlier with a one-time network fetch.)
- **python-web** — **11 pytest tests** pass (6 core + 5 HTTP via `TestClient`).
- **spec_lint.py** — now lints `active/` + `review/`; **fails on a deliberately
  broken spec** (missing `SHALL`, open marker) and **blocks promotion** via
  `make mv-spec` — proven both ways.
- **Status-driven spec workflow** — implemented in all 5 kits; `make check`
  green in polyglot after migrating `shout-greeting` to `archived/`; the
  transition gate (refuse on open clarification, pass once resolved) and the
  `**Status:**` auto-update were exercised end-to-end.
- **Mutation testing** — **NOT run.** It needs `cargo install cargo-mutants` /
  `pip install mutmut` (network) and a normal environment. The sandbox blocks
  POSIX semaphores (mutmut multiprocessing) and libcst wheels. The config and
  `make` targets are wired; run them in the user's environment.

---

## 6. Status-driven spec workflow (implemented this session)

The static `specs/<feature>/spec.md` had **no workflow state** and **never left
the tree** (bloat). It is now a **status board**, implemented across all five
kits. This section records the design and what was built.

### Structure (every kit, identical)

```
specs/
├── _constitution.md          # immutable principles (stays at root)
├── _templates/               # copy to start a new work item
│   ├── spec.md
│   ├── plan.md
│   └── tasks.md
├── inbox/                    # ideas awaiting triage
├── active/                   # spec approved → being implemented
│   └── <feature>/            # spec.md, plan.md, tasks.md (+ optional research/data-model/contracts/quickstart)
├── review/                   # implemented, evidence attached, PR open
├── blocked/                  # paused (decision / dependency / credential)
└── archived/                 # shipped or abandoned — kept for traceability
```

### Status model (feature-level)

| Status | Entry | Exit |
|---|---|---|
| `inbox` | anyone adds an idea | spec written + readiness gate passes → `active` |
| `active` | spec approved | DoD met + PR open → `review`; paused → `blocked` |
| `review` | evidence attached, PR open | merged → `archived`; issues → `active` |
| `blocked` | paused | unblocked → `active`; abandoned → `archived` |
| `archived` | shipped/abandoned | terminal (kept) |

Transitions use `git mv` (preserves history). The feature map (`features/`)
stays separate — it is the user-POV behavior index, not a work item.

### Template spec (`_templates/spec.md`)

```markdown
# Spec — <Feature Name>

**Status:** inbox | active | review | blocked | archived
**Feature:** <feature-slug>
**Surfaces:** <CLI | Web | Library>
**Owner:** <human>

## 1. What & why (no how)
<One paragraph: what the user needs and why. No implementation.>

## 2. User stories
- **US-1:** As a <user>, I want <capability> so that <benefit>.

## 3. Acceptance criteria (EARS)
- **AC-1:** WHEN <condition> THE SYSTEM SHALL <behavior>.
- **AC-2:** IF <state> THE SYSTEM SHALL <behavior>.
<!-- Every AC must contain SHALL (testable). Mark unknowns; don't guess. -->

## 4. Constraints
## 5. Out of scope
## 6. Open questions
- `[NEEDS CLARIFICATION: <question>]` → **Resolved:** <answer>
## 7. Error strategy
```

### Tooling (Tier 3, identical across kits)

- `scripts/spec.py` — `new <slug>` (scaffold `inbox/<slug>/` from `_templates`),
  `board` (print the board), `mv <slug> <status>` (move; `git mv` with a
  plain-move fallback; auto-updates the `**Status:**` line).
- `scripts/spec_lint.py` — readiness gate; default glob is now
  `specs/{active,review}/*/spec.md` (the committed pipeline). `inbox/`,
  `blocked/`, `archived/` are exempt.
- `make new-spec NAME=<slug>` / `make specs` / `make mv-spec FROM=<slug> TO=<status>`.
- **Transition gate:** `make mv-spec … TO=active` (or `review`) runs
  `spec_lint.py` first and refuses to move a spec that is not ready — so
  "readiness gate passes → active" is deterministic, not a memory rule.

### Decisions taken (the handover's defaults, plus one refinement)

1. `blocked` = **directory** (not a flag).
2. **Replaced** the flat `specs/<feature>/` entirely (no hybrid).
3. **All 5 kits**; existing worked examples migrated to `archived/`
   (`polyglot/…/shout-greeting`, `python-web`/`rust-web/…/greet-by-path`).
4. **Refinement:** the readiness gate lints `active/` + `review/` only (not all
   five dirs). Reason: `inbox/` is pre-triage (a rough idea must not break
   `make check`), `blocked/` may be paused *on* an open question, `archived/` is
   terminal. The gate is enforced on the transition instead.

### Validation

`make check` green in polyglot after migration; the full flow was exercised:
`new-spec` → open clarification → `mv-spec TO=active` **refused** → resolve →
`mv-spec TO=active` **succeeded** (Status line auto-updated) → `lint-specs` OK.
The spec tooling is stack-independent; run `make check` in the other 4 kits in
your environment (the web kits need a one-time `make install`).

---

## 7. Environment & sandbox notes (so you don't rediscover them)

- **Python:** `/usr/bin/python3` is **3.9.6** (use this). The `python3` on PATH is
  a **broken 3.7** that prints nothing — do NOT rely on it. No `uv`.
- **Rust:** 1.100 with `rustfmt` + `clippy` (both work offline).
- **Make:** GNU Make 3.81.
- **Network:** blocked by default. If you must fetch, request specific hosts
  (`crates.io`, `static.crates.io`, `index.crates.io`, `github.com` for cargo;
  `pypi.org`, `files.pythonhosted.org` for pip). The user prefers you don't.
- **Cargo writes:** `~/.cargo` is read-only in the sandbox. Set
  `CARGO_HOME="$TMPDIR/cargo-home"` to build with external crates.
- **Pip writes:** the bytecode cache path is blocked. Use
  `pip install --no-compile` and `export PYTHONPYCACHEPREFIX="$TMPDIR/pycache"`.
- **Sandbox writes:** project dirs + `$TMPDIR` are writable; `~/.cargo`,
  `~/Library/Caches`, `/tmp` are not.
- **Loopback/curl:** blocked in the sandbox, so `verify.sh` HTTP drives are
  skipped here (they run in the user's environment). HTTP layers were validated
  in-process (tower `oneshot` / FastAPI `TestClient`).

---

## 8. Suggested next actions

1. **Done this session:** status-driven spec workflow implemented across all 5
   kits (§6); `make check` green in polyglot; the transition gate proven.
2. **Run `make check` in the other 4 kits** in your environment (rust-web /
   python-web need a one-time `make install`; the sandbox can't fetch crates /
   wheels). The spec tooling itself is stack-independent and was validated in
   polyglot.
3. **Mutation testing** — still not run (needs `cargo-mutants` / `mutmut`); run
   `make mutate` / `make mutate-rs` in your environment.
4. (Optional) add more Tier-3 gates elsewhere, or extend `make specs` with a
   per-item status summary.

---

## 9. File map (quick reference)

```
ERNIE-5.5-Flash-Preview/
├── README.md                 index
├── VOCABULARY.md             what it's called (essay)
├── GLOSSARY.md               A–Z concepts
├── FILE-MANIFEST.md          the file list
├── PROCESS.md                narrative process
├── PROCESS-REFERENCE.md      normative process + audit guide
├── HANDOVER.md               this file
└── starter-kits/
    ├── README.md             index of the 5 kits
    ├── polyglot/             Python + Rust; lib+CLI+web; specs/archived/shout-greeting; mutate-rs
    ├── python-cli/           Python lib+CLI; mutate (mutmut)
    ├── rust-cli/             Rust lib+CLI; mutate (cargo-mutants)
    ├── rust-web/             Axum web; specs/archived/greet-by-path; mutate (cargo-mutants)
    └── python-web/           FastAPI web; specs/archived/greet-by-path; mutate (mutmut)
```

Each kit's internal layout is documented in its own `README.md` and `AGENTS.md`.