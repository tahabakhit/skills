# Incremental release review

In the workspace root’s WATCHLIST.md keep one row per channel: component, source URL, installed or
configured version if known, last reviewed stable version or dated snapshot,
checked-through UTC and gaps. Separate preview from stable. Use local version
commands and public release feeds; a package in a lockfile need not be active.

1. Fix the end of the review before searching. Start at the previous successful
   cutoff with a short overlap for late edits. On first use state the window.
   Page back to the cutoff; inspect intermediate releases and migration notes,
   not just latest. Deduplicate by component, version and change.
2. Confirm shipped behavior in tagged artifacts or versioned docs. Compare
   installed → released → enabled. Check OS, profile, account tier, region,
   feature flags and client support. Record a merged change as unreleased
   until verified. Distinguish effective dates from announcement dates.
3. For clients inspect instructions, tool exposure, plugins, permissions,
   memory, compaction and resume. Map native additions to possible duplicate
   workarounds. For SDKs and provider APIs inspect defaults, schema and
   streaming events, reasoning, tool results, caching, context limits,
   pricing, rate limits, errors, migrations and sunset deadlines.
4. For models record provider, exact ID, snapshot vs moving alias and date.
   Compare coding and tool behavior, long-context retrieval, instruction
   adherence, autonomy, latency and cost. A score on another scaffold does
   not establish a local gain. Propose a paired case with fixed tools,
   reasoning budget and representative inputs.
5. Advance only the source successfully covered, even if nothing changed.
   Keep the previous cursor on errors, missing pages or partial coverage.
   Record the gap and next retry. For undated docs keep a section link and
   a short factual baseline, not an invented release date.

Suggested manual cadence: weekly releases and community reports; monthly
papers and production reports; revisit assumptions after upgrades. No daemon
is installed by this skill.
