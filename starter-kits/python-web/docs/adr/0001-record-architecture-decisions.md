# 1. Record architecture decisions

Date: 2026-11-18
Status: Accepted

## Context

We need a portable harness for a Python web API whose workflow is identical to
the other kits.

## Decision

- Keep a **uniform `make` interface** (`install`, `check`, `test`, `lint`, `verify`).
- Keep **one source of truth per behavior** in `core.py`; FastAPI routes are thin.
- Keep the **core stdlib-only** so `make check` runs offline; the web layer
  (`app.py`) needs FastAPI.
- Use **FastAPI + Uvicorn** (idiomatic).

## Consequences

- The same `AGENTS.md`, CI workflow, and verify skill drop into any kit.
- Adding endpoints means adding a route + a thin function, not new workflow.
