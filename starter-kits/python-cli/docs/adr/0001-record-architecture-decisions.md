# 1. Record architecture decisions

Date: 2026-11-18
Status: Accepted

## Context

We need a portable harness for a Python library + CLI whose workflow is
identical to the other kits.

## Decision

- Keep a **uniform `make` interface** (`install`, `check`, `lint`, `test`, `verify`).
- Keep **one source of truth per behavior** in `greetlib/core.py`; the CLI is thin.
- Use a **write-free AST syntax check** (`scripts/syntax_check.py`) instead of
  `compileall`, so the gate works in read-only / cache-restricted sandboxes.

## Consequences

- The same `AGENTS.md`, CI workflow, and verify skill drop into any kit.
- Adding a web front-end means adding a `web` extra + a thin module, not new workflow.
