# Test an instruction change

Use `harness-eval` when available to plan controlled comparisons. Its
`scripts/run-trial` measures selection signals, not outcomes. Inspect the
client's actual list first: a name-only listing cannot test descriptions.
Distinguish a native command from a same-named custom skill.

Bring a missed trial back here to diagnose it:

- Read a Pi session or a Codex `exec --json` stream with the `trace`
  subcommand in [skill audit](skill-audit.md).
- A missing file read alone proves nothing when the client injects the skill
  text. With neither the captured prompt nor a successful read, leave loading
  unknown.
- If the task fails in every arm, inspect the fixture and the environment
  before the skill.
