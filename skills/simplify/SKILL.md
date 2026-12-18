---
name: simplify
description: Simplify changed code while preserving behavior when explicitly asked for cleanup. Skip ordinary implementation and read-only reviews.
compatibility: Git and a POSIX shell.
---

# Simplify the requested patch

Prefer a change that removes a decision, repeated work or unnecessary
indirection. Leave the patch alone when a shorter version would obscure
intent, reorder effects or change the public contract.

## Establish the editable lines

Run the helper from the repository root, resolving its path from this skill.
Pass paths as separate literal arguments.

```sh
sh "<skill-dir>/scripts/changed-lines.sh" [--staged] [--ref=REV] [--] [paths...]
```

It compares HEAD or REV to tracked working files. Keep the starting patch
for comparison. Stop on a failed diff and never substitute another base.

- **Staged.** Use `--staged` for the index. Skip candidates with unstaged
  edits and explain why. Write improvements to the working copy only.
- **Branch.** Use the merge base as REV on the requested tip. Isolate
  unrelated local edits before using the working-tree diff. If the scope
  cannot be separated, report the overlap and leave those files untouched.
- **New files.** Include explicitly requested untracked files separately,
  even with an empty tracked diff. Exclude them from staged-only requests.

Only additions in the original zero-context hunks are editable. In
`+start,count`, omitted count means one and zero means none. A requested
untracked file is entirely new. Skip generated files, binaries and conflicts.

## Check equivalence

Read enough surrounding code to preserve evaluation order, side effects,
errors and caller expectations. Describe any better change that would
require edits outside the allowed lines. Never stage or discard user work.

Compare the final patch with the original, allowing for shifted line
numbers. Run focused checks and report the simplification, evidence and
any gaps. A staged request leaves the original index intact.
