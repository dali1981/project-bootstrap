# Research — cross-requirement analysis

Conducted between specify and plan (phase gate). Goal: surface contradictions,
vague quantities, and missing edge cases before design.

## Findings

1. **Path vs query param.** Path params are *required* and RESTful; query params
   are *optional*. The existing `/greet?name=` allows an empty name (→ world).
   A path route `/greet/{name}` cannot express "no name" (the segment is
   mandatory). **Decision:** keep both routes — path for a required name, query
   for the optional/world case. They coexist; no conflict.
2. **Route conflict in FastAPI/Starlette.** `/greet` and `/greet/{name}` are
   distinct routes; Starlette matches the more specific one. **Decision:** safe
   to add; covered by a test that both still resolve.
3. **Empty path segment.** `GET /greet/` has no `{name}` segment → 404. This is
   the framework default and is acceptable (documented in spec §7). We do NOT add
   a `/greet/` route that returns world — that would blur the path/query split.
4. **Reuse, not fork.** The route function must call `core.greet(name)` (AC-3).
   No greeting logic in the route.
5. **Type coercion.** FastAPI coerces the path param to `str` (the annotation).
   No validation needed beyond the framework's.

## No contradictions found

AC-2 (existing route unchanged) and AC-1 (new route) are independent routes, so
there is no conflict.
