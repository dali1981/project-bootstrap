# Python CLI Starter (library + CLI)

A lean, portable harness for a Python project that is a **library plus a CLI**.
The workflow (commands, gates, verification, spec process) is identical to the
other kits — only the recipe bodies under `make` differ.

```
python-cli/
├── src/greetlib/
│   ├── core.py         the single source of truth (library)
│   └── cli.py          thin CLI front-end (`greet` command)
├── tests/              behavior tests (stdlib unittest)
├── specs/              status-driven work items (see specs/README.md)
├── features/           feature map (user-POV, how to drive)
├── verify/             verification harness contract
├── scripts/            verify.sh + syntax_check.py
├── evals/              project-local eval set
├── artifacts/          evidence output (gitignored)
├── AGENTS.md           the control plane agents read
└── Makefile            the uniform interface
```

## Quick start

```bash
make install     # pip install -e ".[dev]"   (needs network once)
make check       # syntax + unittest          (offline-capable)
make verify      # doctor + drive + evidence
make mutate      # mutation testing (verify the verifiers, needs make install)
```

Run the CLI:

```bash
PYTHONPATH=src python3 -m greetlib.cli Ada     # -> Hello, Ada!
PYTHONPATH=src python3 -m greetlib.cli         # -> Hello, world!
```

After `make install`, the `greet` console script is on your PATH: `greet Ada`.

## Verify the verifiers (mutation testing)

`make mutate` runs [mutmut](https://mutmut.readthedocs.io/): it injects small
deliberate faults (mutants) into `src/` and checks the test suite catches each
one. A *surviving* mutant means that code is effectively untested — a finding,
not a failure to hide.

```bash
make install     # one-time (installs mutmut)
make mutate      # run mutants, then print results
```

## The portability contract

The harness targets **only** the `make` interface (`install`, `check`, `lint`,
`test`, `mutate`, `verify`). Because every kit exposes the same targets, the same
`AGENTS.md`, CI workflow, and verify skill drop into any of them.

See `../README.md` for the vocabulary and `../FILE-MANIFEST.md` for the full manifest.
