"""Core greeting logic — the single source of truth for greeting behavior."""

from __future__ import annotations


def greet(name: str) -> str:
    """Return a greeting for ``name``.

    Whitespace is trimmed. An empty (or whitespace-only) name yields the
    world greeting. This is the contract; the tests pin it.
    """
    trimmed = name.strip()
    if not trimmed:
        return "Hello, world!"
    return f"Hello, {trimmed}!"


def shout(name: str) -> str:
    """Return :func:`greet`'s output uppercased.

    Same name handling as :func:`greet`; the world fallback applies before
    uppercasing.
    """
    return greet(name).upper()
