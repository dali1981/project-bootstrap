# Data model — greet-by-path

No new data structures. The feature adds one route and one thin function.

## Types

| Name | Shape | Notes |
|---|---|---|
| path param `name` | `str` (FastAPI path param) | required; the `{name}` segment |
| route function | `def greet_by_path(name: str) -> dict[str, str]` | returns `{"message": core.greet(name)}` |

## Invariants

- The route returns `core.greet(name)` — it never re-implements greeting.
- The existing `GET /greet` and `GET /health` routes are unchanged.
