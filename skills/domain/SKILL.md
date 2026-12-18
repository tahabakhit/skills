---
name: domain
description: Resolve project terminology, ownership and lifecycle rules, or document them in a glossary or architecture decision record. Skip routine renames and lookups.
---

# Make a project rule precise

Anchor the question in a real user action. Follow GLOSSARY-MAP.md when
present and check the nearest definition, example or test. The same word
can legitimately mean different things in different parts of a system.

**For a naming dispute**, give a scoped definition and an example that
distinguishes the competing meanings. A retry might start a new attempt
while retaining the same run. Explain which identity survives and why it
matters to someone using the system.

**For a lifecycle rule**, trace who can create, change or end the relevant
objects. Identify permitted relationships and the component that rejects
an invalid transition. Test the proposed rule against a counterexample.
If cancellation is final, a delayed failure must not restart the run.

Distinguish observed behavior, accepted policy and open proposals. Cite
the conflicting evidence when they diverge. Ask about the unresolved
business choice only if it affects the answer. Give a concrete input and
expected result that someone could turn into a test.

## When asked to record the result

Follow existing project conventions. Leave code names and files alone
during a terminology discussion.

- In the relevant GLOSSARY.md, define each term briefly and link related
  concepts. Include a confusing synonym only when it helps readers.
  Keep implementation history in the decision record.
- For an expensive-to-reverse choice, capture its status, constraint,
  decision, rejected alternative and consequence. Check existing records
  before allocating `docs/adr/NNNN-short-slug.md`. Link superseded
  decisions and preserve their history. Label proposals explicitly.
