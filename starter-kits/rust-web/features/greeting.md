# Greeting

## Sub-features

- `GET /greet?name=Ada` → `Hello, Ada!`
- `GET /greet` (no name) → `Hello, world!`
- `GET /greet?name=Ada&shout=true` → `HELLO, ADA!`
- `GET /greet/{name}` → `Hello, {name}!` (path route, title case)

## How to get to it (user POV)

- **Query route:** `curl 'http://127.0.0.1:8080/greet?name=Ada'`
- **Path route:** `curl 'http://127.0.0.1:8080/greet/Ada'`
- **Health:** `curl 'http://127.0.0.1:8080/health'` → `ok`

## Driving it with the harness

`./scripts/verify.sh` starts the server, drives `/greet`, `/greet/{name}`,
`/greet?...&shout=true`, and `/health`, capturing responses to `artifacts/`.

## Gotchas

- `shout` is parsed as a boolean query param (`true`/`false`); anything else is false.
- `shout` is NOT supported on the path route (title case only).
- `GET /greet/` (empty segment) → 404.
- The server binds `127.0.0.1:8080`; change via `GREET_HOST`/`GREET_PORT` if you wire config.
