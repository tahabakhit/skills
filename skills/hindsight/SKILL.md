---
name: hindsight
description: Use the user's shared long-term memory in Hindsight. Recall before starting work that may build on earlier sessions, retain durable preferences, decisions and outcomes, and reflect when a question needs reasoning across many memories. Use when the user refers to earlier work, states a lasting preference, makes a decision worth keeping, or asks what was decided before.
---

# Shared memory with Hindsight

Hindsight is one memory bank shared by all of the user's agents. What one
agent retains, the others recall in later sessions. The tools come from the
Hindsight MCP server, directly (`recall`, `retain`, `reflect`) or through a
gateway that prefixes them (`hindsight_recall`). The connection selects the
bank; never pass a bank ID. If no Hindsight tools are available, say so once
and continue without memory.

## Recall before you ask

Call `recall` at the start of a task that may build on earlier work, and
before asking the user something they may have answered before: a preference,
a past decision, how something was set up.

- Query with the specific names involved: `recall("how Aperture connectors
  are applied")`, not `recall("setup")`.
- Treat results as evidence with a date, not as current truth. Check the
  repository or system before acting on a remembered fact, and prefer the
  newest statement when memories conflict.
- If nothing relevant comes back, say so rather than implying continuity.
- Code, docs and Git history beat memory for anything they record.

## Retain what lasts

Call `retain` when you learn something a future session would need and could
not easily find again:

- a preference or rule the user states ("prefers squash merges"),
- a decision and its reason ("chose X over Y because Z"),
- an outcome or gotcha that cost time to find ("the flaky test was a timezone
  bug").

Write one self-contained fact per call, or a few closely related ones, with
the date when it matters and the project named. Use the `tags` argument for
scope, such as `project:<repo>`; use `scope:personal` for preferences that
apply everywhere. Pass a stable `document_id` when updating a fact you
retained earlier, so the new version replaces the old one.

Do not retain:

- secrets, credentials, tokens, private keys or anything sensitive,
- what the repository, its docs or Git history already record,
- transient state: progress on the current task, command output, guesses,
- anything the user asks to keep out of memory, including projects they keep
  separate, such as work for an employer or client.

Retaining runs in the background; don't wait for it or retry it.

## Reflect for the why

Use `reflect` when one recall is too shallow: a question that weighs many
memories, such as "what has the user decided about agent permissions over
time?" It is slower and costs more, so don't use it for lookups.

## Cleanup

Leave deleting and consolidating memories to Hindsight and its owner. If a
memory is wrong, retain the correction with the reason, under the same
`document_id` when you know it, and tell the user which memory was wrong.
