# Dependency Log

Every dependency gets a row: what it replaces and why the builtin wasn't enough.

| Dependency | Where | Replaces | Why the builtin wasn't enough |
|---|---|---|---|
| (runtime: none — stdlib only) | src/ | — | — |
| pytest | dev extra | stdlib unittest | richer fixtures and parametrization |
| ruff | dev extra | — | fast lint + format |
| mypy | dev extra | — | static type-checking |
