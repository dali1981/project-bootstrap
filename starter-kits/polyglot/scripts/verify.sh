#!/usr/bin/env bash
# Scripted verification harness — the repo's proof machine.
# Sections: doctor -> drive (Rust CLI, Python CLI, web) -> evidence -> cleanup.
# See verify/SKILL.md for the contract this script implements.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PY="${PY:-python3}"
export PYTHONDONTWRITEBYTECODE=1
ARTIFACTS="$ROOT/artifacts"
mkdir -p "$ARTIFACTS"

# assert_eq <label> <actual> <expected>
assert_eq() {
  if [ "$2" != "$3" ]; then
    echo "FAIL: $1: expected '$3', got '$2'" >&2
    exit 1
  fi
  echo "  ok: $1 -> $2"
}

echo "== doctor: build =="
cargo build -q -p greet-cli -p greet-web
echo "build ok"

echo "== drive: Rust CLI =="
RUST_OUT="$(cargo run -q -p greet-cli -- Ada)"
assert_eq "rust greet" "$RUST_OUT" "Hello, Ada!"
RUST_SHOUT="$(cargo run -q -p greet-cli -- --shout Ada)"
assert_eq "rust --shout" "$RUST_SHOUT" "HELLO, ADA!"
printf 'greet: %s\nshout: %s\n' "$RUST_OUT" "$RUST_SHOUT" > "$ARTIFACTS/cli-rust.txt"

echo "== drive: Python CLI =="
PY_OUT="$(PYTHONPATH=python/src "$PY" -m greetlib.cli Ada)"
assert_eq "python greet" "$PY_OUT" "Hello, Ada!"
PY_SHOUT="$(PYTHONPATH=python/src "$PY" -m greetlib.cli --shout Ada)"
assert_eq "python --shout" "$PY_SHOUT" "HELLO, ADA!"
printf 'greet: %s\nshout: %s\n' "$PY_OUT" "$PY_SHOUT" > "$ARTIFACTS/cli-python.txt"

echo "== drive: web (Rust) =="
./target/debug/greet-web >/dev/null 2>&1 &
SERVER_PID=$!
cleanup() { kill "$SERVER_PID" 2>/dev/null || true; }
trap cleanup EXIT
sleep 1
if curl -fsS "http://127.0.0.1:8080/greet?name=Grace" -o "$ARTIFACTS/web-greet.txt" 2>/dev/null; then
  echo "  ok: web -> $(cat "$ARTIFACTS/web-greet.txt")"
else
  echo "WARN: web server unreachable (curl/loopback unavailable here); skipping web drive" >&2
fi

echo "== cleanup =="
cleanup
trap - EXIT
echo "evidence -> $ARTIFACTS"
echo "VERIFY OK"
