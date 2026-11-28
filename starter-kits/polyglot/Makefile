# Uniform interface across languages.
# The harness (AGENTS.md, CI, verify) targets ONLY these targets. Swap the
# recipe bodies per stack; the interface stays identical — that is the
# portability contract that lets the same workflow move between projects.

PY      ?= python3
PIP     ?= $(PY) -m pip
CARGO   ?= cargo
PY_SRC  := python/src
PY_TEST := python/tests

# Write no bytecode: keeps the tree clean and works in read-only/cache-restricted sandboxes.
export PYTHONDONTWRITEBYTECODE := 1

.PHONY: help install install-py install-rs check check-rs check-py lint lint-py lint-specs new-spec specs mv-spec test test-rs test-py mutate-rs verify clean

help:
	@echo "make install   install deps (python dev+web extras, rust fetch)"
	@echo "make check     fmt + clippy + tests + syntax   (offline-capable)"
	@echo "make lint      ruff + mypy                      (needs: make install-py)"
	@echo "make lint-specs spec readiness gate (EARS + no open [NEEDS CLARIFICATION])"
	@echo "make new-spec NAME=<slug>  scaffold inbox/<slug>/ from specs/_templates"
	@echo "make specs                 print the spec board (work items by status)"
	@echo "make mv-spec FROM=<slug> TO=<status>  move a spec between status dirs"
	@echo "make test      run all tests"
	@echo "make mutate-rs mutation testing (Rust) — verify the verifiers (needs: cargo install cargo-mutants)"
	@echo "make verify    scripted verification harness (launch/drive/evidence/cleanup)"
	@echo "make clean     remove build artifacts"

install: install-py install-rs

install-py:
	$(PIP) install -e "python/[dev,web]"

install-rs:
	$(CARGO) fetch

check: check-rs check-py lint-specs

check-rs:
	$(CARGO) fmt --all --check
	$(CARGO) clippy --all-targets -- -D warnings
	$(CARGO) test --all

check-py:
	$(PY) scripts/syntax_check.py $(PY_SRC)
	PYTHONPATH=$(PY_SRC) $(PY) -m unittest discover -s $(PY_TEST)

lint: lint-py

lint-py:
	$(PY) -m ruff check .
	$(PY) -m mypy $(PY_SRC)

lint-specs:
	$(PY) scripts/spec_lint.py

new-spec:
	$(PY) scripts/spec.py new $(NAME)

specs:
	$(PY) scripts/spec.py board

mv-spec:
	$(PY) scripts/spec.py mv $(FROM) $(TO)

test: test-rs test-py

test-rs:
	$(CARGO) test --all

test-py:
	PYTHONPATH=$(PY_SRC) $(PY) -m unittest discover -s $(PY_TEST)

mutate-rs:
	$(CARGO) mutants

verify:
	./scripts/verify.sh

clean:
	$(CARGO) clean
	rm -rf python/.pytest_cache .pycache artifacts/* mutants.out/*
