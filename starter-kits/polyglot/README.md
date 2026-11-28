# Polyglot Starter (Python + Rust · CLI + Web + Library)

A reference harness for a project that spans **Python and Rust** and exposes a
**library**, a **CLI**, and a **web app** in each. The point is *portability*:
the workflow (commands, gates, verification, spec process) is identical across
languages — only the recipe bodies under `make` differ.

```
polyglot/
├── crates/core/        Rust library  (greetlib)      ← single source of truth
├── apps/cli/           Rust CLI      (greet-cli)
├── apps/web/           Rust web      (greet-web, stdlib-only)
├── python/             Python library + CLI + FastAPI web
├── specs/              status-driven work items (see specs/README.md)
├── features/           feature map (user-POV, how to drive)
├── verify/             verification harness contract
├── scripts/verify.sh   the proof machine (launch/drive/evidence/cleanup)
├── evals/              project-local eval set
├── artifacts/          evidence output (gitignored)
├── AGENTS.md           the control plane agents read
└── Makefile            the uniform interface
```

## Quick start

```bash
make install     # python dev+web extras, cargo fetch   (needs network once)
make check       # fmt + clippy + tests + syntax + specs (offline-capable)
make lint-specs  # spec readiness gate (EARS + no open [NEEDS CLARIFICATION])
make new-spec NAME=<slug>            # scaffold inbox/<slug>/ from specs/_templates
make specs                           # print the spec board (work items by status)
make mv-spec FROM=<slug> TO=<status> # move a spec between status dirs (gates on →active)
make verify      # launch + drive + evidence + cleanup
make mutate-rs   # mutation testing (Rust) — verify the verifiers (needs cargo-mutants)
```

Run a front-end directly:

```bash
cargo run -p greet-cli -- Ada          # -> Hello, Ada!
PYTHONPATH=python/src python3 -m greetlib.cli Grace   # -> Hello, Grace!
cargo run -p greet-web                 # then: curl 'http://127.0.0.1:8080/greet?name=Ada'
```

## What to copy into a real project

- **Single-language?** Keep one column: delete `crates/`+`apps/` (Python-only) or `python/` (Rust-only). The harness (`AGENTS.md`, `Makefile`, `verify/`, `specs/`, `features/`, `.github/`) is unchanged.
- **Library only?** Drop the front-ends (`apps/`, `python/src/greetlib/cli.py`, `web.py`); keep the library + tests.
- **Web only?** Keep `apps/web/` (or `python/src/greetlib/web.py`) + the harness.

## Verify the verifiers (mutation testing)

`make mutate-rs` runs [`cargo-mutants`](https://mutants.rs/) on the Rust
workspace: it injects small deliberate faults (mutants) and checks `cargo test`
catches each one. A *surviving* mutant means that code is effectively untested —
a finding, not a failure to hide. (Python-side mutation is demonstrated in the
`python-cli` / `python-web` kits.)

```bash
cargo install cargo-mutants    # one-time (needs network)
make mutate-rs
```

## The portability contract

The harness targets **only** the `make` interface (`install`, `check`, `lint`,
`test`, `mutate-rs`, `verify`). Because every kit exposes the same targets, the same
`AGENTS.md`, CI workflow, and verify skill drop into any of them. Swap the
recipe bodies, not the workflow.

See `../README.md` for the vocabulary and `../FILE-MANIFEST.md` for the full
file manifest.
