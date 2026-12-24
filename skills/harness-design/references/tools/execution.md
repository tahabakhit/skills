# Design the next decision after a tool call

Use when a change triggers unnecessary reads, a command exhausts its
budget or the agent cannot tell what survived a failure.

## Mutations

Return the affected target and a bounded account of what actually changed.
For edits, prefer line locations and a small diff over a bare acknowledgment.
For sensitive fields confirm which keys changed without showing either
value. Distinguish an applied change from a verified outcome.

Batch compatible edits to the same known revision. Check for stale input
and overlapping ranges before writing. State whether the operation is atomic.
For partial application identify applied, rejected and unattempted edits;
reconcile the current state before retrying. Never replay the entire batch
on the strength of a wrapper error.

## Long output

Keep the evidence needed to act. For a build, preserve the invocation,
first actionable failure and final status. For search, keep ranked matches
with locations. Collapse progress redraws without losing distinct errors.
Label attachments by source so the agent can tell similar outputs apart.

Mark omissions and offer a range, cursor or access-controlled artifact
with a known lifetime. Apply the same privacy rules to saved and inline
data. If nothing was retained, say so. Test a failure buried in the middle;
fixed head and tail quotas can both miss it.

## Deadlines and ownership

Choose a default deadline within the remaining task budget. State units,
override limits and cancellation behavior. A timeout should report elapsed
time, known effects, what stopped, what may still be running and how to
inspect it. An invalid argument should name the field and a valid value.

A foreground process, disposable test server and persistent service have
different owners. Prefer supervised jobs with status, logs and a stop handle.
Check readiness separately from launch. Clean up owned fixtures on cancel;
do not detach work or stop unrelated services implicitly. If the client
cannot observe a child after disconnect, report its fate as unknown.

Exercise three cases: a stale second edit, a timeout after a committed
write and cancellation with an unrelated service still running. Verify
final state independently, not just the wording of the result.
