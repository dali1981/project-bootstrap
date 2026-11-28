"""Behavior tests for the CLI front-end."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from greetlib.cli import main


class TestCli(unittest.TestCase):
    def test_prints_greeting_for_name(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["Ada"])
        self.assertEqual(code, 0)
        self.assertEqual(buf.getvalue().strip(), "Hello, Ada!")

    def test_prints_world_when_no_name(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main([])
        self.assertEqual(code, 0)
        self.assertEqual(buf.getvalue().strip(), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
