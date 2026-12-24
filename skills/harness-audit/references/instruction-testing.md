# Test an instruction change

Run controlled trials with `harness-eval` when installed. Its routing reference holds the
comparison table, the selection cases, isolation and scoring, and
`scripts/run-trial` runs them headless on Claude Code and Pi.

Bring a missed trial back here to diagnose it:

- Read a Pi session or a Codex `exec --json` stream with the `trace`
  subcommand in [skill audit](skill-audit.md).
- A missing file read alone proves nothing when the client injects the skill
  text. With neither the captured prompt nor a successful read, leave loading
  unknown.
- If the task fails in every arm, inspect the fixture and the environment
  before the skill.
