---
name: simplify
description: Clean up changed lines only when asked. Preserve behavior and leave the index untouched. Skip implementation and read-only review.
compatibility: Git and a POSIX shell.
---

# Simplify only the requested additions

Require an explicit cleanup request. Never stage or discard user work.
Keep the starting patch. To locate editable lines, run from the repository
root with separate literal paths:

```sh
sh "<skill-dir>/scripts/changed-lines.sh" [--staged] [--ref=REV] [--] [paths...]
```

Edit only additions in the original zero-context hunks (`+start` means
one line, `+start,0` none). Skip generated files, binaries and conflicts.
Stop on diff failure; never substitute a base.

- **Staged:** skip files with unstaged edits. Write to the working copy
  only. Inspect the unstaged diff afterward and verify the index is intact.
- **Branch:** compare the requested tip to its merge base. Skip files where
  local edits cannot be separated.
- **Untracked:** include explicitly named files in full even with an empty
  tracked diff, except in staged-only work.

Prefer no change over reordered effects or a different contract. Compare
before and after for return types, evaluation count, exceptions and side
effects. Check the final edit against the original scope. Report checks,
skips and suggestions requiring broader edits.
