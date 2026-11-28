# Quickstart — validation scenarios

The minimum set a reviewer runs to confirm the feature works.

| # | Scenario | Command | Expected | AC |
|---|---|---|---|---|
| 1 | Path route (Rust) | `curl 'http://127.0.0.1:8080/greet/Ada'` | `Hello, Ada!` | AC-1 |
| 2 | Existing query route | `curl 'http://127.0.0.1:8080/greet?name=Ada'` | `Hello, Ada!` | AC-2 |
| 3 | Health unchanged | `curl 'http://127.0.0.1:8080/health'` | `ok` | AC-2 |
| 4 | Empty segment 404 | `curl -o /dev/null -w '%{http_code}' 'http://127.0.0.1:8080/greet/'` | `404` | §7 |

The full gate is `make check`; the HTTP proof is `make verify` (extended to drive
scenario 1).
