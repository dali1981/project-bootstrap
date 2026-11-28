"""Core greeting logic — the single source of truth for greeting behavior."""

from __future__ import annotations


def greet(name: str) -> str:
    """Return a greeting for ``name`` (empty/whitespace → world)."""
    trimmed = name.strip()
    if not trimmed:
        return "Hello, world!"
    return f"Hello, {trimmed}!"


def shout(name: str) -> str:
    """Return :func:`greet`'s output uppercased."""
    return greet(name).upper()


def greet_message(name: str, uppercase: bool) -> str:
    """Dispatch on the ``uppercase`` flag. Pure, so it is unit-testable without HTTP."""
    return shout(name) if uppercase else greet(name)
