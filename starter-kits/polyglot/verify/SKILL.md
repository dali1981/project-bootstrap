---
name: verify-polyglot
description: "Drive the greet app like a user to prove behavior. Surfaces: Rust CLI, Python CLI, Rust web, Python web. Handlers: launch, doctor, drive, evidence, cleanup."
---

# Verify Polyglot

The scripted proof machine. `scripts/verify.sh` implements this contract; run it
before declaring any change done.

## Launch

- `cargo build -p greet-cli -p greet-web` (Rust), `pip install -e "python/[dev,web]"` (Python).
- **Ready** = build succeeds and the binary exists. A port answering is *not* readiness for the web server; wait for the "Serving on" line.

## Doctor

- Read-only: `cargo build` succeeds and `target/debug/greet-cli` exists. Run whenever anything looks off.

## Drive

- **CLI:** `cargo run -q -p greet-cli -- Ada` → expect `Hello, Ada!`.
- **Web (Rust):** start `./target/debug/greet-web`, then `curl 'http://127.0.0.1:8080/greet?name=Grace'` → expect `Hello, Grace!`.
- Cover success / empty-name / whitespace paths from `features/greeting.md`.

## Evidence

- Capture action + resulting state to `artifacts/` (e.g. `cli-greet.txt`, `web-greet.txt`).
- Verify side effects (none here beyond stdout/HTTP body).

## Cleanup

- Kill only the server this run started (by PID, never by process name). Evidence survives in `artifacts/`.
