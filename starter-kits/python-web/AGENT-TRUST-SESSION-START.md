# Agent Trust — Session Start Reinforcement

Read this at the start of every session. If the repo is missing any gate below, installing it is the first task.

## The ten rules to repeat

1. **Deterministic beats prose.** If a machine can enforce it, it must not live in a comment or memory.
2. **Code is memory.** Whatever stands becomes convention; agents copy the nearest example.
3. **One way per task.** One owner per state, one supported path, old ways deleted.
4. **Every correction becomes a check** — architecture → types → lint → test → prose last.
5. **Error messages are prompts.** They name the replacement and the root cause.
6. **Comments are exceptional.** A justification comment is a defect.
7. **Verification is most of the work.** ~70% verifying, ~20–30% writing.
8. **Done means proven.** Run the real app; capture evidence; never trust "it compiles."
9. **Artifacts before diffs.**
10. **Inner loop before outer loop.**

## Start of session

- [ ] **Re-read this file.**
- [ ] **Gates green:** `make check` + `make test` pass; commands are the same locally as in CI.
- [ ] **Doctor pass:** if anything looks off, run `./scripts/verify.sh` before driving.
- [ ] **Classify the task:** bug fix, feature, refactor, perf, investigation?
- [ ] **Write the verification plan before the code.**
- [ ] **Skim the rule table** in `AGENTS.md` §7.

## During the session

- [ ] **Verifiable units:** small commits, each ending in a state a check can prove.
- [ ] **Reproduce before fixing.**
- [ ] **Every correction gets encoded.**
- [ ] **Root causes, not guards.**

## End of session / before declaring done

- [ ] **Prove it works:** drive the real HTTP endpoint; capture request + response; evidence survives cleanup.
- [ ] **Feature map updated** if behavior changed.
- [ ] **New corrections encoded** and the rule table updated.
- [ ] **PR opens with evidence attached** (`artifacts/`), how to reproduce, and gates passed.
