#!/usr/bin/env python3
"""Spec readiness gate — deterministic checks on work-item specs.

Fails (exit 1) if any spec:

  1. has an **open** ``[NEEDS CLARIFICATION]`` marker (a marker whose line does
     not also say "resolved");
  2. has **no** acceptance criteria;
  3. has an acceptance criterion that is **not testable** (missing ``SHALL``).

This is a Tier-3 control (see PROCESS-REFERENCE.md §4): a script, not a skill.
It is the deterministic half of the Phase-2 spec readiness gate — the judgment
("is this the right thing to build?") stays with the human; the form is checked
here.

Scope: by default it checks the **committed pipeline** — ``specs/active/`` and
``specs/review/`` — because those are the states a spec must be well-formed in.
``inbox/`` (pre-triage), ``blocked/`` (may be paused *on* an open question), and
``archived/`` (terminal) are exempt; the gate is enforced on the transition by
``scripts/spec.py mv ... TO=active`` (or ``TO=review``), which runs this script
first and refuses to move a spec that is not ready.

Usage::

    python scripts/spec_lint.py [paths...]     # default: specs/{active,review}/*/spec.md

Exit codes: 0 = all specs ready, 1 = at least one problem.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# A bullet acceptance criterion, e.g. "- **AC-1:** WHEN ... THE SYSTEM SHALL ..."
AC_RE = re.compile(r"^\s*[-*]\s*\*\*AC-\d+", re.IGNORECASE)
CLARIFY = "[needs clarification"

# The states a spec must be well-formed in; the rest are exempt (see docstring).
LINTED_STATUSES = ["active", "review"]


def check_spec(path: Path) -> list[str]:
    problems: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()

    ac_count = 0
    for lineno, line in enumerate(lines, 1):
        lower = line.lower()

        # 1. open clarification markers (resolved ones are allowed)
        if CLARIFY in lower and "resolved" not in lower:
            problems.append(
                f"{path}:{lineno}: open [NEEDS CLARIFICATION] marker "
                f"(resolve it or remove it)"
            )

        # 2 + 3. acceptance criteria must exist and be testable
        if AC_RE.match(line):
            ac_count += 1
            if "shall" not in lower:
                problems.append(
                    f"{path}:{lineno}: acceptance criterion is not testable "
                    f"(missing SHALL)"
                )

    if ac_count == 0:
        problems.append(
            f"{path}: no acceptance criteria found "
            f"(need at least one '- **AC-n:** ... SHALL ...')"
        )

    return problems


def default_paths() -> list[Path]:
    return sorted(
        p
        for status in LINTED_STATUSES
        for p in (Path("specs") / status).glob("*/spec.md")
    )


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        paths = [Path(p) for p in argv[1:]]
    else:
        paths = default_paths()

    if not paths:
        print(
            "spec_lint: no active/review specs to check "
            "(scaffold one with: make new-spec NAME=<slug>)"
        )
        return 0

    problems: list[str] = []
    for path in paths:
        if not path.exists():
            problems.append(f"{path}: file not found")
            continue
        problems.extend(check_spec(path))

    if problems:
        print("spec_lint: FAILED", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1

    print(f"spec_lint: OK ({len(paths)} spec file(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))