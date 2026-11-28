# Dependency Log

Every dependency gets a row: what it replaces and why the builtin wasn't enough.
No new dependency without an entry here.

| Dependency | Where | Replaces | Why the builtin wasn't enough |
|---|---|---|---|
| (none yet — Rust side is stdlib-only) | crates/, apps/ | — | — |
| fastapi | python (web extra) | stdlib `http.server` | ergonomic routing + validation for a real API |
| uvicorn | python (web extra) | — | ASGI server for FastAPI |
| pytest, ruff, mypy | python (dev extra) | stdlib unittest / compileall | richer fixtures, lint, and type-checking |
