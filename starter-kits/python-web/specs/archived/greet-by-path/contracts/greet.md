# Contract — greet HTTP API (after greet-by-path)

## Routes

### `GET /greet?name=<name>&shout=<bool>`  (existing)

Returns `{"message": "..."}` (title case, or uppercase if `shout=true`). `name` optional.

### `GET /greet/{name}`  (new)

Returns the title-case greeting for the path segment.

| Request | Response |
|---|---|
| `GET /greet/Ada` | `{"message": "Hello, Ada!"}` |
| `GET /greet/Grace` | `{"message": "Hello, Grace!"}` |

- Response is JSON (FastAPI `dict` return).
- `shout` is NOT supported on this route (spec §5).

### `GET /health`  (existing)

Returns `{"status": "ok"}`.

## Notes

- `/greet` and `/greet/{name}` coexist; the framework picks the most specific match.
- `GET /greet/` (empty segment) → 404.
