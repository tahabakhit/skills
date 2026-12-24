# Design what survives a turn

Draw the decision point and list what must be visible before it. Inspect
the rendered request. Put invariants in enforcement, durable preferences
in scoped instructions, task state in a checkpoint and bulky evidence
behind a reliable lookup. Budget room for tool results and the next answer.
Keep stable prefixes separate from changing state.

For persistent memory specify who can write, provenance, scope, expiry and
how the user corrects or deletes it. Retrieve only relevant records. A stale
note cannot override current intent or confer approval. Isolate projects.

Before compaction preserve the user's goal and constraints, decisions,
changed paths, verified results, pending side effects and next check.
Reference artifacts instead of copying transcripts. After resume re-read
mutable state before retrying. Test a fork with conflicting newer evidence:
the resumed branch must keep its own constraints without inheriting writes.

For a model change identify the failure each existing workaround prevents.
Compare the unchanged harness first. Remove one workaround at a time. Use
a model-specific path only for a measured difference or required protocol
capability, with a fallback and a condition for retiring it.
