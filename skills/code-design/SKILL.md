---
name: code-design
description: Use when designing or reworking a specific module, public interface or dependency seam for callers and tests. Skip product or visual design, routine fixes, diff reviews and repository-wide audits.
---

# Design from the caller

Read a real caller and a test, or sketch the smallest intended use for
new code. Honor project terms and prior decisions. State the behavior
that must survive, including one failure path.

A module is deep when a caller gets substantial behavior for little
knowledge. Count what the caller must know: ordering, configuration,
invariants, retries, errors and cost, not just exported names. Imagine
deleting the module. If the complexity disappears, consider removing it.
If it spreads across callers, keep that knowledge together.

For a cluster of wrappers, use [Deepening](references/deepening.md)
to decide what belongs together and how to migrate safely.

## Compare interfaces

When alternatives are viable, compare calls for the same task and failure.
If compatibility rules out a change, show the affected caller and the
smallest compatible option.
Vary ownership across alternatives. Include the current approach when it works.
For a close call, use the
[alternative interface exercise](references/alternatives.md).

- A CLI could call open, append and commit, making each caller handle
  interruption and cleanup.
- A single publish operation could own atomic replacement. Prefer it
  if partial output is never useful. Keep streaming explicit if consumers
  must see progress before completion.

Show what the caller no longer has to get right, where a future change
would land, and which failure becomes harder to handle. Recommend the
smallest interface that meets the constraints, including migration cost.

## Place the test seam

A seam is where behavior can vary without editing the caller. An adapter
is one implementation there. Require a real variation before adding one.

- Test pure computation directly. For local I/O, prefer a temporary
  directory or disposable database over exposing internal helpers.
- For an owned remote service, separate transport from policy. Exercise
  policy with a local adapter and check the real protocol separately.
- For a third party, isolate only the operations you use. Test timeouts
  and rejected responses without contacting the live service.

Give a success and failure check through the same interface callers use.
When implementing, replace redundant tests only after equivalent coverage
passes. For advice alone, stop at the recommendation and checks.
