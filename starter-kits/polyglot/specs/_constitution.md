# Project Constitution

Immutable principles every plan and generated change must pass. Amendable, not
editable: a change requires documented rationale, maintainer review, and a
backwards-compatibility assessment.

## Articles

1. **One source of truth per behavior.** A behavior (e.g. greeting) is defined
   once per language, in the library. Front-ends are thin and must not fork it.
2. **Behavior is pinned by tests before refactor.** No restructuring without a
   test that proves the behavior is unchanged.
3. **Deterministic gates over prose.** Anything a machine can check is a test,
   lint rule, or type — not a comment.
4. **Evidence is required for "done".** A change is done when its evidence
   exists and is attached, not when it compiles.
5. **No new dependency without justification.** Every dependency gets a row in
   `docs/deps.md`: what it replaces and why the builtin wasn't enough.
6. **No compatibility layers.** Migrate callers, then delete the old API in the
   same wave.
7. **The same behavior, the same contract, across languages.** The Rust and
   Python implementations of a feature must agree; divergence is a defect.

## Spec readiness gate

A spec is ready only when every requirement has a concrete, testable acceptance
criterion (EARS: `WHEN <condition> THE SYSTEM SHALL <behavior>`) and no
`[NEEDS CLARIFICATION]` markers remain.
