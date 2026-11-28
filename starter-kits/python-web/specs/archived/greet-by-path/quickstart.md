# Quickstart — validation scenarios

The minimum set a reviewer runs to confirm the feature works.

| # | Scenario | Command | Expected | AC |
|---|---|---|---|---|
| 1 | Path route (Python) | `curl 'http://127.0.0.1:8000/greet/Ada'` | `{"message":"Hello, Ada!"}` | AC-1 |
| 2 | Existing query route | `curl 'http://127.0.0.1:8000/greet?name=Ada'` | `{"message":"Hello, Ada!"}` | AC-2 |
| 3 | Health unchanged | `curl 'http://127.0.0.1:8000/health'` | `{"status":"ok"}` | AC-2 |
| 4 | Empty segment 404 | `curl -o /dev/null -w '%{http_code}' 'http://127.0.0.1:8000/greet/'` | `404` | §7 |

The full gate is `make test`; the HTTP proof is `make verify` (extended to drive
scenario 1).
