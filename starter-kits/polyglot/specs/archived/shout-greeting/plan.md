# Plan — Shout Greeting

**Status:** archived
**Derives from:** `spec.md` + `research.md` + `contracts/greet.md`

## 1. Approach

Add a pure `shout(name)` function to the library in each language, composed from
the existing `greet(name)`. Add an opt-in `--shout`/`-s` flag to each CLI and a
`shout=true` query param to each web surface. No existing signature changes, so
default behavior is preserved by construction (AC-3).

## 2. Tech choices (with rationale)

| Choice | Rationale |
|---|---|
| New `shout` function, not a `greet` parameter | Keeps `greet` callers untouched; no Rust builder needed; AC-3 trivially holds (research §1). |
| Manual arg parse in Rust (no clap) | AC-6 (no new deps); the parse is ~10 lines (research §3). |
| `argparse` in Python | stdlib; gives `--help`, `-s` alias, and error behavior for free. |
| Web `shout` = literal `"true"` | Least-surprise mapping, no schema lib (research §4). |
| Uppercasing via stdlib (`to_uppercase` / `str.upper`) | AC-6; ASCII contract pinned by tests (research §2). |

## 3. API contracts

See `contracts/greet.md`. Summary:

- Rust: `pub fn shout(name: &str) -> String`
- Python: `def shout(name: str) -> str`
- CLI: `--shout` / `-s` boolean flag
- Web: `?shout=true|false`

## 4. Test scenarios (authored before implementation)

| Scenario | Level | Expected |
|---|---|---|
| `shout("Ada")` | unit (Rust + Python) | `HELLO, ADA!` |
| `shout("  Ada  ")` | unit | `HELLO, ADA!` |
| `shout("")` | unit | `HELLO, WORLD!` |
| CLI `--shout Ada` | integration | `HELLO, ADA!` |
| CLI `--shout` (no name) | integration | `HELLO, WORLD!` |
| CLI `Ada` (no flag) | integration | `Hello, Ada!` (unchanged) |
| CLI `-s Grace` | integration | `HELLO, GRACE!` |
| CLI `--bogus` | integration | non-zero exit, stderr |
| Web `?name=Ada&shout=true` | e2e | `HELLO, ADA!` |

## 5. Test-first creation order

1. **Contracts** — `contracts/greet.md` (done).
2. **Unit tests (red)** — add `shout` tests to `crates/core/src/lib.rs` and `python/tests/test_core.py`; confirm they FAIL (function missing).
3. **Implementation (green)** — add `shout` to both libraries; tests pass.
4. **CLI tests (red → green)** — add `--shout` cases; implement flag parsing.
5. **E2E** — extend `scripts/verify.sh` to drive the shout scenarios.

## 6. Phase -1 gates (from the plan template)

- **Simplicity gate:** one new function per language; no new types. PASS.
- **Anti-abstraction gate:** no new abstraction layer; `shout` composes `greet`. PASS.
- **Integration-first gate:** CLI and web both call the library function; no fork. PASS.

## 7. Rollout

Single PR series, one verifiable unit per commit:

1. `feat(core): add shout() to Rust + Python libs` (tests + impl, both languages)
2. `feat(cli): add --shout/-s flag` (Rust + Python)
3. `test(verify): drive shout scenarios`
4. `docs(features): map shout behavior`

Each commit ends in a state `make check` can prove.
