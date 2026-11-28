"""Command-line front-end for greetlib."""

from __future__ import annotations

import argparse

from greetlib.core import greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="greet",
        description="Print a greeting.",
    )
    parser.add_argument(
        "name",
        nargs="?",
        default="",
        help="Name to greet (default: world)",
    )
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
