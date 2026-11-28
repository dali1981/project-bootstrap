# Data model — shout-greeting

No new persisted data. The feature adds one pure function and one boolean flag.

## Types

| Name | Shape | Notes |
|---|---|---|
| `shout` (Rust) | `fn shout(name: &str) -> String` | `greet(name).to_uppercase()` |
| `shout` (Python) | `def shout(name: str) -> str` | `greet(name).upper()` |
| CLI flag | `--shout` / `-s` (boolean) | opt-in; default false |
| Web param | `shout` (query, `"true"`/`"false"`) | default false |

## Invariants

- `shout(name)` is `greet(name)` uppercased — it never re-implements greeting.
- `shout("")` == `"HELLO, WORLD!"` (world fallback applies before uppercasing).
- Default behavior (`greet`) is unchanged.
