#!/usr/bin/env bash
# Scripted verification harness — the repo's proof machine.
# Sections: doctor -> drive (CLI) -> evidence -> cleanup. See verify/SKILL.md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PY="${PY:-python3}"
export PYTHONDONTWRITEBYTECODE=1
ARTIFACTS="$ROOT/artifacts"
mkdir -p "$ARTIFACTS"

echo "== doctor: syntax =="
PYTHONPATH=src "$PY" scripts/syntax_check.py src
echo "syntax ok"

echo "== drive: CLI =="
OUT="$(PYTHONPATH=src "$PY" -m greetlib.cli Ada)"
echo "CLI -> $OUT"
if [ "$OUT" != "Hello, Ada!" ]; then
  echo "FAIL: unexpected CLI output: $OUT" >&2
  exit 1
fi
printf '%s\n' "$OUT" > "$ARTIFACTS/cli-greet.txt"

echo "evidence -> $ARTIFACTS"
echo "VERIFY OK"
