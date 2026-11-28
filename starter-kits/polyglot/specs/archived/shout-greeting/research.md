# Research — cross-requirement analysis

Conducted between specify and plan (phase gate). Goal: surface contradictions,
vague quantities, and missing edge cases before design.

## Findings

1. **Signature change vs. new function.** Adding a `shout: bool` parameter to
   `greet` would break every caller and force Rust to grow a builder or a second
   function anyway. **Decision:** add a *new* pure function `shout(name)` that
   composes `greet(name).to_uppercase()`. `greet` stays untouched → AC-3 is
   trivially satisfied and no caller breaks.
2. **"Uppercase" is under-specified.** AC-1 says "uppercase". Rust `str::to_uppercase`
   and Python `str.upper` agree for ASCII (`Ada` → `ADA`) but can differ for
   exotic Unicode (e.g. `ß` → `SS`). **Decision:** accept the per-language
   stdlib behavior; document it as a known, acceptable divergence (out of scope
   §5). The ASCII contract is what the tests pin.
3. **Flag parsing in Rust without clap.** The Rust CLI currently reads only the
   first positional arg. Adding `--shout` requires a small manual parse loop.
   **Decision:** parse args in a `parse_args` helper returning `(name, shout)`;
   unknown `-`-prefixed args are an error (AC error strategy). This keeps the
   kit stdlib-only (AC-6).
4. **Web `shout` param typing.** `?shout=true` arrives as a string. **Decision:**
   treat the literal `"true"` (case-insensitive) as true; anything else as false.
   This is the least surprising mapping and needs no schema library.
5. **Test-first ordering.** Contracts and scenarios exist before code (this
   folder). The task list orders work contracts → tests (red) → implementation
   (green), per the constitution and Spec Kit test-first rule.

## No contradictions found

The default-behavior ACs (AC-3, AC-4) are preserved by construction (new
function, opt-in flag), so there is no conflict between "add shout" and "keep
existing behavior".
