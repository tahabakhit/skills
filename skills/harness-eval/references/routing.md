# Test a document before you trust it

Two people who disagree about whether a sentence changes anything disagree
about the model's default. Settle it by running the document. This file
starts with skills, because a skill has a measurable first decision: the agent
reaches it or does not. An `AGENTS.md` or a linked doc follows the same method
with a different pass condition.

## Pick the comparison

Change one thing and hold the rest fixed.

| Question | Hold fixed | Change |
| --- | --- | --- |
| Can the agent find it? | Body, competing skills, client profile | Description or discovery setting |
| Does it help after loading? | Task, tools, verified loading | One instruction or example |
| Is it worth loading? | Task and the rest of the catalog | Skill absent, current or revised |
| Does it transfer? | Fixture and skill version | Model or client, one at a time |

If a rule never reached the decision, test discovery first. A missing file
read proves nothing when the client injects the skill text itself.

## Write the cases

Start from the first decision the document must change. Write the pass
condition you can observe and one side effect that disqualifies the result. A
review skill passes when it reports the staged bug and leaves the index and
working copy unchanged.

For selection, write three kinds of request and never name the skill in them:

- A natural request that must reach the skill.
- A near miss that shares words with it but must stay out.
- An unrelated control.

Three of each kind is enough for a quick check. Use about eight of each when
you tune a description, and tune on 60% of them. Confirm on the rest, because a
description tuned on every case only memorizes them.

Save the cases as one JSON object per line:

```json
{"id": "natural-1", "expect": "hit", "query": "I have 12 zebras and 3 are sick. Give me the line for the books."}
{"id": "near-miss-1", "expect": "miss", "query": "Why do zebras have stripes?"}
```

## Run the trial

`scripts/run-trial` starts a fresh headless session for each run, in a sandbox
that holds only a copy of the skill. It needs POSIX `sh`, `jq` and `perl`, and
reports how often the agent reached the skill.

```sh
scripts/run-trial -n 3 claude path/to/skill cases.jsonl
scripts/run-trial -n 3 pi path/to/skill cases.jsonl
scripts/run-trial -n 3 -s skill-name claude none cases.jsonl
```

The last command is the arm without the skill. To compare a revision, point
the first argument at the revised copy and keep the cases the same. Run three
arms for a real decision: absent, current and revised. A hit case passes when
more than half of its runs reach the skill. A miss case passes when at most
half do. Any execution error invalidates the case. Case IDs must be unique ignoring ASCII
case; use only ASCII letters, digits, dashes and underscores. Use a fresh
empty output folder. The working directory is not a security boundary;
use a disposable profile with no live secrets. Raw transcripts stay in
the output folder, so read them before you
believe a number.

| Harness | Signal that the agent reached the skill | Status |
| --- | --- | --- |
| `claude` | A `Skill` tool call, or a tool call that reads `/<name>/SKILL.md` | Verified, Claude Code 2.1.355 |
| `pi` | A tool call whose arguments name `/<name>/SKILL.md` | Verified, Pi 1.11.0 |
| `codex` | A command item that reads `/<name>/SKILL.md` | Synthetic fixture only; verify against a live exec stream |
| `canary` | A file that the sandbox copy of the skill tells the agent to create | Works anywhere, set `CANARY_CMD` |

After a harness upgrade, run `scripts/selftest`. It replays fixture events
through each filter without any model call, so it checks known formats only; verify new client events separately. A run that fails
to start counts as an error, never as a miss.

Name adapters with ASCII letters, digits, dashes or underscores.
To add a harness, copy `scripts/adapters/canary.sh` and write two commands,
`run` and `hit`. Record one real transcript into `scripts/fixtures/` so the
selftest covers it.

## Keep the result readable

- Use fresh sessions with the same starting files, working directory,
  reasoning settings and tool access.
- Stay inside the run count and cost you agreed to.
- Discard a run that another installation or profile contaminated. Pi loads
  no skill except the one under test. Claude still loads its built-in and
  policy-managed skills, which act as competitors, and Codex and the canary
  adapter may also see your own skills.
- Record the model, the client version and every difference you could not
  control.
- Score the first unaided result. Record selection, task success and scope
  violations separately.
- Repeat an ambiguous case, and report failures and run counts next to rates.
- Confirm an isolated improvement with the normal competing skills installed.
- Count retries and delegated work when you claim time or token savings.

When a run misses, diagnose it with `harness-audit`, which reads recorded Pi
sessions and Codex streams. If the task fails in every arm, inspect the fixture
and the environment before the skill. Keep a user preference even when a model
follows it unaided in one trial.
