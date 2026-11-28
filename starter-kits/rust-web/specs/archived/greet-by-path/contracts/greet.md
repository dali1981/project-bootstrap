# Contract — greet HTTP API (after greet-by-path)

## Routes

### `GET /greet?name=<name>&shout=<bool>`  (existing)

Returns the greeting (title case, or uppercase if `shout=true`). `name` optional.

### `GET /greet/{name}`  (new)

Returns the title-case greeting for the path segment.

| Request | Response |
|---|---|
| `GET /greet/Ada` | `Hello, Ada!` |
| `GET /greet/Grace` | `Hello, Grace!` |

- Response is `text/plain` (axum `String` response).
- `shout` is NOT supported on this route (spec §5).

### `GET /health`  (existing)

Returns `ok`.

## Notes

- `/greet` and `/greet/{name}` coexist; the framework picks the most specific match.
- `GET /greet/` (empty segment) → 404.
