# Greeting

## Sub-features

- Greet a named person: `greet("Ada")` → `Hello, Ada!`
- Trim surrounding whitespace: `greet("  Ada  ")` → `Hello, Ada!`
- Empty / whitespace-only name falls back to world: `greet("")` → `Hello, world!`

## How to get to it (user POV)

- **CLI:** `cargo run -- Ada`
- **Release binary:** `cargo build --release` then `./target/release/greet Ada`

## Driving it with the harness

`./scripts/verify.sh` drives the CLI (asserts `Hello, Ada!`) and captures output
to `artifacts/`.

## Gotchas

- The CLI takes the first positional argument as the name; no flags yet.
