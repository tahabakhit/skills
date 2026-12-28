# Migrating from harness

Replace the old `harness` directory in the same installation scope. Install
only the skills you use, reload the client and verify the active names. The
five replacements are independent, not steps in a required workflow.

- [harness-audit](../skills/harness-audit/SKILL.md): investigate a setup,
  past session, deployment, tool failure or missed skill.
- [harness-design](../skills/harness-design/SKILL.md): choose a tool,
  extension, context strategy, instruction boundary or rollout.
- [harness-write](../skills/harness-write/SKILL.md): write the actual skill,
  repository instructions or other guidance for agents.
- [harness-eval](../skills/harness-eval/SKILL.md): compare variants. The
  routing runner moved here from `harness-write`.
- [harness-research](../skills/harness-research/SKILL.md): follow releases,
  maintain a watchlist or survey external evidence about agent systems.

The [audit reports](../skills/harness-audit/references/skill-audit.md)
use Python 3.11+ and its standard library. The Pi history script also works
with Python 3.10. Use Python 3.14+ with `compression.zstd` for compressed
Codex rollouts. No reports are sent to a service. Keep the project and time
scope narrow. No Pi extension, separate binary or automatic settings repair
is required. The former standalone tool's snapshot acknowledgements and
settings repair are outside this workflow.

The [staged review exercise](../tests/outcomes.md) checks the result of
a review independently of how the client invoked it.
