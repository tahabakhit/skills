# Audit a skill

Start with one decision the skill should improve. For example, a staged
review must find a regression hidden by an unstaged fix and leave both
copies alone. A file read or a persuasive answer cannot establish success.

## Locate the failure

| Observation | Check next |
| --- | --- |
| Missing from the active catalog | Inspect scope, trust, installation, invocation policy and truncation using the [setup audit](setup-audit.md). |
| Visible but missed or selected too often | Compare the description with its nearest competitor. Try a realistic paraphrase and a near miss. |
| Loaded after the decision | Inspect the timeline and when instructions became available. |
| Loaded in time but ineffective | Trace the wrong decision to ambiguous guidance, a missing fact, a conflicting rule, a broken helper or unavailable tools. |
| Correct result with excess work | Identify repeated checks, unnecessary questions or irrelevant references. Keep checks that catch distinct failures. |

Check injection evidence separately. A captured prompt containing the
skill establishes availability even without a read. If neither the prompt
nor a successful read is available, leave loading unknown.
Separate explicit invocation from automatic selection. A skill may be
useful on demand even if automatic selection hurts routine tasks.

## Gather only the evidence needed

For a source review, inspect the skill and its dependencies directly.
History is optional. For a supplied trace, follow the
[session evidence checks](session-analysis.md). The examples below are
optional shortcuts for two specific trace formats.
Use Python 3.11+ and resolve the path from the installed skill. The example
assumes the shared installation directory.

```sh
a="$HOME/.agents/skills/harness-audit/scripts/audit.py"
python3 "$a" trace pi code-review < pi-session.jsonl
python3 "$a" trace codex code-review < codex-exec.jsonl
```

Use one Pi session or Codex exec --json stream. A Codex rollout has a
different format. A simple shell read or Pi read shows an attempt.
Check its result. Shell pipelines, injection and tool wrappers can conceal
reads. Do not treat an empty report as evidence of a missed trigger.

## Native reports

Use [Pi session analysis](session-analysis.md) for Pi history. For static
setup or native Codex usage, choose one report from the affected directory.

```sh
a="$HOME/.agents/skills/harness-audit/scripts/audit.py"
python3 "$a" setup pi
python3 "$a" setup codex
python3 "$a" sessions --cwd . --since 7d
```

Setup counts candidates and duplicate directory names. Check the client's
actual discovery rules before inferring conflicts. Sessions reads local
Codex rollout headers and filters activity by exact project and time.
`--until` sets an exclusive end. Only use `--all-projects` when requested.
Python 3.14+ with `compression.zstd` streams `.jsonl.zst` files; otherwise
`unsupported_archives` counts skipped archives. A matching plain file takes
precedence. `compressed_sessions` counts active compressed rollouts only.
Check skipped records, unknown outcomes and [usage limits](usage.md).
Keep logs private. Never broaden an empty scope silently.

## Decide what to change

Use [controlled trials](instruction-testing.md) to compare the same task
without the target skill, with the current version and with one revision.
Keep unrelated skills fixed. For explicit commands, compare the underlying
natural request without the skill and test command wiring separately.
If the task fails in every arm, inspect the fixture and environment first.

Report the observed failure, evidence, competing explanation, smallest
change and a regression case. Options include fixing a tool, separating
workflows, changing selection, adding a missing constraint or example,
removing a redundant step, or keeping the current behavior. Preserve user
preferences even if a model happens to follow them unaided in one trial.
