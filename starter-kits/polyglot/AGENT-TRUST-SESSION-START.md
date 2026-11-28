# Agent Trust — Session Start Reinforcement

Read this at the start of every session or agent run. If the repo is missing any
gate below, installing that gate is the first task of the session.

## The ten rules to repeat

1. **Deterministic beats prose.** If a machine can enforce it, it must not live in a comment or memory.
2. **Code is memory.** Whatever stands in the repo becomes convention; agents copy the nearest example.
3. **One way per task.** One owner per state, one supported path, internals hidden, old ways deleted.
4. **Every correction becomes a check** — architecture → types → lint → test → prose last.
5. **Error messages are prompts.** They name the replacement and the root cause.
6. **Comments are exceptional.** A justification comment is a defect.
7. **Verification is most of the work.** ~70% of tokens on verifying, ~20–30% on writing.
8. **Done means proven.** Run the real app; capture evidence; never trust "it compiles."
9. **Artifacts before diffs.** Humans judge evidence and intent.
10. **Inner loop before outer loop.** No automation of what isn't already reliably verified.

## Start of session

- [ ] **Re-read this file.**
- [ ] **Gates green:** `make check` passes; commands are the same locally as in CI.
- [ ] **Doctor pass:** if anything looks off, run `./scripts/verify.sh` (doctor section) before driving.
- [ ] **Classify the task:** bug fix, feature, refactor, perf, investigation?
- [ ] **Write the verification plan before the code:** what evidence will prove this done? Which `features/` entry covers it?
- [ ] **Skim the rule table** in `AGENTS.md` §7.

## During the session

- [ ] **Verifiable units:** small commits, each ending in a state a check can prove.
- [ ] **Reproduce before fixing.** Failing test first, then the fix, then a runtime pass.
- [ ] **Every correction gets encoded** — never leave a correction as chat text only.
- [ ] **Root causes, not guards.**
- [ ] **Bulk work to subagents; summaries, not raw payloads, in the main thread.**

## End of session / before declaring done

- [ ] **Prove it works:** drive the real surface; capture action + resulting state + side effects; evidence survives cleanup.
- [ ] **Feature map updated** if behavior changed.
- [ ] **New corrections encoded** and the rule table updated.
- [ ] **PR opens with evidence attached** (`artifacts/`), how to reproduce, and gates passed.
