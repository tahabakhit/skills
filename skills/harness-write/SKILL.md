---
name: harness-write
description: Write or revise agent instructions in skills, AGENTS.md, CLAUDE.md and linked guidance. Skip human-facing guides and tool design.
---

# Write documents agents follow

Name the decision that should change. Read the draft with only the context
available at that decision. If the agent never sees the rule, fix discovery
or placement before rewriting it. If a tool hides the result or must enforce
an invariant, change the tool rather than adding a reminder.

- For skill names, invocation and packaging use [Skills](references/skills.md).
- For scope, precedence and verification use [Acceptance criteria](references/acceptance.md).

Keep session-wide constraints in standing instructions. Put a project
convention where it applies and link occasional procedures from the point
of need. Preserve the reason for a surprising rule, its exception and the
preferred action. Refer to the source of changing facts such as CLI options.

Replace vague completion language with an observable result. For example,
“every changed model has a verdict” permits different valid work orders.
Keep a required sequence when a later action depends on evidence or approval.

Check the change against a plausible failure and a neighboring task that
should stay unaffected. Compare deletion with revision when the instruction
repeats existing guidance. Distinguish wording checks from measured behavior.

For durable findings and changes follow the [workspace handoff](references/workspace.md).
