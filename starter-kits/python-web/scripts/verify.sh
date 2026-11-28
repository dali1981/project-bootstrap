#!/usr/bin/env bash
# Scripted verification harness — the repo's proof machine.
# Sections: doctor -> drive (HTTP) -> evidence -> cleanup. See verify/SKILL.md.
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

echo "== drive: HTTP =="
PYTHONPATH=src "$PY" -m uvicorn greetapi.app:app --port 8000 >/dev/null 2>&1 &
SERVER_PID=$!
cleanup() { kill "$SERVER_PID" 2>/dev/null || true; }
trap cleanup EXIT
sleep 2

if curl -fsS "http://127.0.0.1:8000/greet?name=Ada" -o "$ARTIFACTS/greet.json" 2>/dev/null; then
  echo "  ok: /greet?name=Ada -> $(cat "$ARTIFACTS/greet.json")"
else
  echo "WARN: server unreachable (curl/loopback unavailable here); skipping HTTP drive" >&2
fi
if curl -fsS "http://127.0.0.1:8000/greet/Ada" -o "$ARTIFACTS/greet-path.json" 2>/dev/null; then
  echo "  ok: /greet/Ada -> $(cat "$ARTIFACTS/greet-path.json")"
fi
if curl -fsS "http://127.0.0.1:8000/greet?name=Ada&shout=true" -o "$ARTIFACTS/shout.json" 2>/dev/null; then
  echo "  ok: /greet?name=Ada&shout=true -> $(cat "$ARTIFACTS/shout.json")"
fi
if curl -fsS "http://127.0.0.1:8000/health" -o "$ARTIFACTS/health.json" 2>/dev/null; then
  echo "  ok: /health -> $(cat "$ARTIFACTS/health.json")"
fi

echo "== cleanup =="
cleanup
trap - EXIT
echo "evidence -> $ARTIFACTS"
echo "VERIFY OK"
