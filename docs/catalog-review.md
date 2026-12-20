# Catalog review, 2026-12-18

The goal is better decisions, correct scope and verifiable outcomes across
clients. The changes below address identifiable ambiguities and failure
paths. Their effect on model performance remains unmeasured.

## Evidence and limits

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

## Decisions changed in this revision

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

## Full rewrite after the initial review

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

## What to measure next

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
