---
name: new-repo
description: Create a new project repository with the user's standard setup - README, short AGENTS.md, pinned tools and one check command, CI, secret scanning and the PR workflow - and nothing else. Use when the user wants to start, scaffold or bootstrap a new project or repository, or bring a bare repository up to the same baseline.
---

# Start a new repository

Set up only what the project uses now. Every file you add is something the
user has to maintain; leave out anything that waits for a later need.

## 1. Settle the project first

You need: the name, a one-sentence purpose, the language or stack, public or
private, and the license (MIT for public repositories unless the user says
otherwise). Infer what you can from the conversation and ask the rest in one
round, each with a recommendation. For standalone tools, recommend Go or Rust.
If the purpose or design is still open, use the `grill` skill before
scaffolding, and keep its `GLOSSARY.md` in the new repository.

## 2. Create the repository

- Check that `~/repos/tahabakhit/<name>` and the GitHub repository don't exist
  yet. Never overwrite an existing checkout.
- Start from the language's own tool where one exists (`cargo new`,
  `go mod init`, `uv init`, `npm init`) rather than hand-writing its files.
- Add the baseline files in [baseline](references/baseline.md).
- Create it on GitHub with `gh repo create tahabakhit/<name> --source . --push`
  and `--private` or `--public`, then apply the repository settings in the
  baseline.

## 3. Verify

- `mise install` and `mise run check` pass from a fresh clone.
- `gitleaks git` finds nothing.
- Open a small PR, such as the README, and confirm CI runs and passes; merge it
  with squash.
- Report the repository URL, the check command, and anything left out on
  purpose.

For an existing repository, compare it with the baseline and propose only the
missing pieces; don't replace files the project already has.
