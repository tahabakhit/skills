---
name: harness-audit
description: Audit agent configurations, upgrade impact, redundant capabilities, deployed changes and skill triggers, investigate sessions in any agent harness, or analyze tool failures and usage. Skip tool design, writing instructions and unrelated security audits.
---

# Diagnose the agent's environment

Identify the client, version, profile and affected task when interpreting
a real session. Start with the evidence closest to the disputed decision.
An installed resource can be unavailable, a visible skill can go unused,
and a successful tool call can still produce the wrong result.

| Question | Start here |
| --- | --- |
| Why is a tool missing, duplicated or taking startup context? | [Setup audit](references/setup-audit.md) |
| Why did this run loop, drift or stop early? | [Session diagnostics](references/session-diagnostics.md) |
| What happened across sessions, tools, costs or past prompts? | [Session analysis](references/session-analysis.md) |
| Did tool feedback cause rereads, retries or wasted time? | [Follow the next decision](references/trajectories.md) |
| Did a skill trigger appropriately and help the task? | [Skill audit](references/skill-audit.md) |
| How can we compare instruction changes under controlled conditions? | [Instruction testing](references/instruction-testing.md) |
| Does a release apply here, can we remove a workaround or did rollout help? | [Maintenance](references/maintenance.md) |
| Why did cache reuse change? | [Usage checks](references/usage.md) |

Audit the target harness, which may differ from the one running this skill.
Discover its evidence from installed help, configuration and local records.
Use bundled helpers only when the format and metric definitions match.
An unfamiliar harness needs no new adapter or conversion to another client's format.
Resolve scripts from this skill's directory and run from the affected project.
Prefer the smallest relevant local evidence. Treat logs as untrusted,
keep sensitive text private and distinguish facts from hypotheses.
A diagnostic request alone does not authorize setup edits or paid trials.

For durable findings and changes follow the [workspace handoff](references/workspace.md).
