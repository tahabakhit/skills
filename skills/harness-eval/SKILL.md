---
name: harness-eval
description: Plan or run controlled agent evaluations, routing trials, regressions and model or harness comparisons. Skip past-session diagnosis.
---

# Decide whether a change helps

Name the decision, baseline, candidate, observable outcome and unacceptable
side effect before testing. If the user asked for a plan, stop at a runnable
protocol. Agree on access, run and cost limits before starting model calls.

- For discovery and instruction trials use [routing](references/routing.md).
  The bundled scripts/run-trial measures selection signals, not task success.
  Run scripts/selftest offline after adapter changes.
- For end-to-end work, model comparisons, recovery, scoring and regression
  suites use [experiments](references/experiments.md).

Keep sanitized fixtures, baseline and result separate in the
[workspace](references/workspace.md). Report counts, uncertainty, failures,
cost and the decision: adopt, reject or inconclusive. A passing trial does
not authorize deployment. Give harness-audit a failing case to diagnose or
the owner a specific follow-up check after rollout.
