# Tasks — Shout Greeting

Discrete, executable, each with a demoable outcome. `[P]` = can run in parallel.
Ordered test-first: contracts → tests (red) → implementation (green).

## Phase 1 — Contracts (done)

- [x] **T1** Write `contracts/greet.md` and `data-model.md`.
  - *Demo:* the contract file lists `shout(name)` with input/output examples.

## Phase 2 — Library (test-first)

- [x] **T2** [P] **Rust lib:** add failing `shout` unit tests to `crates/core/src/lib.rs`, confirm red.
  - *Demo:* `cargo test -p greetlib shout` fails (function not found).
- [x] **T3** [P] **Python lib:** add failing `shout` unit tests to `python/tests/test_core.py`, confirm red.
  - *Demo:* `python -m unittest` shows failures for `shout`.
- [x] **T4** Implement `shout` in `crates/core/src/lib.rs` (`greet(name).to_uppercase()`).
  - *Demo:* `cargo test -p greetlib` green.
- [x] **T5** Implement `shout` in `python/src/greetlib/core.py` (`greet(name).upper()`).
  - *Demo:* `python -m unittest` green.

## Phase 3 — CLI

- [x] **T6** **Rust CLI:** add `--shout`/`-s` parsing + integration tests in `tests/cli.rs`.
  - *Demo:* `cargo run -q -p greet-cli -- --shout Ada` → `HELLO, ADA!`.
- [x] **T7** **Python CLI:** add `--shout`/`-s` via argparse + tests in `tests/test_cli.py`.
  - *Demo:* `python -m greetlib.cli --shout Ada` → `HELLO, ADA!`.

## Phase 4 — Web

- [x] **T8** **Rust web:** read `shout` query param in `apps/web/src/main.rs` + test.
  - *Demo:* `curl '.../greet?name=Ada&shout=true'` → `HELLO, ADA!`.
- [x] **T9** **Python web:** add `shout` param to `python/src/greetlib/web.py`.
  - *Demo:* `GET /greet?name=Ada&shout=true` → `{"message": "HELLO, ADA!"}`.

## Phase 5 — Proof & docs

- [x] **T10** Extend `scripts/verify.sh` to drive shout scenarios (Rust + Python CLI).
  - *Demo:* `make verify` prints `HELLO, ADA!` for the shout drive.
- [x] **T11** Update `features/greeting.md` with the shout sub-feature + gotchas.
  - *Demo:* the feature map lists `--shout` and the `?shout=true` web path.
