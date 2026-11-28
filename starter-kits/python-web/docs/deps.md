# Dependency Log

Every dependency gets a row: what it replaces and why the builtin wasn't enough.

| Dependency | Where | Replaces | Why the builtin wasn't enough |
|---|---|---|---|
| (runtime core: none — stdlib only) | core.py | — | the library is usable without the web layer |
| fastapi | app.py, web extra | stdlib `http.server` | ergonomic routing, validation, and OpenAPI |
| uvicorn | run, web extra | — | ASGI server for FastAPI |
| pytest, httpx | dev extra | stdlib unittest | fixtures + a real TestClient for HTTP tests |
| ruff, mypy | dev extra | — | fast lint + static type-checking |
