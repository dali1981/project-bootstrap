---
name: verify-python-web
description: "Drive the greet HTTP API like a user to prove behavior. Handlers: launch, doctor, drive, evidence, cleanup."
---

# Verify Python Web

The scripted proof machine. `scripts/verify.sh` implements this contract; run it
before declaring any change done.

## Launch

- `make install` (once), then `make run` (Uvicorn). **Ready** = the "Uvicorn running on" line prints (not merely that the port answers).

## Doctor

- Read-only: `python scripts/syntax_check.py src` → `syntax ok`. Run whenever anything looks off.

## Drive

- `GET /greet?name=Ada` → `{"message": "Hello, Ada!"}`
- `GET /greet/Ada` → `{"message": "Hello, Ada!"}` (path route)
- `GET /greet?name=Ada&shout=true` → `{"message": "HELLO, ADA!"}`
- `GET /health` → `{"status": "ok"}`
- Cover success / empty-name / shout / path paths from `features/greeting.md`.

## Evidence

- Capture request + response to `artifacts/` (e.g. `greet.json`, `greet-path.json`, `shout.json`, `health.json`).

## Cleanup

- Kill only the server this run started (by PID, never by process name). Evidence survives in `artifacts/`.
