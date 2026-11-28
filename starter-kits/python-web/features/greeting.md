# Greeting

## Sub-features

- `GET /greet?name=Ada` → `{"message": "Hello, Ada!"}`
- `GET /greet` (no name) → `{"message": "Hello, world!"}`
- `GET /greet?name=Ada&shout=true` → `{"message": "HELLO, ADA!"}`
- `GET /greet/{name}` → `{"message": "Hello, {name}!"}` (path route, title case)

## How to get to it (user POV)

- **Query route:** `curl 'http://127.0.0.1:8000/greet?name=Ada'`
- **Path route:** `curl 'http://127.0.0.1:8000/greet/Ada'`
- **Health:** `curl 'http://127.0.0.1:8000/health'` → `{"status": "ok"}`

## Driving it with the harness

`./scripts/verify.sh` starts Uvicorn, drives `/greet`, `/greet/{name}`,
`/greet?...&shout=true`, and `/health`, capturing responses to `artifacts/`.

## Gotchas

- `shout` is a bool query param; FastAPI parses `true`/`false`/`1`/`0`.
- `shout` is NOT supported on the path route (title case only).
- `GET /greet/` (empty segment) → 404.
- The server binds `127.0.0.1:8000`; change via `GREET_HOST`/`GREET_PORT` if you wire config.
