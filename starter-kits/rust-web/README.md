# Rust Web Starter (Axum)

A lean, portable harness for a Rust **web API** (Axum + Tokio). The workflow
(command surface, gates, verification, spec process) is identical to the other
kits — only the recipe bodies under `make` differ.

```
rust-web/
├── src/
│   ├── lib.rs          greeting logic + the Axum router (`app()`)
│   └── main.rs         thin binary: bind the router to a socket
├── tests/api.rs        HTTP-level tests (tower oneshot)
├── specs/              status-driven work items (see specs/README.md)
├── features/           feature map (user-POV, how to drive)
├── verify/             verification harness contract
├── scripts/verify.sh   the proof machine (drive the HTTP API)
├── evals/              project-local eval set
├── artifacts/          evidence output (gitignored)
├── AGENTS.md           the control plane agents read
└── Makefile            the uniform interface
```

## Quick start

```bash
make install     # cargo fetch (needs network for axum/tokio)
make check       # fmt + clippy + tests
make run         # serve on http://127.0.0.1:8080
make verify      # drive the HTTP API, capture evidence
make mutate      # mutation testing (verify the verifiers, needs cargo-mutants)
```

Try the API:

```bash
curl 'http://127.0.0.1:8080/greet?name=Ada'            # -> Hello, Ada!
curl 'http://127.0.0.1:8080/greet/Ada'                 # -> Hello, Ada!
curl 'http://127.0.0.1:8080/greet?name=Ada&shout=true'  # -> HELLO, ADA!
curl 'http://127.0.0.1:8080/health'                     # -> ok
```

## Endpoints

| Method | Path | Query | Response |
|---|---|---|---|
| GET | `/greet` | `name` (optional), `shout` (optional bool) | greeting string (text/plain) |
| GET | `/greet/{name}` | — | `Hello, {name}!` (text/plain) |
| GET | `/health` | — | `ok` |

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
`test`, `mutate`, `verify`). Because every kit exposes the same targets, the same
`AGENTS.md`, CI workflow, and verify skill drop into any of them.

> **Offline note:** the Rust side needs a one-time `make install` (network) to
> fetch `axum`/`tokio`. For a no-network stdlib web server, see the `polyglot`
> kit's `apps/web/`.

See `../README.md` for the vocabulary and `../FILE-MANIFEST.md` for the full manifest.
