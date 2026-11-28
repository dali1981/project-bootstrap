# 1. Record architecture decisions

Date: 2026-11-18
Status: Accepted

## Context

We need a portable harness that spans Python and Rust and exposes a library, a
CLI, and a web app, without the workflow changing between them.

## Decision

- Keep a **uniform `make` interface** (`install`, `check`, `lint`, `test`,
  `verify`) as the only contract the harness targets.
- Keep **one source of truth per behavior** in the library; front-ends are thin.
- Make the **Rust side stdlib-only** so the whole workspace builds and runs
  offline; the web demo is a minimal `std::net` server.

## Consequences

- The same `AGENTS.md`, CI workflow, and verify skill drop into any kit.
- For production Rust web, swap the stdlib server for `axum` (add a row in
  `docs/deps.md`); the handler shape and `greetlib::greet` call stay the same.
- Adding a language means adding recipe bodies under `make`, not new workflow.
