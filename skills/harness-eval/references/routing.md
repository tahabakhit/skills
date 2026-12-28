# Test discovery separately from task success

## Pick the comparison

Inspect the actual client's skill list before changing a description. Some
profiles advertise only names and paths. Others shorten descriptions, inject
instructions directly or resolve a name to a bundled command.

| Question | Hold fixed | Change |
| --- | --- | --- |
| Is the task recognizable by name? | Name, body, competitors, client | Descriptions visible vs omitted |
| Does a description help? | Visible descriptions, other skills, body | One description |
| Does a rule help after loading? | Task, tools, verified loading | One instruction or example |
| Is it worth installing? | Task, client and rest of catalog | Native only, current, minimal or revised skill |

Compare explicit command wiring separately from natural requests. For a
command-only skill the same plain request should not select it. An injected
skill may have no read event. Check the captured prompt before judging it.

## Write cases

Use natural requests, close alternatives that should not select the skill,
and unrelated controls. Keep skill names out of implicit requests. Reserve
unseen paraphrases and different fixtures before tuning. Define the expected
outcome and a disqualifying side effect separately from selection.

Save one object per line. IDs must be unique ignoring ASCII case; use ASCII
letters, digits, dashes and underscores.

```json
{"id":"natural-1","expect":"hit","query":"I have 12 zebras and 3 are sick. Give me the line for the books."}
{"id":"near-1","expect":"miss","query":"Why do zebras have stripes?"}
```

## Run an isolated trial

Agree on model access, runs and budget first. `scripts/run-trial` needs
Git, POSIX `sh`, `jq` (1.6+) and `perl`. Use a disposable client profile
without live credentials for external actions. The working directory is not
a security boundary. Use fresh output directories and keep transcripts private.

```sh
scripts/run-trial -n 3 claude path/to/skill cases.jsonl
scripts/run-trial -n 3 pi path/to/skill cases.jsonl
scripts/run-trial -n 3 -s skill-name claude none cases.jsonl
```

Each run gets a fresh project with one skill or none. Pi disables ordinary
skill discovery. Claude can still have bundled and managed skills; Codex and
custom clients can see other installations. Record the active copy and any
native competitor. A native feature is part of a native baseline, not a hit
for the custom skill. Discard contaminated comparisons. Repeat promising
changes with the normal competing catalog installed outside this runner.

## Interpret the evidence

| Adapter | Positive signal |
| --- | --- |
| `pi` | A `read` or simple `cat` followed by a successful tool result with the same ID |
| `claude` | A named `Skill`, `Read` or simple `Bash` read with a matching successful result |
| `codex` | A simple read with a completed command item and zero exit code; synthetic fixtures only |
| `canary` | A marker requested by the modified sandbox skill; set `CANARY_CMD`. This changes the instructions. |

Claude can omit `is_error` on a successful `tool_result`. This is different
from a missing result: a call without a matching result stays inconclusive.

For all three event adapters, a leading `cat` of the exact sandbox skill
followed by `;`, `&&` or a newline also qualifies if the successful result
has the same call ID and starts with the complete source `SKILL.md`. A batch
exit code alone cannot establish this. When replaying, pass the original
reference path as the last argument to `sh scripts/adapters/pi.sh hit TRACE
SANDBOX NAME REFERENCE`. Without the reference, compound reads stay unknown.

A hit is a signal, not proof that the entire body was seen or followed. A
miss means no recognized signal in a completed stream. Review traces for
undetected wrappers, injection and same-name commands. For the event adapters,
a failed attempt without success is `failed`; a missing result, ambiguous
read or incomplete stream without a recognized outcome is `unknown`. Either
makes the case `INCONCLUSIVE`, never a passing miss. A hit in the absent
arm is also inconclusive. A later successful read counts as a hit; inspect retries separately. Client or parser errors invalidate
the case. Otherwise a hit case needs a strict majority; a miss permits at most
half hits. Inspect verdicts, not just the runner's exit code.

After upgrades run `sh scripts/selftest` offline. Fixtures exercise known
shapes, not current live behavior. Verify new events with sanitized traces.
For a new adapter follow `scripts/adapters/canary.sh`: `hit` exits 0 for a
hit, 1 for a miss, 10 for a failed attempt and 11 for unknown evidence.

Use [experiments](experiments.md) to grade outcomes independently. Preserve
failed runs and user preferences even if a model follows them unaided once.
