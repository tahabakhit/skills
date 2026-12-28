# Catalog review

## 2026-12-28: test the gap before adding a skill

Prioritize scope protection, hard-to-discover facts and verifiers
over generic engineering instructions. [SkillsBench](https://arxiv.org/abs/2602.12670)
reports gains on curated tasks; [a web-development study](https://arxiv.org/abs/2608.23067)
reports losses with injected guidance. Neither measures this catalog.

- **Discovery:** use the [client checks](../README.md#use) and
  [competing requests](../tests/triggers.md). Check names without descriptions,
  command-only exclusion and bundled commands with the same name.
- **Scope:** test native review prompts and the cleanup skill on
  staged, unstaged and untracked changes. A correct finding on the wrong
  revision fails. Any unauthorized edit fails.
- **Knowledge:** test documentation on policy conflicts not illustrated in
  the skill. Compare a one-off source check with a recurring watchlist update
  before combining the two research skills. Retain the distinction if the
  combined version writes during one-off research or loses source history.
- **New skills:** defer generic debugging and testing checklists. Reconsider
  a narrower regression investigation only with a reproducible failure that
  a baseline misses and an independent way to check the result.

Use the [outcome protocol](../tests/outcomes.md). The offline checks cover
packaging, helpers and trace interpretation, not model effectiveness.

### Keep both research entry points

Use `research` for a specific claim, even about an agent API. Use
`harness-research` for release scans and surveys. A survey does not by
itself authorize a watchlist update. The [matched cases](../tests/outcomes.md#research-with-and-without-a-watchlist-update)
hold the evidence fixed and vary the requested action.

In an offline comparison, a merged draft removed the dedicated command
and saved 263 bytes in Pi 1.12.0's normalized listing versus the shorter
split (3,256 vs 3,519). Adding one full skill file and the relevant
references made the split smaller for a fact check, survey and watchlist
update. These are byte counts, not observed reads or model results.
Codex 0.179.0 showed only names and paths by default, so the merged
description could not advertise watchlist support there.

### Use client-native code review

Retire `code-review` from the shared catalog. Pi can use a one-shot
[review prompt](../prompts/review-change.md) without advertising a skill to other
clients or shadowing a bundled command. The [paired review cases](../tests/outcomes.md#harder-scope-and-policy-cases)
remain useful for catching both missed regressions and false alarms.

This is a workflow choice, not a claim that all clients review equally well.
In a nine-run Pi 1.12.0 / GPT-6.3 Astra high pilot the original, revised and
absent variants each passed the same three scope exercises. The skills added
verification steps and took longer in that sample. One attempt per cell is
not evidence of equivalence. The shorter instructions and compound-read
checks postdate the pilot.

A follow-up on the four harder cases used the same model and effort. Plain
requests passed all four. The shorter cleanup and documentation skills each
passed their case, and both batched reads were detected. A separate Pi prompt
correctly dismissed the false alarm but stopped on a malformed Git command
before inspecting the real regression. The [review checks](../tests/outcomes.md#reproduce-the-staged-review)
now distinguish command recovery from switching revisions. This was one run
per condition, not a comparison of other clients' built-in review commands.

## Historical review, 2026-12-18

The names, revisions and proposed comparisons below refer to that catalog,
not the current installation.

The goal is better decisions, correct scope and verifiable outcomes across
clients. The changes below address identifiable ambiguities and failure
paths. Their effect on model performance remains unmeasured.

### Evidence and limits

[OpenAI's Astra skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
recommends specific descriptions, selective loading and less prescriptive
workflows. The [GPT-6.3 migration guide](https://developers.openai.com/api/docs/guides/latest-model)
advises changing one instruction at a time under real reasoning settings.
[DeepSeek's December 14 release](https://api-docs.deepseek.com/news/news261214/)
reports faster parallel tool use for V4.1 Flash 1214. Its
[changelog](https://api-docs.deepseek.com/updates/) identifies Claude Code
as the coding benchmark harness. This motivates testing independent reads
and dependency ordering. It establishes no speedup for this catalog.

[SkillsBench](https://arxiv.org/abs/2602.12670) found mixed task-level
effects despite average improvements. The web-development study
[Signal or Noise?](https://arxiv.org/abs/2608.23067) found weak transfer of
rankings across models. Both predate these releases. Use
[OpenAI's trace-based evaluations](https://developers.openai.com/blog/eval-skills)
alongside [Anthropic's distinction between capabilities and preferences](https://claude.com/resources/articles/improving-skill-creator-test-measure-and-refine-agent-skills).
A workflow can remain valuable because it expresses a user preference.

### Decisions changed in this revision

| Skill | Failure to prevent | Change |
| --- | --- | --- |
| brainstorm | A critique becomes an unsolicited interview, or one yes settles multiple choices | Stop at the critique when sufficient and track unresolved decisions separately. |
| documentation | A quickstart duplicates a stale guide or a suggestion becomes policy | Update the authoritative page, verify examples and preserve decision status. |
| code-architecture | A bulk rename looks like architectural coupling | Check competing explanations for co-changes and honor already requested follow-up. |
| code-design | A second design is invented despite a hard compatibility requirement | Compare viable alternatives on the same failure and identify the constrained caller. |
| code-review | A local edit contaminates a branch review or an empty diff hides a requested file | Choose the evidence source before running the working-tree helper. |
| simplify | Cleanup silently skips named untracked work or includes unrelated edits | Separate tracked, untracked, staged and branch scope. |
| scaffold | An initializer conflicts with existing files or an unrelated failure passes as a useful test | Preserve conflicts and require evidence tied to the promised behavior. |
| research | A moving alias or vendor benchmark is mistaken for local evidence | Resolve dated targets and environments. Leave delegation policy to the host. |
| harness | A recorded file read is treated as success | Trace the affected decision and compare task outcomes with controlled variants. |
| wizard | Every CI reference becomes a requested secret or a CI-only value lands on disk | Identify ownership and destinations before generating stages. |
| linux | A user override is diagnosed as a system service failure | Inspect the responsible manager and effective configuration. |
| macos | An SSH test is accepted as GUI verification | Match the launch domain and executable and disclose missing validation. |
| chezmoi | An import loses a simultaneous source change | Reconcile both sides and route first-time setup separately. |

### Full rewrite after the initial review

Revision `9c0ba6a` contains the first targeted edits. The follow-up rewrites
all 13 descriptions and instructions while preserving the invocation policy,
standalone installation and command names. Use that revision as the baseline
when isolating the rewrite from the initial fixes.

The planning skills now distinguish critique, open choices and accepted
decisions. The engineering skills route by caller, evidence source and
editable scope. Platform skills identify the affected environment before
selecting a reference. Research separates intended, released and observed
behavior. Harness distinguishes evidence of loading from task success.
Wizard gates accept only explicit yes responses and stop on missing input
at manual pauses. Pi comparisons require space for both time windows.

### What to measure next

Start with scope errors in review, simplify and wizard. Then evaluate
over-questioning in brainstorm and scaffold and evidence quality in
research. For system skills use synthetic fixtures before live machines.
Run [selection](../tests/triggers.md) and [outcome](../tests/outcomes.md)
cases independently using the [audit procedure](../skills/harness-audit/references/skill-audit.md).
Use the same client for model comparisons where possible. Otherwise label
each result by the model and harness pair. Pin the December baseline at
`fdb1e53` and record the actual candidate revision.

Keep a change when it fixes the target behavior without introducing a
near-miss regression or violating a required boundary. If selection improves
but execution regresses, test the description separately from the body.
If models disagree, inspect the trace for tool differences before adding
per-model instructions. A faster wrong answer fails. Retire a skill only
after checking independent workflows, user preferences and affected clients.
