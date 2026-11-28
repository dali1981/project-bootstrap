# Greeting

## Sub-features

- Greet a named person: `greet("Ada")` → `Hello, Ada!`
- Trim surrounding whitespace: `greet("  Ada  ")` → `Hello, Ada!`
- Empty / whitespace-only name falls back to world: `greet("")` → `Hello, world!`
- **Shout** (opt-in): `shout("Ada")` → `HELLO, ADA!`; `shout("")` → `HELLO, WORLD!`

## How to get to it (user POV)

- **Rust CLI:** `cargo run -p greet-cli -- Ada` · shout: `cargo run -p greet-cli -- --shout Ada` (or `-s`)
- **Python CLI:** `PYTHONPATH=python/src python3 -m greetlib.cli Ada` · shout: `... --shout Ada`
- **Rust web:** `cargo run -p greet-web` then `http://127.0.0.1:8080/greet?name=Ada` · shout: `...&shout=true`
- **Python web:** `uvicorn greetlib.web:app` then `http://127.0.0.1:8000/greet?name=Ada&shout=true`

## Driving it with the harness

`./scripts/verify.sh` drives the Rust and Python CLIs (asserting both `Hello, Ada!`
and `HELLO, ADA!`) and the Rust web endpoint, capturing output to `artifacts/`.

## Gotchas

- The Rust web server is stdlib-only and single-threaded — fine for a demo, not
  for production. Swap in `axum` for real workloads (see `docs/adr/0001`).
- The Python web requires the `web` extra: `make install-py`.
- Shout uppercases via each language's stdlib (`to_uppercase` / `str.upper`);
  exotic Unicode casing may differ between the two (ASCII is pinned by tests).
