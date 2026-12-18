---
name: research
description: Investigate external facts when asked to research a question, reconcile conflicting sources, verify version-specific behavior or compare technologies for a decision. Skip simple lookups, local code inspection and implementation of settled choices.
---

# Research a question

State the question that needs evidence. Identify the relevant version,
platform and constraints from the project or request. For a comparison,
use the same criteria for each option. Ask only if a missing constraint
would change the answer.

## Verify the claims

1. Find the source that owns each material claim. Search results and
   commentary are leads, not proof. Read the relevant specification,
   official documentation, release notes, tagged source or first-party
   API response. Keep private project details out of external queries.
2. Match evidence to the target version. Prefer a release or commit link
   over a moving branch. Check dates for time-sensitive claims. An issue
   marked fixed does not prove the fix shipped in the user's release.
3. If sources disagree, distinguish promised behavior from observed
   behavior. When useful, run a small, safe reproduction in isolation
   and report the version, command and result. Don't generalize one
   observation to every environment.
4. Stop once the evidence answers the question. If a material claim
   remains unresolved and further checks repeat the same evidence,
   explain the gap and the smallest check that could settle it.

## Resolve disagreement

Check whether the sources describe different versions, defaults, clients or
deployment dates. Separate a vendor benchmark from measurements in the
target environment. Compare independent sources in parallel when useful.
If a moving alias changed, record the resolved release and observation date.
If the mapping is unknown, qualify the claim rather than guessing.

## Answer in chat

Lead with the answer. Cite each material finding next to the claim,
linking directly to the relevant section or source lines. Label inference,
conflicts and unknowns. When useful, explain what the evidence suggests
for the task without presenting a recommendation as an agreed decision.

Only save a report when requested. Follow the project's note conventions,
include the date and versions checked, and return the path. Don't turn
findings into a decision record or commit them by default.
