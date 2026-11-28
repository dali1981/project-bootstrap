# Uniform interface. The harness (AGENTS.md, CI, verify) targets ONLY these targets.
CARGO ?= cargo
PY    ?= python3

.PHONY: help install check lint lint-specs new-spec specs mv-spec test mutate verify clean

help:
	@echo "make install  cargo fetch"
	@echo "make check    fmt + clippy + tests"
	@echo "make lint     clippy -D warnings"
	@echo "make lint-specs spec readiness gate (EARS + no open [NEEDS CLARIFICATION])"
	@echo "make new-spec NAME=<slug>  scaffold inbox/<slug>/ from specs/_templates"
	@echo "make specs                 print the spec board (work items by status)"
	@echo "make mv-spec FROM=<slug> TO=<status>  move a spec between status dirs"
	@echo "make test     cargo test"
	@echo "make mutate   mutation testing — verify the verifiers (needs: cargo install cargo-mutants)"
	@echo "make verify   scripted verification harness"
	@echo "make clean    cargo clean"

install:
	$(CARGO) fetch

check: lint-specs
	$(CARGO) fmt --all --check
	$(CARGO) clippy --all-targets -- -D warnings
	$(CARGO) test

lint:
	$(CARGO) clippy --all-targets -- -D warnings

lint-specs:
	$(PY) scripts/spec_lint.py

new-spec:
	$(PY) scripts/spec.py new $(NAME)

specs:
	$(PY) scripts/spec.py board

mv-spec:
	$(PY) scripts/spec.py mv $(FROM) $(TO)

test:
	$(CARGO) test

mutate:
	$(CARGO) mutants

verify:
	./scripts/verify.sh

clean:
	$(CARGO) clean
	rm -rf artifacts/* mutants.out/*
