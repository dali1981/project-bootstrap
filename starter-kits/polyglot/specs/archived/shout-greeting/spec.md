# Spec — Shout Greeting

**Status:** archived
**Feature:** `shout-greeting`
**Surfaces:** Rust CLI, Python CLI, Rust web, Python web

## 1. What & why (no how)

A user wants to *emphasize* a greeting. Today `greet` always returns
title-case (`Hello, Ada!`). This spec adds an opt-in "shout" mode that returns
the same greeting in uppercase (`HELLO, ADA!`), without changing the default
behavior for anyone who doesn't ask for it.

## 2. User stories

- **US-1 (CLI):** As a CLI user, I want `greet --shout Ada` to print `HELLO, ADA!` so I can emphasize a greeting in scripts and demos.
- **US-2 (CLI, default preserved):** As a CLI user, I want `greet Ada` to keep printing `Hello, Ada!` so existing usage is unaffected.
- **US-3 (Web):** As an API caller, I want `GET /greet?name=Ada&shout=true` to return the uppercased greeting so the web surface offers the same behavior.
- **US-4 (Library):** As a library author, I want the shout logic to live in the library (not the front-ends) so the behavior cannot drift between surfaces.

## 3. Acceptance criteria (EARS)

- **AC-1:** WHEN the user passes `--shout` (or `-s`) with a name, THE SYSTEM SHALL print the greeting in uppercase — `HELLO, ADA!`.
- **AC-2:** WHEN the user passes `--shout` with no name, THE SYSTEM SHALL print `HELLO, WORLD!`.
- **AC-3:** WHEN the user does NOT pass `--shout`, THE SYSTEM SHALL print the greeting in title case, byte-identical to today (`Hello, Ada!`).
- **AC-4:** WHEN the web caller passes `shout=true`, THE SYSTEM SHALL return the uppercased greeting; WHEN `shout` is absent or `false`, THE SYSTEM SHALL return the title-case greeting.
- **AC-5:** THE SYSTEM SHALL implement the shout transform in the library (`greetlib`), and the CLI/web SHALL NOT reimplement it.
- **AC-6:** THE SYSTEM SHALL add no new runtime dependencies (stdlib only).

## 4. Constraints

- Behavior is pinned by tests before any refactor (constitution art. 2).
- No new dependencies (constitution art. 5; AC-6).
- The same contract across Rust and Python (constitution art. 7).

## 5. Out of scope

- Locales / Unicode casing rules beyond Rust `to_uppercase` / Python `str.upper`.
- A `--shout` short flag collision with future flags (only `-s` is reserved here).
- Streaming or async behavior.

## 6. Open questions

- `[NEEDS CLARIFICATION: should -s be the short alias, or -S?]` → **Resolved:** `-s` (lowercase), matching the long flag's first letter.

## 7. Error strategy

- An unknown flag (starts with `-`, not `--shout`/`-s`/`--help`) SHALL print a usage error to stderr and exit non-zero. This mirrors `argparse` behavior on the Python side.
- `--help` SHALL print usage and exit 0.
