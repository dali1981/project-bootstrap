"""Behavior tests for greetapi.core (stdlib unittest, no deps)."""

from __future__ import annotations

import unittest

from greetapi.core import greet, greet_message, shout


class TestGreet(unittest.TestCase):
    def test_named(self) -> None:
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_empty_is_world(self) -> None:
        self.assertEqual(greet(""), "Hello, world!")


class TestShout(unittest.TestCase):
    def test_uppercases(self) -> None:
        self.assertEqual(shout("Ada"), "HELLO, ADA!")


class TestGreetMessage(unittest.TestCase):
    def test_default_is_title_case(self) -> None:
        self.assertEqual(greet_message("Ada", False), "Hello, Ada!")

    def test_uppercase_flag(self) -> None:
        self.assertEqual(greet_message("Ada", True), "HELLO, ADA!")

    def test_uppercase_empty_is_world(self) -> None:
        self.assertEqual(greet_message("", True), "HELLO, WORLD!")


if __name__ == "__main__":
    unittest.main()
