---
name: code-architecture
description: Explicitly survey a codebase or subsystem for structural friction and rank refactoring opportunities. Read-only, not a diff review or an implementation request.
disable-model-invocation: true
---

# Find structural changes worth making

1. Start with the requested area or pain point. Otherwise inspect recent
   history (git log --oneline --name-only -n 30) for repeated changes
   across the same files. Ignore generated churn. Without useful history,
   start at a public entry point. State the scope and what you didn't scan.
   Treat co-changes as leads. Check whether a bulk rename, formatting pass
   or routine release explains the pattern before inferring coupling.
2. Read relevant project terms and decision records. Trace one common
   operation and a failure through callers, implementation and tests.
   Look for a rule repeated across callers, changes that routinely touch
   unrelated files, or tests that bypass the behavior users depend on.
3. For each suspect module, imagine deleting it. Would the bookkeeping
   disappear or leak into every caller? Look for a smaller interface that
   could own the rule. Check for counterexamples: a thin adapter may
   protect compatibility or separate independently deployed systems.
4. Rank up to three candidates by demonstrated pain, likely recurrence
   and migration risk. Reopen a recorded decision only with new evidence.
   If nothing earns a change, say so.

## Report in chat

Lead with the best next step and why. For each candidate include:

- Evidence with paths and a concrete change or failure.
- A before/after sketch of who owns the rule, for example:
  CLI and scheduler each retry writes → one writer owns retry policy.
- Which callers simplify, what could break, and the observable test
  that would protect the move. Distinguish evidence from speculation.

If requested, put the comparison in a standalone local HTML report with
inline styles and diagrams, no remote assets. Otherwise write no files.
Stop at the ranking unless the request already includes a follow-up.
For a selected module, use `code-design` if available; for unresolved product
choices offer an interview rather than starting one automatically.
