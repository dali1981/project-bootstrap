# Uniform interface. The harness (AGENTS.md, CI, verify) targets ONLY these targets.
PY      ?= python3
PIP     ?= $(PY) -m pip
PY_SRC  := src
PY_TEST := tests

# Write no bytecode: keeps the tree clean and works in read-only/cache-restricted sandboxes.
export PYTHONDONTWRITEBYTECODE := 1

.PHONY: help install check lint lint-specs new-spec specs mv-spec test mutate verify clean

help:
	@echo "make install  install dev extras (pytest, ruff, mypy, mutmut)"
	@echo "make check    syntax + unittest   (offline-capable)"
	@echo "make lint     ruff + mypy          (needs: make install)"
	@echo "make lint-specs spec readiness gate (EARS + no open [NEEDS CLARIFICATION])"
	@echo "make new-spec NAME=<slug>  scaffold inbox/<slug>/ from specs/_templates"
	@echo "make specs                 print the spec board (work items by status)"
	@echo "make mv-spec FROM=<slug> TO=<status>  move a spec between status dirs"
	@echo "make test     run tests"
	@echo "make mutate   mutation testing — verify the verifiers (needs: make install)"
	@echo "make verify   scripted verification harness"
	@echo "make clean    remove build artifacts"

install:
	$(PIP) install -e ".[dev]"

check: lint-specs
	$(PY) scripts/syntax_check.py $(PY_SRC)
	PYTHONPATH=$(PY_SRC) $(PY) -m unittest discover -s $(PY_TEST)

lint:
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

test:
	PYTHONPATH=$(PY_SRC) $(PY) -m unittest discover -s $(PY_TEST)

mutate:
	PYTHONPATH=$(PY_SRC) $(PY) -m mutmut run
	$(PY) -m mutmut results

verify:
	./scripts/verify.sh

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache .pycache mutants build dist *.egg-info artifacts/*
