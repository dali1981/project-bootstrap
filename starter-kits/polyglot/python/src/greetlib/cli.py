"""Command-line front-end for greetlib."""

from __future__ import annotations

import argparse

from greetlib.core import greet, shout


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
    parser.add_argument(
        "--shout",
        "-s",
        action="store_true",
        help="Uppercase the greeting",
    )
    args = parser.parse_args(argv)
    print(shout(args.name) if args.shout else greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
