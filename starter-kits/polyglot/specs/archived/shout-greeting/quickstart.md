# Quickstart — validation scenarios

The minimum set a reviewer runs to confirm the feature works. Each maps to an
acceptance criterion.

| # | Scenario | Command | Expected | AC |
|---|---|---|---|---|
| 1 | Shout a name (Rust) | `cargo run -q -p greet-cli -- --shout Ada` | `HELLO, ADA!` | AC-1 |
| 2 | Shout, no name (Rust) | `cargo run -q -p greet-cli -- --shout` | `HELLO, WORLD!` | AC-2 |
| 3 | Default unchanged (Rust) | `cargo run -q -p greet-cli -- Ada` | `Hello, Ada!` | AC-3 |
| 4 | Short flag (Rust) | `cargo run -q -p greet-cli -- -s Grace` | `HELLO, GRACE!` | AC-1 |
| 5 | Shout a name (Python) | `PYTHONPATH=python/src python3 -m greetlib.cli --shout Ada` | `HELLO, ADA!` | AC-1 |
| 6 | Default unchanged (Python) | `PYTHONPATH=python/src python3 -m greetlib.cli Ada` | `Hello, Ada!` | AC-3 |
| 7 | Web shout (Rust) | `curl 'http://127.0.0.1:8080/greet?name=Ada&shout=true'` | `HELLO, ADA!` | AC-4 |
| 8 | Unknown flag errors | `cargo run -q -p greet-cli -- --bogus` | non-zero exit, stderr usage | error strategy |

The full gate is `make check`; the runtime proof is `make verify` (extended to
drive scenarios 1–3).
