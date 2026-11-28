# Plan — Greet by Path (Python / FastAPI)

**Status:** archived
**Derives from:** `spec.md` + `research.md` + `contracts/greet.md`

## 1. Approach

Add a `GET /greet/{name}` route whose function reuses `core.greet`. The existing
`/greet` and `/health` routes are untouched.

## 2. Tech choices (with rationale)

| Choice | Rationale |
|---|---|
| FastAPI `@app.get("/greet/{name}")` | Idiomatic; Starlette path param. |
| `name: str` path param | FastAPI coerces the segment to `str`. |
| Function returns `core.greet(name)` | Reuse, not fork (AC-3); route stays thin. |
| No `shout` on this route | Keeps the contract small (spec §5); shout stays on `/greet`. |

## 3. API contract

See `contracts/greet.md`. New route: `GET /greet/{name}` → `{"message": "Hello, {name}!"}`.

## 4. Test scenarios (authored before implementation)

| Scenario | Level | Expected |
|---|---|---|
| `GET /greet/Ada` | HTTP (TestClient) | `{"message": "Hello, Ada!"}` |
| `GET /greet?name=Ada` | HTTP | `{"message": "Hello, Ada!"}` (unchanged) |
| `GET /health` | HTTP | `{"status": "ok"}` (unchanged) |

## 5. Test-first creation order

1. **Contracts** — `contracts/greet.md` (done).
2. **HTTP test (red)** — add a `greet_by_path` case to `tests/test_app.py`; confirm it fails (404).
3. **Implementation (green)** — add the route in `src/greetapi/app.py`; test passes.

## 6. Phase -1 gates

- **Simplicity gate:** one route + one thin function; no new types. PASS.
- **Anti-abstraction gate:** no new layer; function calls `core.greet`. PASS.
- **Integration-first gate:** path and query routes share `core.greet`; no fork. PASS.

## 7. Rollout

Single commit: `feat(api): add GET /greet/{name}` (test + impl + feature map).
Ends in a state `make test` can prove.
