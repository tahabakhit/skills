---
name: code-architecture
description: On explicit invocation, rank structural improvements across a codebase or subsystem using evidence from callers, failures and change history. Read-only.
disable-model-invocation: true
---

# Find structural changes worth making

Scope the survey to the requested pain point. If none is given, sample
recent changes for recurring friction or start at a public entry point.
Name the area covered and any significant gaps.

## Test each suspected problem

Trace a common operation and a failure from the caller through the code
and tests. Check project terms and prior decisions. Look for a rule that
diverges between callers, a change that repeatedly crosses unrelated
boundaries or a test that passes while the user-visible operation fails.

Check the strongest alternative explanation before recommending a move.

- Co-changes can come from releases, generated output or a mass rename.
- Similar logic can serve different owners or compatibility guarantees.
- A small adapter can isolate independently deployed systems. If removing
  it forces every caller to handle a protocol difference, keep that boundary.

Reopen a recorded decision only when new evidence changes the trade-off.

## Rank the opportunities

Lead with the best next step. Rank up to three candidates by demonstrated
impact, likely recurrence and migration risk. For each, connect a path and
concrete failure or change to the proposed owner, the callers that benefit,
the migration hazard and a test that protects the move. Label uncertainty.
An empty ranking is valid when the evidence is weak.

Keep the survey read-only. Provide a standalone local HTML comparison with
inline styles and diagrams and no remote assets only when requested.
Otherwise report in chat. Leave detailed interface design and implementation
to separately requested work.
