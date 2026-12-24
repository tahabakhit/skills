# Deepen a cluster without hiding the wrong things

Trace a successful call and a failed one. Write down every decision
the caller repeats: validation, retries, cleanup, error translation.
Group decisions that must change together. Keep choices that genuinely
differ between callers visible.

For example, a scheduler and CLI might both retry failed writes. If one
has a deadline and the other allows cancellation, let each supply its
limit while the writer owns retry classification and cleanup. If retrying
a write could duplicate an effect, establish idempotency first.

## Choose where to substitute behavior

| Dependency | Smallest useful check |
| --- | --- |
| In-process computation | Call the public operation with ordinary values. |
| Local resource | Use a temporary directory or disposable database. Check real semantics such as atomic replacement. |
| Remote system you own | Keep policy local. Substitute transport for failure tests and verify the protocol separately. |
| External provider | Translate provider responses in a narrow adapter. Replay representative failures without live credentials. |

Keep substitutions private unless callers actually choose the dependency.
A small adapter that isolates incompatible formats may earn its place
even if it contains very little code.

## Migrate one path at a time

1. Pin the current observable result and a meaningful failure through
   the existing entry point. Identify any compatibility obligations.
2. Move one repeated decision behind the interface. Switch one caller
   and verify it no longer needs the old bookkeeping.
3. Move remaining callers only if their rules match. Retain coverage
   of distinct failures and protocol details. Remove a wrapper only
   after checking external users, not just repository references.
