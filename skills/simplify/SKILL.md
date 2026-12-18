---
name: simplify
description: Simplify recently changed code without changing behavior. Use only when the user explicitly asks to simplify or clean up a change, never during an ordinary fix or read-only review.
compatibility: Git and a POSIX shell.
---

# Simplify changed lines

Run `sh "<skill-dir>/scripts/changed-lines.sh" [--staged] [--ref=REV] [--] [paths...]`
from the target repository root. Resolve `<skill-dir>` from this SKILL.md.
Pass paths as separate literal arguments. The default compares tracked files
with HEAD; `--staged` compares the index instead. Use `--ref=REV` to change
the base. For branch changes use the merge base on a clean checkout.
If local edits overlap a branch request, isolate the requested patch or
report the overlap before editing. Stop on diff failure.
An empty tracked diff ends only the tracked scope. Include explicitly
requested untracked files separately unless the request is staged-only.
Never substitute a different commit.

1. Read the surrounding code and relevant tests. Only the added lines in
   each zero-context hunk are editable. In `+start,count`, omitted count
   means one and zero means none. Treat an explicitly requested new file
   as entirely added. Skip generated files, binaries and unresolved conflicts.
2. For staged work, compare the index with the working copy of each candidate.
   Skip files with unstaged changes and explain why. Edit the working copy
   only; never stage or discard changes.
3. Preserve evaluation order, side effects, error behavior and public
   contracts. If a simplification needs edits outside the original ranges,
   describe it instead of expanding scope.
4. Compare the result with the starting patch, accounting for shifted lines.
   Run focused tests and report what changed, what passed and any gaps.
   If nothing is simpler, say so without making cosmetic edits.
