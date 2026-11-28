# Rust CLI Starter (library + CLI)

A lean, portable harness for a Rust project that is a **library plus a CLI**.
The workflow (commands, gates, verification, spec process) is identical to the
other kits — only the recipe bodies under `make` differ.

```
rust-cli/
├── src/
│   ├── lib.rs          the greetlib library (single source of truth)
│   └── main.rs         thin CLI front-end (`greet` binary)
├── tests/cli.rs        integration tests that drive the real binary
├── specs/              status-driven work items (see specs/README.md)
├── features/           feature map (user-POV, how to drive)
├── verify/             verification harness contract
├── scripts/verify.sh   the proof machine
├── evals/              project-local eval set
├── artifacts/          evidence output (gitignored)
├── AGENTS.md           the control plane agents read
└── Makefile            the uniform interface
```

## Quick start

```bash
make check       # fmt + clippy + tests   (offline-capable, stdlib only)
make verify      # doctor + drive + evidence
make mutate      # mutation testing (verify the verifiers, needs cargo-mutants)
```

Run the CLI:

```bash
cargo run -- Ada          # -> Hello, Ada!
cargo run --              # -> Hello, world!
```

## Verify the verifiers (mutation testing)

`make mutate` runs [`cargo-mutants`](https://mutants.rs/): it injects small
deliberate faults (mutants) into the source and checks `cargo test` catches each
one. A *surviving* mutant means that code is effectively untested — a finding,
not a failure to hide.

```bash
cargo install cargo-mutants    # one-time (needs network)
make mutate                    # run mutants, then inspect mutants.out/
```

## The portability contract

The harness targets **only** the `make` interface (`install`, `check`, `lint`,
`test`, `verify`). Because every kit exposes the same targets, the same
`AGENTS.md`, CI workflow, and verify skill drop into any of them.

See `../README.md` for the vocabulary and `../FILE-MANIFEST.md` for the full manifest.
