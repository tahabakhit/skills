---
name: code-design
description: Design or revise a specific module, API or dependency boundary around its callers and tests. Skip visual design, routine fixes, patch review and repository-wide audits.
---

# Design from the caller

Start with a real call and a failure the caller has to handle. For a new
interface, sketch that use first. Check existing contracts, project terms
and compatibility obligations before changing who owns a decision.

## Decide what belongs behind the interface

List what callers have to get right, such as ordering, cleanup, retry safety,
configuration and error handling. Imagine deleting the module. If its
bookkeeping disappears, consider removing it. If the same policy spreads
to every caller, give that policy one owner. Keep genuine differences in
caller intent visible.

Compare viable calls against the same success and failure. Retain the
existing design when migration would cost more than the obligation removed.
A writer can own atomic replacement when partial output is useless. A
streaming consumer may need progress before completion. Show the caller
that determines the choice.

- For a close trade-off, use the [interface exercise](references/alternatives.md).
- For repeated wrappers or a staged migration, use [Deepening](references/deepening.md).
- For a test boundary, use the [dependency checks](references/deepening.md#choose-where-to-substitute-behavior).
  Introduce a substitute only for a real variation or failure to reproduce.

Show the resulting call, where future changes land, and a success and
failure check through the public interface. For advice, stop there. During
implementation, preserve distinct failure coverage until replacement tests
pass and check external users before removing compatibility paths.
