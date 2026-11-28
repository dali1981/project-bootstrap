#!/usr/bin/env python3
"""Fast, write-free syntax check: parse every .py file under the given roots.

Unlike `compileall`, this writes no bytecode, so it works in read-only or
cache-restricted environments (CI sandboxes, containers).
"""

from __future__ import annotations

import ast
import pathlib
import sys


def main(roots: list[str]) -> int:
    failed = 0
    for root in roots:
        for path in sorted(pathlib.Path(root).rglob("*.py")):
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            except SyntaxError as exc:
                print(f"SyntaxError in {path}: {exc}", file=sys.stderr)
                failed += 1
    if failed:
        print(f"{failed} file(s) failed to parse", file=sys.stderr)
        return 1
    print("syntax ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
