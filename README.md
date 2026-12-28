# Agent skills

Independent [Agent Skills](https://agentskills.io/) for software development
and system administration. Each directory contains a `SKILL.md`, its license
and any scripts or references it needs. You can install one without the rest.

## Catalog

| Area | Skill | Invocation | Use it to |
| --- | --- | --- | --- |
| Knowledge | [documentation](skills/documentation/SKILL.md) | Automatic | Write and maintain READMEs, guides, architecture docs, glossaries and ADRs |
| Knowledge | [research](skills/research/SKILL.md) | Automatic | Verify external claims against primary sources and cite version-specific evidence |
| Engineering | [architecture](skills/architecture/SKILL.md) | Command-only | Rank structural changes or choose a module boundary from caller evidence |
| Engineering | [code-review](skills/code-review/SKILL.md) | User intent | Review a patch for regressions without editing it |
| Engineering | [simplify](skills/simplify/SKILL.md) | User intent | Simplify changed code without altering behavior |
| Automation | [walkthrough](skills/walkthrough/SKILL.md) | User intent | Guide manual setup, combine user and agent steps, or generate a Bash script |
| Environment | [environment](skills/environment/SKILL.md) | Automatic | Maintain local machine context and troubleshoot Linux, macOS and Windows |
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
`architecture` to locate conflicting retry rules or compare writer interfaces.
Use `documentation` to record the agreed policy.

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
npx skills add tahabakhit/skills --global --agent pi --skill documentation
```

For another client, change the agent name or copy the entire skill directory
into a location the client discovers. Restart or reload the client and check
its skill list. When updating a manual installation, remove superseded copies
from the same installation scope to avoid duplicate triggers.

`environment` replaces `linux`, `macos` and the combined desktop preview.
Its [machine context guide](skills/environment/references/machine.md) separates
refreshable observations from local decisions. Reinstalling the skill does not
replace those files.

## Use

Ask for a task in plain language, or invoke a skill directly if your client
supports it. Pi uses `/skill:name`, not `/name`:

```text
/skill:harness-research Check provider changelogs since our last review.
/skill:harness-eval Plan a controlled comparison of two routing descriptions.
/skill:harness-design Design a retry-safe tool for publishing exports.
/skill:harness-audit Which tools failed most in this project over the last 7 days?
/skill:harness-write Tighten this AGENTS.md so the agent stops skipping the test step.
/skill:walkthrough Walk me through setting up OAuth from an SSH session.
/skill:architecture Trace retry handling across the CLI and scheduler.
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

Replace `wizard` with `walkthrough`. Ask in plain language or use
`/skill:walkthrough`. For a generated script, preview with `--plan`,
use `--remote` to avoid local browser launches, and `--resume` to recheck
state after interruption. Existing scripts are standalone; regenerate them
to use the new stage interface.

Install `documentation` in place of `domain` for project docs,
including terminology and decisions. Remove the old copy after upgrading.
Install `architecture` in place of `code-design` and `code-architecture`.
Remove superseded copies, including the old `design` preview, and refresh
any earlier `architecture` preview. Interface design now requires explicit
invocation too.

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
