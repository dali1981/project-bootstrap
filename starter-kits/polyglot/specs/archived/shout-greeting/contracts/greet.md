# Contract — greetlib greeting API

The library is the single source of truth. Front-ends depend on this contract.

## Functions

### `greet(name) -> string`

Returns a title-case greeting. Empty/whitespace-only name → world greeting.

| Input | Output |
|---|---|
| `"Ada"` | `"Hello, Ada!"` |
| `"  Ada  "` | `"Hello, Ada!"` |
| `""` / `"   "` | `"Hello, world!"` |

### `shout(name) -> string`  *(new)*

Returns `greet(name)` uppercased. Same name handling as `greet`.

| Input | Output |
|---|---|
| `"Ada"` | `"HELLO, ADA!"` |
| `"  Ada  "` | `"HELLO, ADA!"` |
| `""` / `"   "` | `"HELLO, WORLD!"` |

## CLI contract

```
greet [--shout|-s] [NAME]
```

- `--shout`/`-s`: uppercase the greeting.
- `NAME`: optional; default world.
- Unknown `-`-prefixed flag → usage error to stderr, non-zero exit.
- `--help` → usage to stdout, exit 0.

## Web contract

```
GET /greet?name=<name>&shout=<true|false>
```

- `200` with the greeting string (text/plain for Rust stdlib server; JSON `{"message": ...}` for FastAPI).
- `shout` defaults to false.
