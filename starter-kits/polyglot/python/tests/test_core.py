"""Behavior tests for greetlib.core (stdlib unittest, no deps)."""

from __future__ import annotations

import unittest

from greetlib.core import greet, shout


class TestGreet(unittest.TestCase):
    def test_greets_a_named_person(self) -> None:
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_trims_surrounding_whitespace(self) -> None:
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")

    def test_empty_name_falls_back_to_world(self) -> None:
        self.assertEqual(greet("   "), "Hello, world!")
        self.assertEqual(greet(""), "Hello, world!")


class TestShout(unittest.TestCase):
    def test_uppercases(self) -> None:
        self.assertEqual(shout("Ada"), "HELLO, ADA!")

    def test_trims_before_uppercasing(self) -> None:
        self.assertEqual(shout("  Ada  "), "HELLO, ADA!")

    def test_empty_is_world(self) -> None:
        self.assertEqual(shout(""), "HELLO, WORLD!")
        self.assertEqual(shout("   "), "HELLO, WORLD!")


if __name__ == "__main__":
    unittest.main()
