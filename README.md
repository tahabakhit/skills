# Agent skills

Independent [Agent Skills](https://agentskills.io/) for software development
and system administration. Each directory contains a `SKILL.md`, its license
and any scripts or references it needs. You can install one without the rest.

## Catalog

| Area | Skill | Invocation | Use it to |
| --- | --- | --- | --- |
| Planning | [brainstorm](skills/brainstorm/SKILL.md) | User intent | Explore alternatives or stress-test a plan together |
| Knowledge | [documentation](skills/documentation/SKILL.md) | Automatic | Write and maintain READMEs, guides, architecture docs, glossaries and ADRs |
| Knowledge | [research](skills/research/SKILL.md) | Automatic | Verify external claims against primary sources and cite version-specific evidence |
| Engineering | [scaffold](skills/scaffold/SKILL.md) | Automatic | Bootstrap a project with a repeatable check |
| Engineering | [code-design](skills/code-design/SKILL.md) | Automatic | Compare interfaces and test a specific module through its callers |
| Engineering | [code-architecture](skills/code-architecture/SKILL.md) | Command-only | Rank structural improvements across a codebase or subsystem |
| Engineering | [code-review](skills/code-review/SKILL.md) | User intent | Review a patch for regressions without editing it |
| Engineering | [simplify](skills/simplify/SKILL.md) | User intent | Simplify changed code without altering behavior |
| Automation | [wizard](skills/wizard/SKILL.md) | Command-only | Generate an interactive Bash walkthrough for manual steps |
| Environment | [linux](skills/linux/SKILL.md) | Automatic | Troubleshoot Linux systems and build packages |
| Environment | [macos](skills/macos/SKILL.md) | Automatic | Diagnose and administer macOS systems |
| Environment | [chezmoi](skills/chezmoi/SKILL.md) | Automatic | Manage dotfiles and diagnose configuration drift |
| Agents | [harness-research](skills/harness-research/SKILL.md) | Automatic | Track client releases, model and API changes, papers and community signals |
| Agents | [harness-eval](skills/harness-eval/SKILL.md) | Automatic | Compare agent behavior and run routing or regression trials |
| Agents | [harness-design](skills/harness-design/SKILL.md) | Automatic | Design agent tools, extensions, memory, delegation and rollouts |
| Agents | [harness-audit](skills/harness-audit/SKILL.md) | Automatic | Diagnose agent setups, sessions, tool usage and skill behavior across harnesses |
| Agents | [harness-write](skills/harness-write/SKILL.md) | Automatic | Author skills, AGENTS.md files and other documents that agents read |

**Automatic** skills can apply when the task needs them. **User intent**
skills wait for a request in plain language. Both are visible to the model;
their descriptions guide selection. **Command-only** skills are hidden from
Pi's automatic selection and require `/skill:name`.

These are independent tools, not a pipeline. For example, use
`code-architecture` to find where retry policy is duplicated, `documentation` to
record the agreed retry policy, or `code-design` to choose the writer's
interface. None of these starts a review or edits code by default.

## What belongs here

A skill should change a decision on a real task. Prefer a script for repeatable
work, a short procedure for a common failure, or a reference for details that
are easy to get wrong. If removing a paragraph would not change the outcome,
leave it out.

## Install

With the [skills CLI](https://github.com/vercel-labs/skills), list the catalog
or install a single skill for Pi across projects:

```sh
npx skills add tahabakhit/skills --list
npx skills add tahabakhit/skills --global --agent pi --skill scaffold
```

For another client, change the agent name or copy the entire skill directory
into a location the client discovers. Restart or reload the client and check
its skill list. When updating a manual installation, remove superseded copies
from the same installation scope to avoid duplicate triggers.

## Use

Ask for a task in plain language, or invoke a skill directly if your client
supports it. Pi uses `/skill:name`, not `/name`:

```text
/skill:harness-research Check provider changelogs since our last review.
/skill:harness-eval Plan a controlled comparison of two routing descriptions.
/skill:harness-design Design a retry-safe tool for publishing exports.
/skill:harness-audit Which tools failed most in this project over the last 7 days?
/skill:harness-write Tighten this AGENTS.md so the agent stops skipping the test step.
/skill:code-architecture Trace retry handling across the CLI and scheduler.
/skill:scaffold Create a local Python CLI project with pytest.
/skill:code-review --staged
/skill:simplify --ref=HEAD~1 -- src/parser.ts
```

[Session analysis](skills/harness-audit/references/session-analysis.md) uses
the target harness’s available evidence. The optional Pi helper runs
locally with Python 3.10+ and no dependencies. To try it from a checkout,
run `python3 skills/harness-audit/scripts/sessions.py --help`. Run its isolated
tests with `python3 tests/test_sessions.py`.

The `harness-eval` trial runner needs POSIX `sh`, `jq` and `perl`. Check its
adapters offline with `sh skills/harness-eval/scripts/selftest`.

The bundled setup, trace and native Codex reports use Python 3.11+ without
third-party dependencies. Run `python3 skills/harness-audit/scripts/audit.py --help`.

For upgrades from `harness-write`, install `harness-eval` for the trial runner.
The five harness skills work independently. They share [handoff conventions](skills/harness-research/references/workspace.md)
under `~/.agents/harness/` for personal work or `.agents/harness/` at the project
root for project work. Start with a release review or local audit. No background
monitor or automatic upgrade is installed.

For the former `harness` skill, see the [migration guide](docs/audit.md).

When upgrading, replace `grill` with `brainstorm` (which still recognizes
“grill me”). Install `documentation` in place of `domain` for project docs,
including terminology and decisions. Remove the old copy after upgrading.
If you tried the preview names `design` or `architecture`, replace those
copies with `code-design` and `code-architecture`.

The two diff helpers require Git and a POSIX shell. By default they compare
tracked files with HEAD. Use `--staged` for the index or `--ref=REV` for a
different base. Review reports findings; simplify can edit the working tree.

## Check the catalog

Run `python3 tests/test_catalog.py` with Python 3.10+ and PyYAML to check
metadata, licenses, local links, catalog entries and prompt coverage.
The [trigger cases](tests/triggers.md) are separate manual checks of
model behavior. Installing a skill does not require the test dependencies.

See the [repository license](LICENSE) and the notices in each skill directory.

## Improve a skill

Use the [skill audit](skills/harness-audit/references/skill-audit.md) to diagnose
selection and execution separately. Pair the [trigger cases](tests/triggers.md)
with [outcome checks](tests/outcomes.md). Run the offline suite with
`python3 -B -m unittest discover -s tests`.

See the [December catalog review](docs/catalog-review.md) for the changes,
evidence and open questions, and the [cross-harness audit design](docs/audit.md)
for standalone Pi and Codex diagnostics through harness-audit.
