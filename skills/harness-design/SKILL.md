---
name: harness-design
description: Design agent tools, extensions, context, memory, delegation and rollouts. Decide where a rule belongs; skip instruction drafting and session diagnosis.
---

# Design the agent's working environment

Start with a concrete decision the agent or user must make. Identify the
client, supported versions and the information available at that moment.
Check whether a native command already meets the requirement. Sketch the
smallest successful interaction and one failure before adding an interface.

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
