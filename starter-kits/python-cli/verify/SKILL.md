---
name: verify-python-cli
description: "Drive the greet CLI like a user to prove behavior. Handlers: launch, doctor, drive, evidence, cleanup."
---

# Verify Python CLI

The scripted proof machine. `scripts/verify.sh` implements this contract; run it
before declaring any change done.

## Launch

- `make install` (once). **Ready** = `python -c "import greetlib"` succeeds.

## Doctor

- Read-only: `python scripts/syntax_check.py src` → `syntax ok`. Run whenever anything looks off.

## Drive

- `PYTHONPATH=src python3 -m greetlib.cli Ada` → expect `Hello, Ada!`.
- Cover success / empty-name / whitespace paths from `features/greeting.md`.

## Evidence

- Capture action + resulting state to `artifacts/` (e.g. `cli-greet.txt`).

## Cleanup

- Remove scratch state; evidence survives in `artifacts/`.
