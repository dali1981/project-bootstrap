# Python Web Starter (FastAPI)

A lean, portable harness for a Python **web API** (FastAPI + Uvicorn). The
workflow (command surface, gates, verification, spec process) is identical to the
other kits — only the recipe bodies under `make` differ.

```
python-web/
├── src/greetapi/
│   ├── core.py         greeting logic (single source of truth)
│   └── app.py          thin FastAPI layer over core
├── tests/
│   ├── test_core.py    stdlib unit tests (offline)
│   └── test_app.py     HTTP tests via TestClient (needs make install)
├── specs/              status-driven work items (see specs/README.md)
├── features/           feature map (user-POV, how to drive)
├── verify/             verification harness contract
├── scripts/            verify.sh + syntax_check.py
├── evals/              project-local eval set
├── artifacts/          evidence output (gitignored)
├── AGENTS.md           the control plane agents read
└── Makefile            the uniform interface
```

## Quick start

```bash
make install     # fastapi, uvicorn, pytest, httpx, ruff, mypy
make check       # syntax + core unit tests   (offline-capable)
make test        # full suite incl. HTTP tests
make run         # serve on http://127.0.0.1:8000
make verify      # drive the HTTP API, capture evidence
make mutate      # mutation testing (verify the verifiers, needs make install)
```

Try the API:

```bash
curl 'http://127.0.0.1:8000/greet?name=Ada'            # -> {"message":"Hello, Ada!"}
curl 'http://127.0.0.1:8000/greet?name=Ada&shout=true'  # -> {"message":"HELLO, ADA!"}
curl 'http://127.0.0.1:8000/health'                     # -> {"status":"ok"}
```

## Endpoints

| Method | Path | Query | Response |
|---|---|---|---|
| GET | `/greet` | `name` (optional), `shout` (optional bool) | `{"message": "..."}` |
| GET | `/greet/{name}` | — | `{"message": "Hello, {name}!"}` |
| GET | `/health` | — | `{"status": "ok"}` |

## Verify the verifiers (mutation testing)

`make mutate` runs [mutmut](https://mutmut.readthedocs.io/): it injects small
deliberate faults (mutants) into `src/` and checks the test suite catches each
one. A *surviving* mutant means that code is effectively untested — a finding,
not a failure to hide.

```bash
make install     # one-time (installs mutmut)
make mutate      # run mutants, then print results
```

## The portability contract

The harness targets **only** the `make` interface (`install`, `check`, `test`,
`lint`, `mutate`, `verify`). Because every kit exposes the same targets, the same
`AGENTS.md`, CI workflow, and verify skill drop into any of them.

> **Offline note:** `make check` (syntax + core) runs on the stdlib alone.
> `make test`, `make lint`, and `make run` need a one-time `make install`
> (network) for FastAPI and friends.

See `../README.md` for the vocabulary and `../FILE-MANIFEST.md` for the full manifest.
