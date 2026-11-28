# Tasks — Greet by Path (Rust / Axum)

Discrete, executable, each with a demoable outcome. Test-first.

## Phase 1 — Contracts (done)

- [x] **T1** Write `contracts/greet.md`, `data-model.md`, `quickstart.md`.
  - *Demo:* the contract lists `GET /greet/{name}` with examples.

## Phase 2 — Test (red)

- [x] **T2** Add a `greet_by_path` HTTP test to `tests/api.rs`; confirm it fails (404).
  - *Demo:* `cargo test greet_by_path` fails before the route exists.

## Phase 3 — Implementation (green)

- [x] **T3** Add `greet_by_path` handler + `GET /greet/:name` route in `src/lib.rs`.
  - *Demo:* `cargo test` green; `GET /greet/Ada` → `Hello, Ada!`.

## Phase 4 — Proof & docs

- [x] **T4** Extend `scripts/verify.sh` to drive `GET /greet/Ada`.
  - *Demo:* `make verify` prints `Hello, Ada!` for the path route.
- [x] **T5** Update `features/greeting.md` with the path route.
  - *Demo:* the feature map lists `GET /greet/{name}`.
