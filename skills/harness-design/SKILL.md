---
name: harness-design
description: Design or revise agent tools, instruction boundaries, extensions, prompt caching, memory, compaction, delegation, autonomy and rollout plans. Skip retrospective session analysis and configuration audits.
---

# Design the agent's working environment

Start with a concrete decision the agent or user must make. Identify the
client, supported versions and the information available at that moment.
Sketch the smallest successful interaction and one failure before adding
a new interface.

| Design question | Reference |
| --- | --- |
| Should this be a tool, command, skill or extension? | [Tool design](references/tools/design.md) |
| How should arguments, defaults and recovery work? | [Tool contracts](references/tools/contracts.md) |
| What should edits, long output and timed-out jobs return? | [Execution feedback](references/tools/execution.md) |
| How should a Pi extension register and manage state? | [Pi lifecycle](references/tools/pi.md) |
| What belongs in context, memory or a checkpoint across models? | [Context and adaptation](references/context.md) |
| When should workers delegate, recover or stop? | [Orchestration](references/orchestration.md) |
| How should a change ship or roll back? | [Deployment](references/deployment.md) |
| How can prompt construction preserve reusable context? | [Prompt caching](references/prompt-caching.md) |

Put invariant checks and authorization in the implementation. Use tool
descriptions for selection, field descriptions for input choices and
skills for procedures needed only on some tasks. Reserve always-loaded
instructions for constraints that apply across the session.

Show the proposed interaction from the caller's perspective. Check that
a failed operation reveals what changed and whether retrying is safe.
For example, after a timed-out publish, let the caller check for a
completed result before requesting another write. Preserve user control
over consequential changes. Design advice alone does not authorize edits.

For durable findings and changes follow the [workspace handoff](references/workspace.md).
