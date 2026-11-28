# Spec — Greet by Path

**Status:** archived
**Feature:** `greet-by-path`
**Surface:** Rust web API (Axum)

## 1. What & why (no how)

The API currently exposes `GET /greet?name=<name>` (query parameter). Callers who
build RESTful URLs want the name in the path: `GET /greet/Ada`. This spec adds a
path-parameter route that returns the same greeting, without changing the
existing query route.

## 2. User stories

- **US-1:** As an API caller, I want `GET /greet/Ada` to return `Hello, Ada!` so I can build RESTful URLs.
- **US-2:** As an API caller, I want the existing `GET /greet?name=Ada` to keep working so current clients are unaffected.
- **US-3:** As a library author, I want the path route to reuse `greet` (not reimplement it) so behavior cannot drift.

## 3. Acceptance criteria (EARS)

- **AC-1:** WHEN the caller requests `GET /greet/{name}`, THE SYSTEM SHALL return the title-case greeting for that name — `Hello, Ada!`.
- **AC-2:** WHEN the caller requests `GET /greet?name=Ada` (existing route), THE SYSTEM SHALL return `Hello, Ada!` unchanged.
- **AC-3:** THE SYSTEM SHALL implement the path route by reusing the library `greet` function; the handler SHALL NOT reimplement greeting logic.
- **AC-4:** THE SYSTEM SHALL add no new runtime dependencies.

## 4. Constraints

- Behavior is pinned by tests before any refactor (constitution art. 2).
- No new dependencies (constitution art. 5; AC-4).
- The existing query route and `/health` are unchanged (AC-2).

## 5. Out of scope

- `shout` on the path route (shout stays a query-param feature on `/greet`).
- URL-decoding edge cases (names with `/`, spaces) — handled by the framework's path decoding.
- Trailing-slash normalization (`/greet/` → 404, framework default).

## 6. Open questions

- `[NEEDS CLARIFICATION: should /greet/{name} also accept ?shout=true?]` → **Resolved:** no. Shout is a query concern on `/greet`; the path route is title-case only (keeps the contract small).

## 7. Error strategy

- A missing name (`GET /greet/`) SHALL return 404 (no path segment to bind) — the framework's default.
- An unknown route SHALL return 404 (framework default).
