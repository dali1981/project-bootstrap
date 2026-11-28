# Greeting

## Sub-features

- Greet a named person: `greet("Ada")` → `Hello, Ada!`
- Trim surrounding whitespace: `greet("  Ada  ")` → `Hello, Ada!`
- Empty / whitespace-only name falls back to world: `greet("")` → `Hello, world!`

## How to get to it (user POV)

- **CLI:** `PYTHONPATH=src python3 -m greetlib.cli Ada`
- After `make install`: `greet Ada`

## Driving it with the harness

`./scripts/verify.sh` drives the CLI (asserts `Hello, Ada!`) and captures output
to `artifacts/`.

## Gotchas

- Run from the repo root with `PYTHONPATH=src`, or `make install` first for the
  `greet` console script.
