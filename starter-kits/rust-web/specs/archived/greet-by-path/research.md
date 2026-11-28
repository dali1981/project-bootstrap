# Research — cross-requirement analysis

Conducted between specify and plan (phase gate). Goal: surface contradictions,
vague quantities, and missing edge cases before design.

## Findings

1. **Path vs query param.** Path params are *required* and RESTful; query params
   are *optional*. The existing `/greet?name=` allows an empty name (→ world).
   A path route `/greet/{name}` cannot express "no name" (the segment is
   mandatory). **Decision:** keep both routes — path for a required name, query
   for the optional/world case. They coexist; no conflict.
2. **Route conflict in axum 0.7.** `/greet` and `/greet/:name` are distinct
   matchit routes; axum 0.7 matches the more specific one. **Decision:** safe to
   add; covered by a test that both still resolve.
3. **Empty path segment.** `GET /greet/` has no `:name` segment → 404. This is
   the framework default and is acceptable (documented in spec §7). We do NOT add
   a `/greet/` route that returns world — that would blur the path/query split.
4. **Reuse, not fork.** The handler must call `greet(&name)` from the library
   (AC-3). No greeting logic in the handler.
5. **axum 0.7 path syntax.** axum 0.7 uses `/:name` (matchit 0.7), not the
   `/{name}` of axum 0.8. **Decision:** use `/:name`; note the version in the plan.

## No contradictions found

AC-2 (existing route unchanged) and AC-1 (new route) are independent routes, so
there is no conflict.
