"""Behavior tests for greetlib.core.greet (stdlib unittest, no deps)."""

from __future__ import annotations

import unittest

from greetlib.core import greet


class TestGreet(unittest.TestCase):
    def test_greets_a_named_person(self) -> None:
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_trims_surrounding_whitespace(self) -> None:
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")

    def test_empty_name_falls_back_to_world(self) -> None:
        self.assertEqual(greet("   "), "Hello, world!")
        self.assertEqual(greet(""), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
