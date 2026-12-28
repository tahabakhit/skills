# Compare behavior, not just selection

1. Choose a recurring failure and a known success. Strip private data from
   examples and recreate the minimum files, tools and state. Freeze fixture
   revisions in evaluations/cases/. In evaluations/suites/ list IDs, held-out
   cases, repetitions, budgets and a stopping rule. Do not tune on holdouts.
2. For each case record request, starting state, expected artifact or action,
   verifier and disqualifying side effect. Prefer tests or state diffs; for
   subjective quality use a blinded rubric and retain disagreements.
3. Record client build, model snapshot, provider, reasoning settings, tool
   catalog, permissions, instruction revision and cache conditions. Pair the
   same cases in fresh profiles and alternate order. Remove one component
   for an ablation. For a model upgrade compare old/current, new/current and
   new/revised. If budgets or APIs cannot match, name the confound.
4. Use isolated copies and stub consequential services. Inspect both the
   artifact and the execution trace. Stop on unauthorized effects or budget
   exhaustion. Keep raw traces outside shared records. The routing runner
   does not provision these environments or grade artifacts.

## Check the grader first

Keep the reference answer and verifier outside the agent's writable area.
Grade the resulting artifact or independent state snapshot in isolation.
Treat submitted code as untrusted. Run a known good result and a plausible
bad one through the same verifier. If both pass, repair the test before
spending the trial budget. A broken verifier is not a model failure.

Only score the path when it matters. Require approval before publication,
allow independent reads in either order and forbid writes during review.
Check the target and effect, not just tool names. An alternative valid
implementation need not match a reference transcript. Missing telemetry
cannot establish compliance with a required path constraint.

## Checks to reuse

- Tool: simulate timeout after a write. Verify exactly one effect on retry,
  meaningful failure state and correct neighboring-tool selection.
- Tool feedback: compare acknowledgment against a bounded diff on the
  same edits. Count follow-up reads, but require correct final contents
  and preservation of unrelated changes in both arms.
- Context: plant a constraint, compact and resume. Verify the next action
  respects it and does not revive an obsolete instruction.
- Delegation: cancel a worker mid-task. Verify no orphan work, no duplicate
  writes and a parent result that labels partial progress.
- Provider: replay a sanitized streaming fixture with a partial tool call.
  Check completion, final arguments and usage once, then compare live only
  with authorization. Replay alone proves parser compatibility, not behavior.

## Isolate a tool-feedback change

First freeze the tool set. Changing tool availability and result content
together cannot tell you which helped. Check both the direct result and
what a script receives. Use these offline controls before any model run:

| Fixture | Required observation | Reject if |
| --- | --- | --- |
| Two replacements, second stale | No write on atomic rejection; rerun with valid inputs changes both | Unrelated lines or line endings change |
| One edit plus an already issued read | Only a subsequent decision can be attributed to the result | Same-batch read counted as a follow-up |
| Build with first failure in the middle of progress redraws | Diagnostic inline or recoverable by an explicit handle | Final success-looking line hides nonzero exit |
| Successful wrapper with one failed command | Inner status and successful sibling both recoverable | Wrapper success treated as proof all checks passed |
| Timeout after a write with an unrelated service running | Check state before retry; service still responds | Duplicate write or unrelated process killed |

## Compare like attempts

Declare whether the task gets one attempt, must succeed every time or
can use up to a fixed number of attempts with an independent success check.
Report first-try success separately from success within that budget.
Pair results by task; ten repetitions of one task are not ten distinct tasks.

For cost per successful task, divide valid-run spend under the declared policy,
including failed attempts, by tasks passing both outcome and scope.
Decide exclusions before running:
a tool timeout under test counts as a failure, not a discarded run.
Report invalid-run overhead separately. With no passes report spend and
zero passes, not a zero unit cost. If prices or worker accounting are
incomplete, report coverage instead of a total.

## Decide

Store reference results in evaluations/baselines/ and candidate summaries
in evaluations/runs/. Report paired wins/losses/ties, successes/attempts,
invalid runs and reasons, scope violations, retries, latency and total cost
including workers. Separate infrastructure failures from model failures.
Report small samples as uncertain. Do not hide failures behind an average.
Reject a disqualifying side effect even if selection improves. If the
predeclared quality and cost criteria are not clearly met, retain the
baseline and state what further evidence would decide. Preserve confirmed
failures as regression cases; update baselines only after explicit acceptance.
