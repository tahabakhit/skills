---
name: architecture
description: On explicit invocation, rank structural problems in a codebase or choose a module interface by tracing callers and failures. Read-only.
disable-model-invocation: true
---

# Find the smallest useful boundary

Start with a caller and a failure it must handle. What decision would the
proposed change let that caller stop making? If the answer is unclear,
recommend keeping the existing design.

- **Where should we intervene?** Use the [architecture review](references/architecture-review.md)
  to rank problems across a subsystem. Stop at the ranking unless asked
  to design a specific change.
- **Which interface should we choose?** Compare [caller guarantees](references/interface-design.md) against the current interface.
  A hard compatibility constraint can settle the choice without a redesign.
- **Should we remove or deepen a wrapper?** Use the [migration checks](references/deepening.md).
  Delete a layer if its bookkeeping disappears with it. Keep a small interface
  if removing it would scatter policy across callers.

Name the evidence that would reverse the recommendation and a caller-level
test that protects the behavior. Keep the review read-only. Return the
analysis in chat; leave implementation to a separate request.
