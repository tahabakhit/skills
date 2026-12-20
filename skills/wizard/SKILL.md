---
name: wizard
description: On explicit invocation, generate an interactive Bash walkthrough for manual setup, provisioning or migration.
disable-model-invocation: true
---

# Build a guided Bash script

Use [template.sh](template.sh) for the interface. Keep everything above
the STAGES marker intact. A one-off wizard belongs in a scratch location.
Use a project path and README link when the user wants repeatable setup.
Commit only on request.

## Design the handoffs

Trace the starting state, desired result and steps that require a human.
Use examples, config and workflows to identify required names without
printing secret values. Account for inherited and platform-provided values.
For each input establish where to obtain it, whether it is secret and
exactly where it belongs. A CI reference alone does not authorize a write.

Verify uncertain dashboard paths against current documentation. Resolve
ambiguous accounts, repositories, environments or irreversible actions
before encoding them. Avoid inventing UI labels or commands.

## Author the stages

Replace the example inside `run_wizard`. Keep the final invocation, call
`finish` and set `TOTAL_STAGES` to the actual stage count. Order stages by
dependency. Each `stage` clears the screen, so keep the instructions for
one task together. Use `open_url` before asking for a dashboard value,
`say` or `step` for directions and `pause` for manual handoffs.

- Use `ask` for public inputs and `ask_secret` for secrets. Check required
  values before writing. Never embed credentials or echo them in summaries.
- Use `write_env` only for intended local values. Confirm the destination
  and its permissions, including any symlink target.
- For a CI-only secret use `ENV_FILE=/dev/null ask_secret KEY "Prompt"`
  to avoid local defaults. Use `set_secret` or `set_var` only for approved
  repository-level destinations. Verify the effective GitHub repository.
- Guard irreversible actions with `confirm` and make refusal skip or stop
  the action. On a rerun, check whether a completed migration can be repeated.

For macOS system Bash, avoid Bash 4+ features in stages.
Run `bash -n`, use ShellCheck when available and make the script executable.
Trace each input to its destinations and check the refusal and retry paths.
Leave browser interaction and live writes to the person running the script.
Give the run command and any prerequisites.
