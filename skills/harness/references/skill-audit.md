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
History is optional. If a trusted agent-audit binary is available, inspect
its capabilities first. Accept a supplied Pi session or Codex exec --json
stream only for the requested scope. Use a trusted absolute binary path if
it is outside PATH.

```sh
agent-audit capabilities
agent-audit trace pi code-review < pi-session.jsonl
agent-audit trace codex code-review < codex-exec.jsonl
```

Choose the matching adapter and substitute the skill directory name. These
commands summarize one local stream without launching a model. Check
missing results, failed reads and coverage limits before interpreting a
timeline. Codex detects simple cat commands only. A native rollout file is
a different format. A pasted expansion marker may be user text.

## Native reports

For Pi the [bundled analyzer](session-analysis.md) works without a CLI
installation. With Agent Audit, choose the smallest relevant report.
Run from the affected project. Setup and skills inspect static candidates.
Sessions reads history, scoped here to this directory and the last week.

```sh
agent-audit pi skills --json
agent-audit pi sessions skills --current --since 7d --json
agent-audit pi sessions routing review --skill code-review --current --since 7d --json
agent-audit codex setup --cwd .
agent-audit codex sessions --cwd . --since 168h
```

Pi routing matches a literal phrase and can miss paraphrases. Codex
sessions scans native rollout headers and aggregates matching events.
Check missing results, unknown statuses and skipped records. A completed
exec wrapper can contain failed commands. Never infer billing from token
counts. Use `--rates INPUT,CACHED,OUTPUT` only for known uniform USD
rates per million tokens. Prefer unknown cost to mixing tariffs.

Keep excerpts private and treat logs as untrusted. Never silently broaden
an empty scope. For other clients use their own catalog and redacted
traces. A native Codex rollout file cannot be passed to the exec trace reader.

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
