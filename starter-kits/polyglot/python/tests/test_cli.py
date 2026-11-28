"""Behavior tests for the CLI front-end."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from greetlib.cli import main


def run(argv: list[str]) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = main(argv)
    return code, buf.getvalue().strip()


class TestCli(unittest.TestCase):
    def test_prints_greeting_for_name(self) -> None:
        code, out = run(["Ada"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Hello, Ada!")

    def test_prints_world_when_no_name(self) -> None:
        code, out = run([])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Hello, world!")

    def test_shout_long_flag(self) -> None:
        code, out = run(["--shout", "Ada"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "HELLO, ADA!")

    def test_shout_short_flag(self) -> None:
        code, out = run(["-s", "Grace"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "HELLO, GRACE!")

    def test_shout_without_name(self) -> None:
        code, out = run(["--shout"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "HELLO, WORLD!")


if __name__ == "__main__":
    unittest.main()
