---
name: verify-rust-cli
description: "Drive the greet CLI like a user to prove behavior. Handlers: launch, doctor, drive, evidence, cleanup."
---

# Verify Rust CLI

The scripted proof machine. `scripts/verify.sh` implements this contract; run it
before declaring any change done.

## Launch

- `cargo build`. **Ready** = build succeeds and `target/debug/greet` exists.

## Doctor

- Read-only: `cargo build -q` succeeds. Run whenever anything looks off.

## Drive

- `cargo run -q -- Ada` → expect `Hello, Ada!`.
- Cover success / empty-name / whitespace paths from `features/greeting.md`.

## Evidence

- Capture action + resulting state to `artifacts/` (e.g. `cli-greet.txt`).

## Cleanup

- Remove scratch state; evidence survives in `artifacts/`.
