# Prompt caching

A prompt cache can reuse work from a previous request prefix. An early change
can invalidate the later portion, even when most of the request looks the same.
Confirm how the provider matches and accounts for prefixes before interpreting
cache usage.

## Confirm the provider's rules

These vary by provider, model and endpoint, and they change. Read the current docs
rather than relying on memory, and don't assume a proxy or cloud marketplace behaves
like the provider's own API.

| Question | Why it matters |
| --- | --- |
| In what order is the request rendered (tools, system, messages, schemas, reasoning settings)? | Early changes can invalidate a long shared prefix. |
| Is caching automatic, or do you mark breakpoints? How many? | Decides where to put markers. |
| What is the minimum eligible prefix length? | A stable request can still fall below the threshold. |
| How long do entries live, and does a hit extend them? | Gaps between requests longer than the TTL look like misses. |
| Which parameter changes invalidate which parts? | Some settings changes are cheap, others reset everything. |
| Which usage fields report cache reads and writes? | They let you distinguish reuse from timing variance. |

## Build for hits

Where the protocol permits, put stable material before changing input.
Preserve instruction priority and required message order. For example:

```text
tool definitions -> fixed system prompt -> long reference material -> conversation so far -> new turn
```

- Keep per-request metadata such as dates and request IDs out of the stable
  prefix when the protocol allows it.
- Keep serialization deterministic where order has no semantic effect.
  Preserve required call IDs, signatures and replayed provider messages.
  Keep incidental generated identifiers out of reusable instructions.
- Keep the model and tool ordering stable across comparable turns. When the task
  needs a different model or tool set, make the change and measure its impact.
- If the provider supports loading tool schemas on demand, use it to keep the fixed
  prefix short instead of shipping every schema in every request.
- Preserve each instruction's authority and use the provider's supported message
  roles. Add new context after the stable prefix where the protocol supports it.
- Avoid rewriting earlier turns solely for display or rendering. When
  compaction changes history, measure cache usage before and after the boundary.

## When the hit rate drops

1. Read cache reads and writes from the provider's usage fields. Fast responses,
   a warm-up call that succeeded, or a cache key you sent prove nothing.
2. Find the specific request where reads fell, and compare it with the request
   just before it. An agent turn often makes several requests, so go by request,
   not by turn.
3. Check the expected causes first: model or reasoning setting changed, tools
   changed, system prompt edited, history compacted, the gap exceeded the TTL, or
   the prefix is under the minimum length.
4. Compare the relevant serialized components in the provider's rendering order.
   Use existing permitted local diagnostics or compare hashes of individual
   components to locate the first difference. Keep credentials and private
   conversation content out of reports.
5. Trace the difference to its producer. For an authorized fix, repeat the same
   request sequence with the relevant extension set and confirm reads recover.

## Harness and extension pitfalls

- A hook that copies the prompt before the final version is prepared, then writes
  that stale copy back.
- An async task that finishes late and overwrites a newer request's prompt.
- Two extensions each editing the same prompt section, in an order that differs
  between turns.
- A UI-only note (a banner, a collapsed message) that leaks into the provider
  request, or a "hidden" flag that is assumed to keep content away from the model
  without anyone checking the request.
- Search-and-replace edits on the prompt that silently do nothing, or match twice,
  when the anchor text changes. Make edits idempotent and raise an error when the
  anchor is missing or appears more than once.

## Report

State which request missed and why, the code responsible, and cache reads and writes
before and after the fix. If you couldn't prove the cause, say which two requests
diverge, where, and what evidence would settle it. Don't propose a fix without that.
