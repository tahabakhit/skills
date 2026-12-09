# Baseline for a new repository

## Files

| File | Contents |
| --- | --- |
| `README.md` | What the project is, how to install or run it, how to run the checks. Short. |
| `AGENTS.md` | Only what an agent would otherwise get wrong: the exact check and build commands, where things live, and rules that aren't visible in the code. Start under 30 lines; add a line when an agent makes the same mistake twice and a linter or test can't prevent it. |
| `CLAUDE.md` | The single line `@AGENTS.md`. |
| `.gitignore` | The language's standard ignores plus `.env*` and local editor state. |
| `LICENSE` | MIT with "Copyright (c) Taha Bakhit", for public repositories. |
| `mise.toml` | Pinned versions of every tool the checks need, plus a `check` task. |
| `.github/workflows/check.yml` | Runs `mise run check` on pull requests. |

Add a glossary, ADRs, Renovate, release automation or containers only when the
project needs them now.

## The check task

`mise run check` is the one command for local runs, the Git hook and CI. It
runs the formatter in check mode, the linter, the tests and a
`gitleaks` scan:

```toml
[tools]
gitleaks = "<current version>"

[tasks.check]
run = [
  "<formatter --check>",
  "<linter>",
  "<tests>",
  "gitleaks git --redact",
]
```

Pin the current release of each tool; look the versions up rather than
guessing. Run the same task before each commit:

```sh
git config --local hooks.preCommitCommand 'mise run check'
```

## CI workflow

```yaml
name: Check
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@<pinned commit SHA> # vX
        with:
          persist-credentials: false
      - uses: jdx/mise-action@<pinned commit SHA> # vX
      - run: mise run check
```

Pin actions to full commit SHAs with the version in a comment.

## Repository settings

```sh
gh repo edit tahabakhit/<name> --enable-squash-merge --enable-merge-commit=false \
  --enable-rebase-merge=false --delete-branch-on-merge --enable-auto-merge
```

After the first CI run, require the `check` job on `main` (branch protection
or a ruleset), so PRs merge with squash auto-merge once it passes.
