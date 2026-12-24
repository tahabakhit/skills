# Bound autonomous work

Keep one owner unless a worker can produce an independently verifiable
result. Parallelize independent reads, isolate writes and serialize final
integration. Give each worker a goal, minimal context, allowed paths and
actions, return artifact, deadline and cancellation signal. Workers cannot
expand the parent's authority. Count their cost in the parent's budget.

Separate planning from execution at the first consequential action. Define
what needs approval, how the user can inspect and interrupt work, and the
observable done condition. Bound retries, delegation depth, elapsed time and
spend. Stop repeated attempts without new evidence and surface the blocker.

On timeout check for partial effects before replay. On cancellation propagate
the stop, release resources, reconcile pending writes and report unknowns.
A worker's success message is not verification: have the parent check the
artifact against the original goal. Exercise a stalled child, conflicting
edits and a parent restart before enabling unattended execution.
