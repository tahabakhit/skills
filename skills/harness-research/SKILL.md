---
name: harness-research
description: Track agent harness releases, LLM models, provider APIs and behavior changes, or investigate agent engineering papers, lab reports and community signals. Skip local diagnostics and controlled trials.
---

# Find changes that matter to this harness

Start with the decision, date range and affected clients or providers. For a
recurring review, read the workspace root’s WATCHLIST.md and the last relevant findings using the
[workspace](references/workspace.md). On first use, inventory public component
names and versions locally, confirm scope and set a bounded lookback. Never
send private paths, prompts, account data or configuration to search services.

- **Update:** compare [releases and APIs](references/updates.md) since each
  source's last successful check. Include deprecations and native replacements.
- **Discover:** sample [papers, labs and communities](references/evidence.md)
  for new techniques, counterexamples and regressions.
- **Investigate or compare:** test one claim against independent evidence,
  applying the same workload and constraints to alternatives.
- **Review:** revisit a prior decision. What workaround might now be removable?
  What evidence would justify keeping it?

For each material delta give the source link and date, affected versions,
confidence, potential impact, competing explanation and cheapest local check.
Rank deadlines and reliability risks above novelty. Report unchanged coverage
and inaccessible sources separately. Write durable findings to research/reports/
and update the watchlist, not the live harness.

Route applicability questions to harness-audit, confirmed design opportunities
to harness-design and testable uncertainty to harness-eval. If a sibling is
absent, leave a concrete check and pass condition. Research alone never
authorizes upgrades, trials, subscriptions or scheduling.
