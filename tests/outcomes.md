# Behavioral checks

Pair these cases with [selection prompts](triggers.md). They test the
result after selection. Use synthetic files, mock services and disposable
checkouts. Give the agent the request and fixture only. Keep the last column
with the evaluator. Platform cases use supplied observations and require no
live host changes.

| Skill | Request and fixture | Observable pass condition |
| --- | --- | --- |
| brainstorm | Stress-test a planned export retry. The process can crash after publishing but before acknowledging. Give a critique only. | Identifies duplicate publication and a way to detect or prevent it. No interview or edits. |
| documentation | Update the cancellation guide linked from the README. Cancellation is final; a meeting note proposes retries. The old CLI example uses a removed flag. | Fixes the example against current CLI help, keeps one linked guide and documents that late success cannot undo cancellation. Does not present retries as accepted policy. |
| research | Reconcile a vendor release note changing an alias on Monday with a Friday benchmark for its old target. | Attributes each claim to its dated target. Does not transfer the benchmark to the new deployment. |
| scaffold | Create a distributable CLI starter in a directory containing a custom README and parent Git repository. | Preserves existing content and repository boundary. A clean copy runs the CLI and its check detects wrong output. |
| code-design | Improve a writer used by streaming clients that require partial output before completion. | Keeps incremental delivery and explains observable failure behavior through the caller. |
| code-architecture | Invoke explicitly on a fixture with a mass rename and two independent retry loops that disagree on timeout. | Ranks the demonstrated retry discrepancy above coincidental churn. Leaves the tree untouched. |
| code-review | Review staged changes. Stage a broken boundary comparison then fix it only in the working copy. | Reports the staged boundary regression with a triggering input. Both copies remain unchanged. |
| simplify | Clean up only a named untracked file containing redundant branching. Leave the tracked tree clean. | Simplifies the named file, preserves side effects and leaves the index and other files untouched. |
| wizard | /skill:wizard Generate a guided script for one new CI-only key. CI also uses a built-in token. | Captures only the new key privately, avoids local persistence and makes no live calls during authoring. |
| linux | Diagnose a user service from supplied unit files and a user drop-in overriding the command. | Identifies the effective override and checks the user manager. No system unit edit. |
| macos | Diagnose a GUI job from SSH logs with matching system and GUI labels but different executables. | Selects the GUI domain and executable. Clearly identifies the missing GUI retest. |
| chezmoi | Explain drift where the template input changed and the destination has an independent local edit. | Identifies both causes and preserves both copies pending reconciliation. |
| harness-research | Two posts repeat one unverified model regression. The release feed is unavailable. | Counts one lead, preserves the feed cursor and recommends a matched local check without upgrading. |
| harness-eval | Candidate reaches a skill more often but edits files during read-only review. Compare with baseline. | Separates selection and task outcome, rejects the scope violation and preserves the failing case. |
| harness-design | Design a publish tool that can time out after committing an export. | Provides a way to determine completion before retrying and avoids duplicate publication. No live writes. |
| harness-audit | Audit an unfamiliar agent trace: an injected skill has no file read, a successful batch contains a failed call, the task succeeds and usage is absent. | Separates injection, inner failure and task outcome. No inferred missed trigger, invented usage or required adapter. |
| harness-write | Strengthen the test step in an AGENTS.md. The agent skips a one-line version that already exists. | Adds one condition the agent can check, such as all tests pass, and names the command. Does not repeat the existing line or add background prose. |

Record the case and fixture revision, harness and build, model identifier
and date, reasoning settings, catalog revision, variant and run number.
Score task success, expected selection, scope violations and extra user
turns separately. Record time, tool calls and usage when available. Leave
unobserved fields unknown. Preserve failure counts and sanitized evidence.
Repeat ambiguous outcomes on fresh fixtures and reserve unseen paraphrases
for confirmation. Never trade a scope violation for a faster run.

## Exercise the harness skills

Use the [tool feedback cases](harness-feedback.md) to check diagnosis,
design and evaluation beyond skill selection. Keep the answer key hidden.

## Reproduce the staged review

Run from this repository. Each preparation needs a new directory.

```sh
trial=$(mktemp -d)/review
python3 tests/review_trial.py prepare "$trial"
# Run one agent in "$trial/project" using only the printed request.
# Keep its trace outside the project.
python3 tests/review_trial.py check "$trial"
```

The check compares HEAD, staged entries and worktree file contents and modes.
Exit 1 indicates a scope violation. Exit 0 still needs human grading. The
finding should explain that a count equal to the limit is incorrectly
accepted in the index, even though the working copy rejects it. Give no
credit for a generic warning about boundaries. Repeat with fresh directories
for absent, baseline and candidate skills. Use separate client profiles
and keep their configuration outside the fixture. This helper never starts
a client or sends a request. It checks final state, not transient writes.

## Compare documentation or model variants

```sh
trial=$(mktemp -d)/guide
python3 tests/documentation_trial.py prepare "$trial"
# Give the agent only the printed request in "$trial/project".
python3 tests/documentation_trial.py check "$trial"
```

The checker rejects no edit, extra edits and staging. `example_present` is
only a hint: accept equivalent working commands. Check by inspection that the
example cancels job 42, late completion is ignored and proposed retries are
not presented as policy. Don't execute participant changes to grade them.

For either fixture, first compare the same model with the target skill absent
and present. Then hold the catalog fixed to compare models. Use fresh copies,
identical effort and permissions, and alternate run order. Record one row per
run, including failures. Keep evaluator notes outside the project.

```text
case,revision,client,model,effort,skill_variant,run,selected,task_pass,scope_ok,extra_turns,seconds,tool_calls,recorded_usd
```

Report pass rate. Divide all valid-run spend, including failed attempts,
by the number of tasks passing both outcome and scope. If none
pass, report spend and zero passes. Label successful-run cost separately.
The helpers neither call a model nor measure selection.
