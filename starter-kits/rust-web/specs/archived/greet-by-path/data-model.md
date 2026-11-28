# Data model — greet-by-path

No new data structures. The feature adds one route and one thin handler.

## Types

| Name | Shape | Notes |
|---|---|---|
| path param `name` | `String` (Rust `Path<String>`) | required; the `{name}` segment |
| handler | `async fn greet_by_path(Path(name)) -> String` | returns `greet(&name)` |

## Invariants

- The handler returns `greet(name)` — it never re-implements greeting.
- The existing `GET /greet` and `GET /health` routes are unchanged.
