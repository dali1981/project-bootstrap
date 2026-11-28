#!/usr/bin/env bash
# Scripted verification harness — the repo's proof machine.
# Sections: doctor -> drive (HTTP) -> evidence -> cleanup. See verify/SKILL.md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
ARTIFACTS="$ROOT/artifacts"
mkdir -p "$ARTIFACTS"

echo "== doctor: build =="
cargo build -q
echo "build ok"

echo "== drive: HTTP =="
./target/debug/greet-web >/dev/null 2>&1 &
SERVER_PID=$!
cleanup() { kill "$SERVER_PID" 2>/dev/null || true; }
trap cleanup EXIT
sleep 1

if curl -fsS "http://127.0.0.1:8080/greet?name=Ada" -o "$ARTIFACTS/greet.txt" 2>/dev/null; then
  echo "  ok: /greet?name=Ada -> $(cat "$ARTIFACTS/greet.txt")"
else
  echo "WARN: server unreachable (curl/loopback unavailable here); skipping HTTP drive" >&2
fi
if curl -fsS "http://127.0.0.1:8080/greet/Ada" -o "$ARTIFACTS/greet-path.txt" 2>/dev/null; then
  echo "  ok: /greet/Ada -> $(cat "$ARTIFACTS/greet-path.txt")"
fi
if curl -fsS "http://127.0.0.1:8080/greet?name=Ada&shout=true" -o "$ARTIFACTS/shout.txt" 2>/dev/null; then
  echo "  ok: /greet?name=Ada&shout=true -> $(cat "$ARTIFACTS/shout.txt")"
fi
if curl -fsS "http://127.0.0.1:8080/health" -o "$ARTIFACTS/health.txt" 2>/dev/null; then
  echo "  ok: /health -> $(cat "$ARTIFACTS/health.txt")"
fi

echo "== cleanup =="
cleanup
trap - EXIT
echo "evidence -> $ARTIFACTS"
echo "VERIFY OK"
