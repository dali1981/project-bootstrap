---
name: verify-rust-web
description: "Drive the greet HTTP API like a user to prove behavior. Handlers: launch, doctor, drive, evidence, cleanup."
---

# Verify Rust Web

The scripted proof machine. `scripts/verify.sh` implements this contract; run it
before declaring any change done.

## Launch

- `cargo build`. **Ready** = the "Serving on http://127.0.0.1:8080" line prints (not merely that the port answers).

## Doctor

- Read-only: `cargo build -q` succeeds. Run whenever anything looks off.

## Drive

- `GET /greet?name=Ada` → `Hello, Ada!`
- `GET /greet/Ada` → `Hello, Ada!` (path route)
- `GET /greet?name=Ada&shout=true` → `HELLO, ADA!`
- `GET /health` → `ok`
- Cover success / empty-name / shout / path paths from `features/greeting.md`.

## Evidence

- Capture request + response to `artifacts/` (e.g. `greet.txt`, `greet-path.txt`, `shout.txt`, `health.txt`).

## Cleanup

- Kill only the server this run started (by PID, never by process name). Evidence survives in `artifacts/`.
