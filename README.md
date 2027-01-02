# Agent Skills

Each [Agent Skill](https://agentskills.io/) under `skills/` includes its own
instructions and license. For Delivery skills, check the [companion skills](#pull-request-workflows)
before installing individual entries.

For this repository's [personal setup](#personal-profile), use the sync script.
The catalog below describes the unmodified packages.

## Skill catalog

| Area | Skill | Invocation | Use it to |
| --- | --- | --- | --- |
| Learning | [mentor](skills/mentor/SKILL.md) | User intent | Coach a learner through an exercise without solving it for them |
| Knowledge | [documentation](skills/documentation/SKILL.md) | Automatic | Edit prose for clarity and maintain guides, READMEs, architecture docs, glossaries and ADRs |
| Knowledge | [research](skills/research/SKILL.md) | Automatic | Verify external claims, cite version-specific evidence and distinguish switching costs from familiarity |
| Engineering | [architecture](skills/architecture/SKILL.md) | Command-only | Rank structural changes or choose a module boundary from caller evidence |
| Engineering | [simplify](skills/simplify/SKILL.md) | User intent | Simplify changed code without altering behavior |
| Delivery | [full-send](skills/full-send/SKILL.md) | User intent | Take a change through verification, review and merge |
| Delivery | [full-stop](skills/full-stop/SKILL.md) | User intent | Prepare a mergeable PR and leave it open |
| Delivery | [council](skills/council/SKILL.md) | User intent | Compare independent reviews from three providers |
| Delivery | [sol-loop](skills/sol-loop/SKILL.md) | User intent | Iterate on a review with a second model |
| Delivery | [file-pr](skills/file-pr/SKILL.md) | User intent | Open a PR with the problem, fix and verification evidence |
| Delivery | [takeover](skills/takeover/SKILL.md) | User intent | Finish inherited work while preserving contributor credit |
| Delivery | [babysit-pr](skills/babysit-pr/SKILL.md) | User intent | Monitor CI and reviews and address verified findings |
| Delivery | [modernize](skills/modernize/SKILL.md) | User intent | Decide whether an old PR needs a rebase, rewrite or retirement |
| Delivery | [catch-up](skills/catch-up/SKILL.md) | User intent | Reassess an old thread and update or retire its work |
| Delivery | [leaving-pr-comments](skills/leaving-pr-comments/SKILL.md) | Automatic | Format and verify agent-authored GitHub replies |
| Publishing | [canvi](skills/canvi/SKILL.md) | Automatic | Publish private deliverables in opted-in projects, continue Canvi pages and review feedback |
| Publishing | [canvi-deploy](skills/canvi-deploy/SKILL.md) | User intent | Set up or repair Canvi hosts and clients |
| Automation | [walkthrough](skills/walkthrough/SKILL.md) | User intent | Guide manual setup, combine user and agent steps, or generate a Bash script |
| Environment | [environment](skills/environment/SKILL.md) | Automatic | Manage dotfiles with chezmoi, maintain machine context and troubleshoot Linux, macOS and Windows |
| Agents | [harness-research](skills/harness-research/SKILL.md) | Automatic | Monitor agent releases and survey studies and field reports |
| Agents | [harness-eval](skills/harness-eval/SKILL.md) | Automatic | Compare agent behavior and run routing or regression trials |
| Agents | [harness-design](skills/harness-design/SKILL.md) | Automatic | Design agent tools, extensions, memory, delegation and rollouts |
| Agents | [harness-audit](skills/harness-audit/SKILL.md) | Automatic | Diagnose agent setups, sessions, tool usage and skill behavior across harnesses |
| Agents | [harness-write](skills/harness-write/SKILL.md) | Automatic | Author skills, AGENTS.md files and other documents that agents read |

**Automatic** skills apply when the task needs them. **User intent** skills
wait for a plain-language request. This distinction is guidance, not an
access control. **Command-only** skills require explicit invocation on
clients that honor their policy.

Outside the Delivery group, skills work independently. For example, use
`architecture` to locate conflicting retry rules or compare writer interfaces.
Use `documentation` to record the agreed policy.

## Personal profile

Use Python 3.10+ from a trusted checkout. Review the [catch-up behavior](profiles/personal/catch-up.md) first.

```sh
git pull --ff-only
python3 profiles/personal/sync.py --check
python3 profiles/personal/sync.py
python3 profiles/personal/sync.py --check
```

The first check lists drift and exits 1 if changes are needed. Repeat these steps
on each machine after updates. The script installs the catalog in `~/.agents/skills`,
links Claude skills and shares instructions across Codex and Claude. Pi
discovers skills separately. Sync leaves Pi’s instructions alone.
Existing client instruction paths must resolve to one file directly under `~/.agents`.
Fresh installs link clients to `~/.agents/AGENTS.md`, creating an empty file
if needed. Edit the shared file directly. Sync leaves its contents and any
legacy policy snapshot untouched. The [routing example](profiles/personal/personal-policy.md)
is optional.

The profile makes catch-up read-only. It sets command-only metadata for full-send,
full-stop, modernize, takeover, council and sol-loop alongside architecture. Clients
vary in enforcement. Request workflows deliberately. For example, use `$full-stop`
in Codex to prepare an open PR. Ordinary explanations and private reviews use the
shared guidance. The [work-loop guide](profiles/personal/work-loop.md) requires an
existing T3 workflow. The installer never starts it.

To customize personal harness handoffs, copy the [example policy](profiles/personal/harness-workspace.md)
to `~/.agents/harness/workspace-prefix.md` before syncing. The installer prepends
it to the installed harness references. Keep the private Canvi link and any
designated personal tracker in `~/.agents/harness/INDEX.md`. Without a designated
tracker, propose follow-ups in chat. Project-only work keeps its standard handoff.

Sync replaces managed skill folders, retires explain and work-loop-draft, and
removes this repository's managed entries from the global skills lockfile.
Use this script for subsequent updates. To keep a locally maintained package,
list its name in `~/.agents/harness/keep-local.txt`, one per line, before syncing.
The six workflow overrides and catch-up are required. Blood, Rex and T3 workflows
remain externally installed. Sync adds Claude links for them when present.

Replaced files and directories are saved under the printed backup path relative
to home. To roll back, compare with that backup and restore affected paths,
including the lockfile. Remove newly added links only if they still point to
the installed profile. Restart clients after changing discovery settings.

## Pull request workflows

The ten Delivery skills come from [tstack at b4260d8](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
by Theo Browne. Each includes its upstream MIT license. Install the set together
or include the dependencies below. All dependencies are in the catalog.

```sh
npx skills add tahabakhit/skills --global --skill full-send full-stop council sol-loop \
  file-pr takeover babysit-pr modernize catch-up leaving-pr-comments
```

- `full-send` uses `sol-loop`, `file-pr` and `babysit-pr`.
- `full-stop` follows the delivery workflow without merging. Include `full-send` and its dependencies.
- `takeover` uses `modernize`, `file-pr`, `babysit-pr` and `leaving-pr-comments`.
- `file-pr`, `babysit-pr`, `modernize` and `catch-up` use `leaving-pr-comments`.

**Before invoking:** `full-send` can merge. Even a closing “Full stop.” can
trigger a push or rebase. `catch-up` can close PRs and issues or force-push
with a lease. For a read-only summary, ask for one without those trigger phrases.

### Requirements and preferences

Authenticate the [GitHub CLI](https://cli.github.com/) and check with
`gh auth status`. Outside T3 Code, the [pr-wait helper](skills/babysit-pr/scripts/pr-wait)
needs `python3`. Check it with `skills/babysit-pr/scripts/pr-wait --help`
from this checkout. T3 Code uses its native PR watcher.

`council` and `sol-loop` need a harness that can delegate to the requested
models. T3 Code provides `delegate_task`. A council needs three different
providers; a Sol loop uses one reviewer at a time.

Keep model choices in your harness’s `AGENTS.md` or `CLAUDE.md`, outside
the imported directories. See [our starting preferences](AGENTS.md).
Installing skills does not install this repository’s instructions. If you
already have the upstream copies, use one source per skill to avoid duplicate
triggers. Check the source with `npx skills list -g` after installation.

## What belongs here

A skill should change a decision on a real task. Prefer a script for repeatable
work, a short procedure for a common failure, or a reference for details that
are easy to get wrong. If removing a paragraph would not change the outcome,
leave it out.

## Install

The Canvi skills load the official guides from the [Canvi CLI](https://github.com/sybil-solutions/canvi)
with `canvi skill` and `canvi skill deploy`. They don't install the CLI.
The optional `canvi-agent` helper checks revisions when editing files and replying
to feedback. Without it, keep edits as drafts until a revision-checked writer
is available. Automatic publishing requires project opt-in or a user request.
If Canvi already installed its own skills, keep only one copy of each name.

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

`environment` replaces `chezmoi`, `linux`, `macos` and the combined desktop
preview. For managed dotfiles, use [the chezmoi section](skills/environment/SKILL.md#chezmoi)
or switch saved Pi commands from `/skill:chezmoi` to `/skill:environment`.
Verify the new entry point before removing the old installation. The
[machine context guide](skills/environment/references/machine.md) keeps local
notes separate from template data. Neither requires the other.

## Use

Ask in plain language or use the client's command. For example:

- **Pi:** `/skill:architecture`. Pi lists names and descriptions and hides
  command-only skills via `disable-model-invocation` in `SKILL.md`.
- **[Codex CLI](https://learn.chatgpt.com/docs/build-skills):** `$architecture`.
  From 0.176.0, the default initial list omits descriptions. Keep
  [agents/openai.yaml](skills/architecture/agents/openai.yaml) with the skill;
  it disables implicit invocation. A native [review](https://learn.chatgpt.com/docs/codex/cli)
  of uncommitted changes is not a staged-only review.
- **[Claude Code](https://code.claude.com/docs/en/skills):** `/architecture`.
  The client also [bundles](https://code.claude.com/docs/en/commands)
  `/code-review` and `/simplify`. Skip installing `simplify` here if you
  prefer the bundled command. A custom copy can shadow it; an `off` entry
  in `skillOverrides` can hide the name entirely.

Pi examples:

```text
/skill:harness-research Check provider changelogs since our last review.
/skill:harness-eval Plan a controlled comparison of two routing descriptions.
/skill:harness-design Design a retry-safe tool for publishing exports.
/skill:harness-audit Which tools failed most in this project over the last 7 days?
/skill:harness-write Tighten this AGENTS.md so the agent stops skipping the test step.
/skill:environment Explain why my managed shell config drifts. Do not apply changes.
/skill:walkthrough Walk me through setting up OAuth from an SSH session.
/skill:architecture Trace retry handling across the CLI and scheduler.
/skill:simplify --ref=HEAD~1 -- src/parser.ts
```

[Session analysis](skills/harness-audit/references/session-analysis.md) uses
the target harness’s available evidence. The optional Pi helper runs
locally with Python 3.10+ and no dependencies. To try it from a checkout,
run `python3 skills/harness-audit/scripts/sessions.py --help`. Run its isolated
tests with `python3 tests/test_sessions.py`.

For a single Pi trace, the optional [Blood feedback report](skills/harness-audit/references/trajectories.md#local-pi-feedback-report)
counts follow-up reads, failed edit episodes and nested errors without
printing session content. With Blood 0.0.25, Python 3.10+ and jq, run
`sh tests/harness-feedback.sh` to compare shared counters on a synthetic log.

The `harness-eval` trial runner needs Git, POSIX `sh`, `jq` 1.6+ and `perl`. Check its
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

`code-review` is no longer a shared skill. Remove old manual copies and
check for overrides hiding native review commands. Use the client's own
review workflow. For an index-only review, specify that both the diff and
its callers must come from the index, not the working tree.

`simplify` is for requested cleanup, not review. Its helper requires Git and
a POSIX shell. It compares tracked files with HEAD by default. Use `--staged`
for the index or `--ref=REV` for another base. Edits go to the working tree.

## Check the catalog

Run `python3 tests/test_catalog.py` with Python 3.10+ and PyYAML to check
metadata, licenses, local links and catalog entries.
The [trigger cases](tests/triggers.md) are separate manual checks of
model behavior. Installing a skill does not require the test dependencies.

See the [repository license](LICENSE) and notices in each skill directory.

## Improve a skill

Use the [skill audit](skills/harness-audit/references/skill-audit.md) to diagnose
selection and execution separately. Pair the [trigger cases](tests/triggers.md)
with [outcome checks](tests/outcomes.md). Run the offline suite with
`python3 -B -m unittest discover -s tests`. The optional template check uses
chezmoi on PATH and skips when it is unavailable.

See the [catalog review](docs/catalog-review.md) for the current priorities
and earlier decisions, and the [harness migration guide](docs/audit.md) for
standalone Pi and Codex diagnostics.

### Optional T3 delivery

After the personal profile, run `python3 profiles/personal/t3/install.py` on a T3 host with Workflows enabled. This separate opt-in installs the [routing skill](profiles/personal/t3/SKILL.md), workflow definitions and a launcher. It adds a marked routing block to shared instructions and leaves Pi instructions alone. Use `--check` for drift. The normal profile sync does not activate delivery.

From a registered checkout run `t3-deliver 'Implement the change and verify it'` for local work or add `--pr main` on a clean feature branch based on origin/main to open a PR. Neither merges. Use `--dry-run` to inspect inputs. The launcher uses `t3 workflow start deliver`. Standalone skills retain their own permissions and remain separate from the durable workflow. Installing the definitions never launches a job.
