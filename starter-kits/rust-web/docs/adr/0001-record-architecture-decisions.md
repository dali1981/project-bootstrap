# 1. Record architecture decisions

Date: 2026-11-18
Status: Accepted

## Context

We need a portable harness for a Rust web API whose workflow is identical to the
other kits.

## Decision

- Keep a **uniform `make` interface** (`install`, `check`, `lint`, `test`, `verify`).
- Keep **one source of truth per behavior** in `src/lib.rs`; handlers are thin.
- Keep the **router construction in `app()`** so `main` and the tests share it.
- Use **Axum + Tokio** (idiomatic); for a no-network stdlib server, see the
  `polyglot` kit's `apps/web/`.

## Consequences

- The same `AGENTS.md`, CI workflow, and verify skill drop into any kit.
- Adding endpoints means adding a route + a thin handler, not new workflow.
