# 1. Record architecture decisions

Date: 2026-11-18
Status: Accepted

## Context

We need a portable harness for a Rust library + CLI whose workflow is identical
to the other kits.

## Decision

- Keep a **uniform `make` interface** (`install`, `check`, `lint`, `test`, `verify`).
- Keep **one source of truth per behavior** in `src/lib.rs` (`greetlib`); the CLI is thin.
- Stay **stdlib-only** so the whole project builds and runs offline; add crates
  (e.g. `clap`) later with a row in `docs/deps.md`.

## Consequences

- The same `AGENTS.md`, CI workflow, and verify skill drop into any kit.
- Adding a web front-end means a new `[[bin]]` or a framework crate, not new workflow.
