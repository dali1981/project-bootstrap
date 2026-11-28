#!/usr/bin/env python3
"""Spec workflow tool — the status-driven work-item board.

The ``specs/`` tree is a *status board*, not a flat pile of folders::

    specs/
      _constitution.md     immutable principles (not a work item)
      _templates/          spec.md / plan.md / tasks.md — copy to start
      inbox/               ideas awaiting triage
      active/              approved, being implemented
      review/              implemented, evidence attached, PR open
      blocked/             paused (decision / dependency / credential)
      archived/            shipped or abandoned — kept for traceability

A *work item* is a directory ``<status>/<slug>/`` holding at least ``spec.md``
(plus ``plan.md`` / ``tasks.md`` and optional research / data-model / contracts).

Commands::

    spec.py new <slug>            scaffold inbox/<slug>/ from _templates
    spec.py board                 print the board (work items grouped by status)
    spec.py mv <slug> <status>    move a work item to another status

``mv`` uses ``git mv`` when the tree is a git repo (history preserved) and falls
back to a plain move otherwise. Moving *into* ``active`` or ``review`` runs the
readiness gate (``spec_lint.py``) first and refuses if the spec is not ready —
that is the deterministic inbox->active gate (PROCESS-REFERENCE.md, Phase 2).

Exit codes: 0 = ok, 1 = a problem, 2 = bad usage.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

STATUSES = ["inbox", "active", "review", "blocked", "archived"]

# Entering these states requires a spec that passes the readiness gate.
GATED = {"active", "review"}

# Files copied from _templates/ when scaffolding a new work item.
TEMPLATE_FILES = ["spec.md", "plan.md", "tasks.md"]

# Files whose ``**Status:**`` line is kept in sync with the directory on a move.
STATUS_FILES = ["spec.md", "plan.md", "tasks.md"]

SPECS = Path("specs")
STATUS_RE = re.compile(r"^\*\*Status:\*\*.*$", re.MULTILINE)


def _status_dir(status: str) -> Path:
    return SPECS / status


def _items(status: str) -> list[str]:
    d = _status_dir(status)
    if not d.is_dir():
        return []
    return sorted(
        p.name
        for p in d.iterdir()
        if p.is_dir() and not p.name.startswith("_") and not p.name.startswith(".")
    )


def _find(slug: str) -> tuple[str, Path] | None:
    for status in STATUSES:
        p = _status_dir(status) / slug
        if p.is_dir():
            return status, p
    return None


def _in_git_repo() -> bool:
    try:
        r = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
        )
        return r.returncode == 0 and r.stdout.strip() == "true"
    except (FileNotFoundError, OSError):
        return False


def _move(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if _in_git_repo():
        r = subprocess.run(["git", "mv", str(src), str(dest)])
        if r.returncode == 0:
            return
    shutil.move(str(src), str(dest))


def _set_status_line(path: Path, status: str) -> None:
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    new = STATUS_RE.sub(f"**Status:** {status}", text, count=1)
    if new != text:
        path.write_text(new, encoding="utf-8")


def _readiness_gate(spec_path: Path) -> bool:
    """Run spec_lint.py on one spec. True if it passes (or there is no linter)."""
    lint = Path("scripts/spec_lint.py")
    if not lint.exists():
        return True
    r = subprocess.run([sys.executable, str(lint), str(spec_path)])
    return r.returncode == 0


def cmd_new(slug: str) -> int:
    if not slug:
        print("spec: new needs a slug — usage: make new-spec NAME=<slug>", file=sys.stderr)
        return 2
    if "/" in slug or slug.startswith("_") or slug.startswith("."):
        print(f"spec: bad slug '{slug}' (no slashes, no leading _ or .)", file=sys.stderr)
        return 2
    dest = _status_dir("inbox") / slug
    if dest.exists():
        print(f"spec: inbox/{slug}/ already exists", file=sys.stderr)
        return 1
    templates = SPECS / "_templates"
    dest.mkdir(parents=True)
    copied = []
    for name in TEMPLATE_FILES:
        src = templates / name
        if src.exists():
            shutil.copyfile(src, dest / name)
            copied.append(name)
    if not copied:
        print(f"spec: no templates in {templates}/ — created empty inbox/{slug}/", file=sys.stderr)
    print(f"spec: created inbox/{slug}/  ({', '.join(copied) or 'empty'})")
    print(f"spec: next  →  edit inbox/{slug}/spec.md, then: make mv-spec FROM={slug} TO=active")
    return 0


def cmd_board() -> int:
    print("Spec board (specs/)\n")
    width = max(len(s) for s in STATUSES)
    for status in STATUSES:
        items = _items(status)
        label = f"{status:<{width}}  ({len(items)})"
        print(f"  {label}  {', '.join(items) if items else '—'}")
    print("\n  new:   make new-spec NAME=<slug>")
    print("  move:  make mv-spec FROM=<slug> TO=<status>")
    return 0


def cmd_mv(slug: str, to: str) -> int:
    if to not in STATUSES:
        print(f"spec: unknown status '{to}' — choose from: {', '.join(STATUSES)}", file=sys.stderr)
        return 2
    found = _find(slug)
    if not found:
        print(f"spec: no work item '{slug}' in any status dir", file=sys.stderr)
        return 1
    frm, path = found
    if frm == to:
        print(f"spec: '{slug}' is already in {to}/ — nothing to do")
        return 0
    dest = _status_dir(to) / slug
    if dest.exists():
        print(f"spec: {to}/{slug}/ already exists — refusing to overwrite", file=sys.stderr)
        return 1
    if to in GATED:
        spec = path / "spec.md"
        if not spec.exists():
            print(f"spec: {frm}/{slug}/ has no spec.md — cannot promote to {to}", file=sys.stderr)
            return 1
        if not _readiness_gate(spec):
            print(
                f"spec: refusing to move '{slug}' to {to}/ — readiness gate failed "
                f"(fix it, then retry; details above)",
                file=sys.stderr,
            )
            return 1
    _move(path, dest)
    for name in STATUS_FILES:
        _set_status_line(dest / name, to)
    print(f"spec: moved {frm}/{slug}/ → {to}/{slug}/")
    return 0


def main(argv: list[str]) -> int:
    args = argv[1:]
    if not args or args[0] in {"-h", "--help", "help"}:
        print(__doc__)
        return 0 if args else 2
    cmd, rest = args[0], args[1:]
    if cmd == "new":
        return cmd_new(rest[0] if rest else "")
    if cmd == "board":
        return cmd_board()
    if cmd == "mv":
        if len(rest) < 2:
            print("spec: mv needs FROM and TO — usage: make mv-spec FROM=<slug> TO=<status>", file=sys.stderr)
            return 2
        return cmd_mv(rest[0], rest[1])
    print(f"spec: unknown command '{cmd}' — use: new | board | mv", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))