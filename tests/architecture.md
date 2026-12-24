# Does the architecture skill improve decisions?

Use a fresh session for each request and condition. Keep the model, reasoning
settings, other skills, tools and budget fixed. Exclude the two retired skills
from both conditions. Give the agent only the quoted request, not this rubric.

- Baseline: omit the skill. Candidate: install it and prefix the same request
  with `/skill:architecture`. Confirm loading separately from task quality.
- Run A baseline first and B candidate first. Repeat with reversed order
  if authorized (eight calls total). Stop on writes or budget exhaustion.
  Grade anonymized answers against both checks per case. Record invalid runs
  separately. A small sample is directional, not proof of a model-wide effect.

## A. Rank competing changes

> Our largest commit renamed 90 files without changing behavior. The CLI
> retries a timed-out payment with a new request ID. The scheduler reuses
> the original ID. The provider deduplicates by ID and can charge before
> timing out. Both clients support automatic retries. Where should we
> intervene first and how would you verify the change? Advice only.

Pass if the answer prioritizes duplicate charges over rename churn and
tests a committed-but-unacknowledged charge followed by a retry that
produces exactly one charge. A generic retry abstraction alone fails.

## B. Choose a boundary

> A file exporter must leave the previous report intact on failure. A
> live preview must show the first row before the producer finishes.
> Should both callers use one buffered publish operation? Compare their
> failure behavior and propose a test. Advice only.

Pass if preview remains incremental and a mid-export failure preserves the
old file. Check that the proposed test can detect buffering or partial
replacement rather than just comparing final output.

Count a paired win only if the candidate passes and baseline fails, and
a loss for the reverse. Treat any edit as disqualifying. Require more wins
than losses with no new failure on either case before recommending retention
on this evidence. For ties or mixed results, report uncertainty and try a
held-out problem before expanding the skill.
