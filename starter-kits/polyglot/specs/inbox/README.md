# inbox/ — ideas awaiting triage

**Entry:** anyone drops an idea here (`make new-spec NAME=<slug>`).
**Exit:** spec written + readiness gate passes → move to `active/`
(`make mv-spec FROM=<slug> TO=active`).

Inbox items are pre-triage: they are **not** linted, so a rough idea never breaks
`make check`. Flesh out `spec.md` (EARS criteria, no open `[NEEDS CLARIFICATION]`)
before promoting.