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
the base. For a branch review use the merge base, not the tip of the target
branch. No output means no changes in scope; don't fall back to another commit.
Untracked files are excluded. Read explicitly requested new files separately
unless the request is staged-only.

1. Read the surrounding code and relevant tests. Only the added lines in
   each zero-context hunk are editable. In `+start,count`, omitted count
   means one and zero means none. Treat an explicitly requested new file
   as entirely added. Skip generated files, binaries and unresolved conflicts.
2. For staged work, compare the index with the working copy of each candidate.
   Skip files with unstaged changes and explain why. Edit the working copy
   only; never stage or discard changes.
3. Prefer deleting redundant work, flattening control flow or reusing an
   existing helper over introducing an abstraction. Preserve public contracts,
   evaluation order, side effects, errors and comments that explain intent.
   Leave clear code alone. Mention improvements needing a wider edit instead.
4. Compare the result with the starting patch, accounting for shifted lines.
   Run focused tests and report what changed, what passed and any gaps.
   If nothing is simpler, say so without making cosmetic edits.
