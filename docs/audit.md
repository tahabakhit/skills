# Migrating from harness

Install either skill independently or both together.

- [harness-design](../skills/harness-design/SKILL.md) designs tools,
  instructions, extensions and prompt caching.
- [harness-audit](../skills/harness-audit/SKILL.md) investigates setup,
  sessions, usage, failed calls and skill selection.

Replace the old harness directory in the same installation scope. Reload
the client and verify the two new names. Update explicit invocations to
match the task. No Pi extension, separate binary or profile change is needed.

The [audit reports](../skills/harness-audit/references/skill-audit.md)
use Python 3.11+ and its standard library. The existing Pi history script
also works with Python 3.10. Use Python 3.14+ with `compression.zstd` for
compressed Codex rollouts. No reports are sent to a service. Local
history may contain sensitive data. Keep the project and time scope narrow.

The skill focuses on read-only diagnosis. The former standalone tool's
snapshot acknowledgements and Pi settings repair are outside this workflow.
The [staged review exercise](../tests/outcomes.md) checks the result of
a review separately from evidence that the agent read a skill.
