---
name: research
description: Investigate external claims, verify version-specific behavior, reconcile conflicting sources or compare technologies for a decision. Skip simple lookups and local code inspection.
---

# Answer a question with evidence

Identify the decision the evidence needs to support. Pin the relevant
date, release, platform and deployment context where they affect the answer.
Apply the same criteria to each option. Keep private project details out
of external queries.

## Match the evidence to the claim

- **Intended behavior.** Read the owning specification or official docs.
- **What shipped.** Check the release notes, tagged source or artifact for
  the target version. A merged fix can still be absent from that release.
- **What ran.** Use local observations, a first-party response or a small
  isolated reproduction. Record the version, conditions and result.
- **Comparative performance.** Check the workload, baseline, settings and
  who measured it. Explain which differences limit transfer to this task.

Use search results and commentary to find original evidence. Follow
citations back to their source so repeated accounts of one result count
once. For moving aliases, record the observed mapping and date if known.

When accounts disagree, check defaults, client versions and rollout timing.
Look for evidence that could overturn the leading explanation. Stop when
the decision is supported or further searches repeat the same evidence.
For a remaining gap, name the smallest check that could settle it.

Lead with the answer. Link material claims directly to supporting sections
or source lines. Separate observations, inference and recommendations.
Save a dated report with the versions checked only when requested, following
project conventions. Return its path and keep proposals distinct from decisions.
