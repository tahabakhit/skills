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

## Checks to reuse

- Tool: simulate timeout after a write. Verify exactly one effect on retry,
  meaningful failure state and correct neighboring-tool selection.
- Context: plant a constraint, compact and resume. Verify the next action
  respects it and does not revive an obsolete instruction.
- Delegation: cancel a worker mid-task. Verify no orphan work, no duplicate
  writes and a parent result that labels partial progress.
- Provider: replay a sanitized streaming fixture with a partial tool call.
  Check completion, final arguments and usage once, then compare live only
  with authorization. Replay alone proves parser compatibility, not behavior.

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
