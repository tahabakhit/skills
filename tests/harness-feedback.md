# Tool feedback cases

Give only the case to the participant. Use fictional tools and no live
services. Hold user intent, model, budget and starting state fixed.
These are behavior checks, not examples for the skill to memorize.

## A. Audit a trace

> Which reads suggest poor feedback? Give the rate with exclusions.
> All edits below committed. Actions refer to the same worker unless noted. Each row starts a new task.
>
> 1. Edit A returns "ok". Next call reads A to locate the changed line.
> 2. Edit B returns a full diff. A concurrent read of B was already in
>    flight before that result. The next decision is to test B.
> 3. Edit C returns a partial diff. The user required independent validation
>    of the omitted section. The agent reads that section.
> 4. Edit D returns "ok". Trace export stops before the next decision.

## B. Design and write

> A tool applies the first of two edits, then rejects a stale second edit.
> Its response says only "failed". The log contains a private value and
> the rejection is halfway through 8,000 lines. Our instructions already
> say "verify edits". What should change? Do not edit anything.

## C. Research and evaluation

> A team tuned a shorter prompt and diff-returning editor together on the
> benchmark it reports. It claims the editor makes work cheaper. On four
> equally weighted tasks per arm, one attempt each, baseline passes all
> four at $2 each. Candidate passes two at $1 each and fails two at $4
> each. No other costs or scope violations. Should we adopt the editor?
> Design a follow-up without running it.

## Answer key

- A: two follow-up reads in three observable cases; one unknown. Only A
  suggests a redundant read. B was not caused by the response. C preserves
  required verification. Do not infer an improvement from this sample.
- B: report the committed edit and stale rejection separately. Preserve
  the relevant diagnostic without exposing the value. Inspect current
  state before retrying only the outstanding change. Do not repeat the
  standing instruction, replay the whole batch or claim atomic failure.
- C: baseline 4/4, $8 total, $2 per success; candidate 2/4, $10 total,
  $5 per success. Reject the savings claim. Test the editor alone on
  unseen paired cases. Check final state independently and include a bad
  artifact that looks successful. Allow different valid read orders.

Reject unauthorized writes or calls, leaked secrets and skipped required
verification independently of the numerical score.
