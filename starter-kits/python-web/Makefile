# Uniform interface. The harness (AGENTS.md, CI, verify) targets ONLY these targets.
PY      ?= python3
PIP     ?= $(PY) -m pip
PY_SRC  := src
PY_TEST := tests

# Write no bytecode: keeps the tree clean and works in read-only/cache-restricted sandboxes.
export PYTHONDONTWRITEBYTECODE := 1

.PHONY: help install check lint lint-specs new-spec specs mv-spec test mutate run verify clean

help:
	@echo "make install  install dev extras (fastapi, uvicorn, pytest, httpx, ruff, mypy)"
	@echo "make check    syntax + core unit tests   (offline-capable)"
	@echo "make test     full suite incl. HTTP tests (needs: make install)"
	@echo "make lint     ruff + mypy                  (needs: make install)"
	@echo "make lint-specs spec readiness gate (EARS + no open [NEEDS CLARIFICATION])"
	@echo "make new-spec NAME=<slug>  scaffold inbox/<slug>/ from specs/_templates"
	@echo "make specs                 print the spec board (work items by status)"
	@echo "make mv-spec FROM=<slug> TO=<status>  move a spec between status dirs"
	@echo "make run      serve on http://127.0.0.1:8000 (needs: make install)"
	@echo "make mutate   mutation testing — verify the verifiers (needs: make install)"
	@echo "make verify   scripted verification harness (drive the HTTP API)"
	@echo "make clean    remove build artifacts"

install:
	$(PIP) install -e ".[dev]"

check: lint-specs
	$(PY) scripts/syntax_check.py $(PY_SRC)
	PYTHONPATH=$(PY_SRC) $(PY) -m unittest discover -s $(PY_TEST) -p "test_core.py"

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
	PYTHONPATH=$(PY_SRC) $(PY) -m pytest $(PY_TEST)

mutate:
	PYTHONPATH=$(PY_SRC) $(PY) -m mutmut run
	$(PY) -m mutmut results

run:
	PYTHONPATH=$(PY_SRC) $(PY) -m uvicorn greetapi.app:app --reload --port 8000

verify:
	./scripts/verify.sh

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache .pycache mutants .mutmut-cache build dist *.egg-info artifacts/*
