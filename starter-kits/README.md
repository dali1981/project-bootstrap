# Starter Kits — Portable Harnesses for Python / Rust

Five self-contained starter repos that implement the harness from
[`../FILE-MANIFEST.md`](../FILE-MANIFEST.md). Each is a real, runnable project —
not a placeholder — with the full trust stack wired up: a control plane
(`AGENTS.md`), a uniform `make` interface, static gates, behavior tests, a
scripted verification harness, a feature map, a spec/constitution, CI, and an
eval ledger.

**The point is portability.** The *workflow* is identical across all five kits;
only the recipe bodies under `make` differ. Learn it once, apply it everywhere.

---

## The kits

| Kit | Languages | Surfaces | Offline build? |
|---|---|---|---|
| [`polyglot/`](./polyglot/) | Python + Rust | library + CLI + web (each) | Rust: yes · Python core/CLI: yes · Python web: `pip install` |
| [`python-cli/`](./python-cli/) | Python | library + CLI | yes (stdlib only) |
| [`rust-cli/`](./rust-cli/) | Rust | library + CLI | yes (stdlib only) |
| [`rust-web/`](./rust-web/) | Rust | web API (Axum) | `cargo fetch` (network) |
| [`python-web/`](./python-web/) | Python | web API (FastAPI) | core: yes · app: `pip install` |

All five implement the **same greeting behavior** (`greet("Ada")` →
`Hello, Ada!`, plus an opt-in `shout` → `HELLO, ADA!`), so you can diff the
*shape* of the harness across languages and surfaces and see that only the
plumbing changes.

---

## The portability contract

Every kit exposes the **same `make` interface**:

```
make install    set up dependencies
make check      the full gate (fmt + lint + typecheck + tests + syntax)
make lint       static analysis only
make new-spec   scaffold a spec work item (NAME=<slug>)
make specs      print the spec board (work items by status)
make mv-spec    move a work item between status dirs (FROM=<slug> TO=<status>)
make test       tests only
make verify     the scripted proof machine (doctor → drive → evidence → cleanup)
make clean      remove build artifacts
```

Because the harness (`AGENTS.md`, `.github/workflows/ci.yml`, `verify/SKILL.md`,
`specs/`, `features/`, `evals/`) targets **only** these targets, the same
workflow files drop into any kit unchanged. Swapping languages or adding a
surface means editing recipe bodies, not re-designing the process.

> This is the answer to "make my work portable": the *harness* is the portable
> artifact. The language is a pluggable detail behind a stable command surface.

---

## Choosing a kit

- **Just Python, a CLI or library** → `python-cli/`.
- **Just Rust, a CLI or library** → `rust-cli/`.
- **A web API** → `rust-web/` (Axum) or `python-web/` (FastAPI).
- **Both languages, or several surfaces at once** → `polyglot/`.

### Carving out other shapes

Each kit is a subset/superset of the others, so you can derive any shape:

| You want | Do this |
|---|---|
| **Web app only** | Use `rust-web/` or `python-web/` directly. |
| **Library only** | Delete the front-ends (`apps/`, `python/src/greetlib/cli.py`, `web.py`); keep the library + tests. |
| **Add a third language** | Add its source + a `check-<lang>` / `test-<lang>` target under `make`; wire it into `check`/`test`. The harness is unchanged. |

---

## Spec-driven workflow, demonstrated end-to-end

[`polyglot/specs/archived/shout-greeting/`](./polyglot/specs/archived/shout-greeting/) is a
**worked example** of the full spec pipeline producing real, merged code — not a
template. It contains:

| File | Phase | What it shows |
|---|---|---|
| `spec.md` | 1. Specify | user stories + **EARS** acceptance criteria + `[NEEDS CLARIFICATION]` (resolved) |
| `research.md` | between specify/plan | cross-requirement analysis: contradictions, vague quantities, edge cases |
| `data-model.md` | 2. Plan | data shapes + invariants |
| `contracts/greet.md` | 2. Plan | the API contract (functions, CLI, web) |
| `plan.md` | 2. Plan | tech choices with rationale, test scenarios, phase -1 gates |
| `tasks.md` | 3. Tasks | discrete tasks, each with a demoable outcome, `[P]` markers, test-first order |
| `quickstart.md` | 4. Implement | the reviewer's validation scenarios |

The feature (`--shout` flag) is **implemented across both languages** and proven
by `make check` + `make verify`. The `tasks.md` checklist is fully ticked — it
doubles as the cross-session state the guidelines describe.

The two web kits ship the same treatment for a different feature:
[`rust-web/specs/archived/greet-by-path/`](./rust-web/specs/archived/greet-by-path/) and
[`python-web/specs/archived/greet-by-path/`](./python-web/specs/archived/greet-by-path/) each walk
the pipeline to add a `GET /greet/{name}` route — same spec shape, two frameworks.

These worked examples now live under `specs/archived/` — the terminal state of
the **status-driven spec board** every kit ships (`inbox → active → review →
blocked → archived`). See any kit's [`specs/README.md`](./polyglot/specs/README.md).

---

## Verify the verifiers (mutation testing)

Every kit ships a mutation-testing target that injects small deliberate faults
(mutants) and checks the test suite catches each one — a *surviving* mutant means
that code is effectively untested. This is the "verify the verifiers" layer from
`FILE-MANIFEST.md` §5. It runs on a schedule in CI, not per-PR (it is slow).

| Kit | Target | Tool |
|---|---|---|
| `python-cli`, `python-web` | `make mutate` | [mutmut](https://mutmut.readthedocs.io/) |
| `rust-cli`, `rust-web` | `make mutate` | [cargo-mutants](https://mutants.rs/) |
| `polyglot` | `make mutate-rs` | [cargo-mutants](https://mutants.rs/) |

```bash
cd python-cli && make install && make mutate              # mutmut
cd rust-cli   && cargo install cargo-mutants && make mutate   # cargo-mutants
```

---

## What every kit contains (the harness)

```
<kit>/
├── AGENTS.md                       the control plane: commands, boundaries, rule table
├── AGENT-TRUST-SESSION-START.md    the per-session ritual
├── Makefile                        the uniform interface
├── README.md                       how to build / run / verify
├── .gitignore, .env.example        secret hygiene
├── .github/
│   ├── workflows/ci.yml            the merge gate (runs `make check`)
│   ├── CODEOWNERS                  branch protection
│   └── pull_request_template.md    evidence section in every PR
├── specs/                          status board: _constitution, _templates, inbox/active/review/blocked/archived
├── features/                       feature map (user-POV, how to drive)
├── verify/SKILL.md                 verification harness contract
├── scripts/                        verify.sh + (python) syntax_check.py
├── evals/                          project-local eval ledger
├── docs/deps.md, docs/adr/         dependency log + decision trail
└── <source + tests>                the actual library / CLI / web
```

---

## Quick start (any kit)

```bash
cd <kit>
make check       # the full gate — green means trustworthy
make verify      # drive the real surface, capture evidence to artifacts/
```

Examples:

```bash
cd polyglot && make check && make verify     # drives Rust + Python CLIs
cd rust-web && make install && make check    # Axum: builds, clips, tests
cd python-web && make install && make test   # FastAPI: 11 tests incl. HTTP
cd python-cli && make install && make mutate # mutation testing (verify the verifiers)
```

---

## Provenance & related docs

- Vocabulary (what the harness is called): [`../VOCABULARY.md`](../VOCABULARY.md)
- Full file manifest: [`../FILE-MANIFEST.md`](../FILE-MANIFEST.md)
- Process (how the harness is used): [`../PROCESS.md`](../PROCESS.md)

## Validation notes

Validated with Python 3.9, Rust 1.100, and GNU Make.

- **polyglot, python-cli, rust-cli** — `make check` + `make verify` pass fully
  offline (Rust stdlib-only; Python stdlib `unittest`).
- **rust-web** — builds with axum 0.7.9; clippy clean; 6 unit + 5 HTTP tests
  (tower `oneshot`, incl. the `greet-by-path` route) pass. Needs a one-time
  `make install` (crates.io).
- **python-web** — 11 pytest tests pass (6 core + 5 HTTP via `TestClient`, incl.
  the `greet-by-path` route). `make check` (syntax + core) runs offline;
  `make test`/`make run` need a one-time `make install` (PyPI).
- **Mutation testing** — wired into all kits: `make mutate` (mutmut) in the
  Python kits, `make mutate` (cargo-mutants) in the Rust kits, `make mutate-rs`
  in the polyglot. Each needs a one-time tool install (mutmut / cargo-mutants)
  and was **not executed in this sandbox** (network + multiprocessing/semaphore
  restrictions), so run it in your own environment.

The `make verify` HTTP drives were exercised via in-process tests
(`tower::ServiceExt::oneshot` / FastAPI `TestClient`); the `curl`-based drive in
`verify.sh` runs in a normal environment with loopback access.