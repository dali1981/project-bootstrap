# Plan — Greet by Path (Rust / Axum)

**Status:** archived
**Derives from:** `spec.md` + `research.md` + `contracts/greet.md`

## 1. Approach

Add a `GET /greet/:name` route (axum 0.7 syntax) whose handler reuses
`greetlib::greet`. The existing `/greet` and `/health` routes are untouched.

## 2. Tech choices (with rationale)

| Choice | Rationale |
|---|---|
| axum 0.7 `/:name` route syntax | The kit pins axum 0.7 (matchit 0.7); `/{name}` is 0.8+ (research §5). |
| `Path<String>` extractor | Idiomatic axum; decodes the segment. |
| Handler returns `greet(&name)` | Reuse, not fork (AC-3); handler stays thin. |
| No `shout` on this route | Keeps the contract small (spec §5); shout stays on `/greet`. |

## 3. API contract

See `contracts/greet.md`. New route: `GET /greet/{name}` → `Hello, {name}!`.

## 4. Test scenarios (authored before implementation)

| Scenario | Level | Expected |
|---|---|---|
| `GET /greet/Ada` | HTTP (tower oneshot) | `Hello, Ada!` |
| `GET /greet?name=Ada` | HTTP | `Hello, Ada!` (unchanged) |
| `GET /health` | HTTP | `ok` (unchanged) |

## 5. Test-first creation order

1. **Contracts** — `contracts/greet.md` (done).
2. **HTTP test (red)** — add a `greet_by_path` case to `tests/api.rs`; confirm it fails (404).
3. **Implementation (green)** — add the route + handler in `src/lib.rs`; test passes.

## 6. Phase -1 gates

- **Simplicity gate:** one route + one thin handler; no new types. PASS.
- **Anti-abstraction gate:** no new layer; handler calls `greet`. PASS.
- **Integration-first gate:** path and query routes share `greet`; no fork. PASS.

## 7. Rollout

Single commit: `feat(api): add GET /greet/{name}` (test + impl + feature map).
Ends in a state `make check` can prove.
