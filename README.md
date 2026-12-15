# Agent skills

Independent [Agent Skills](https://agentskills.io/) for software development
and system administration. Each directory contains a `SKILL.md`, its license
and any scripts or references it needs. You can install one without the rest.

## Catalog

| Skill | Use it to |
| --- | --- |
| [architecture](skills/architecture/SKILL.md) | Rank structural improvements across a codebase or subsystem |
| [brainstorm](skills/brainstorm/SKILL.md) | Stress-test a plan together in rounds of questions |
| [chezmoi](skills/chezmoi/SKILL.md) | Manage dotfiles and diagnose configuration drift |
| [code-review](skills/code-review/SKILL.md) | Review a patch for regressions without editing it |
| [design](skills/design/SKILL.md) | Compare interfaces and test a specific module through its callers |
| [domain](skills/domain/SKILL.md) | Resolve project terminology, clarify rules and record decisions |
| [harness](skills/harness/SKILL.md) | Analyze Pi history, diagnose sessions, design tools and test instructions |
| [linux](skills/linux/SKILL.md) | Troubleshoot Linux systems and build packages |
| [macos](skills/macos/SKILL.md) | Diagnose and administer macOS systems |
| [scaffold](skills/scaffold/SKILL.md) | Initialize a repository with a repeatable check and setup instructions |
| [simplify](skills/simplify/SKILL.md) | Simplify changed lines while preserving behavior |
| [wizard](skills/wizard/SKILL.md) | Generate interactive Bash scripts for manual setup and migrations |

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
/skill:harness Which tools failed most in this project over the last 7 days?
/skill:architecture Trace retry handling across the CLI and scheduler.
/skill:scaffold Create a local Python CLI project with pytest.
/skill:code-review --staged
/skill:simplify --ref=HEAD~1 -- src/parser.ts
```

[Pi session analysis](skills/harness/references/session-analysis.md) runs
locally with Python 3.10+ and no dependencies. To try it from a checkout,
run `python3 skills/harness/scripts/sessions.py --help`. Run its isolated
tests with `python3 tests/test_sessions.py`.

In Pi, `architecture` is command-only because it can scan the whole project.
For a single interface, ask for a design comparison. Ask to brainstorm or
say “grill me” for an interview. The old `grill` command is now `brainstorm`;
install `domain` separately for project terminology and decision records.
Remove any old `grill` installation when upgrading.

The two diff helpers require Git and a POSIX shell. By default they compare
tracked files with HEAD. Use `--staged` for the index or `--ref=REV` for a
different base. Review reports findings; simplify can edit the working tree.

See the [repository license](LICENSE) and the notices in each skill directory.
