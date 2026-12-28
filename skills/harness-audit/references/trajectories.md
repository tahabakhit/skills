# What did the tool result cause the agent to do next?

Use this for suspected wasted work, poor recovery or successful but expensive
tasks. Start with one user goal and the evidence the agent actually received.
Check a comparable successful path before attributing the difference to a tool.

## Reconstruct the decision

1. Pair requests with results by call ID. Group by task, branch and worker
   using parent links when available. A result cannot explain a call already
   issued in the same batch. Clock order alone cannot establish causality.
2. Inspect the model-visible response, not just the UI or saved artifact.
   Separate command outcome, wrapper status, committed effect and user goal.
   A missing event may mean sampling, redaction or a dropped export. Check
   coverage before interpreting silence. Keep sensitive payloads local.
3. Follow the next relevant decision on the same target. Stop at a goal
   change, conflicting write or trace gap. Mark an unresolved link unknown;
   report exclusions and their reasons alongside each denominator.

## Local Pi feedback report

For a known, in-scope Pi JSONL file, use the optional native helper. It
reads stdin, never follows paths from the trace and prints counts only.
Use a trusted build. From [scripts/harness](../scripts/harness/package.blood)
with Blood 0.0.25 and Clang 16+, build once outside skill discovery:

```sh
blood test && blood build -o "$HOME/.local/bin/harness"
```

Run `harness feedback < "$session_file"` on one selected session. It covers
**the whole input**, without date filtering or deduplication. For discovery,
time windows and linked workers see [session analysis](session-analysis.md).
Do not combine overlapping exports or feed a partial trace as a complete one.

- Check `invalid`, `discontinuities`, `missing_results` and `unmatched_results`
  first. A live last call may be unfinished. Exit 1 means malformed records
  or no messages; exit 2 means usage, I/O or a line above 16 MiB.
- `ack`, `diff`, `partial` and `other_edit` classify successful direct edits by
  result text. A diff in UI metadata alone does not count. Partial means
  the explicit Oppi cut marker. For each bucket use `reread / (reread + mutation)`
  only when observable; report `unknown` separately. A mutation is a later
  edit/write request, not proof that it committed.
- `truncated_read` and `saved_output` track later direct reads of a shortened
  file or saved Bash log. The helper matches exact path strings inside a
  contiguous turn. It cannot see aliases, shell access, nested file operations
  or which omitted bytes mattered. Concurrent follow-ups are ambiguous.
- `later_edit_ok` counts failed edit episodes followed by a successful edit
  on the same path. Inspect intent and final state before claiming recovery.
  `ok_wrappers_with_errors` counts successful codemode batches containing
  failed or cancelled calls. This does not establish a hidden failure.

## Choose a measure that could change the recommendation

- **Edit feedback:** among confirmed edits with observable follow-up,
  count those followed by a same-target read as the next operation on that
  target. Count one opportunity per file per result, not per changed line.
  Group by response (acknowledgment, diff, partial diff). Check whether
  the read recovered missing context, detected drift or verified a requirement.
  A reread is not necessarily waste.
- **Recovery:** group retries of the same failed intent into one episode.
  Count confirmed recoveries, observed abandonments and unknown outcomes.
  Measure calls to recovery for resolved episodes. A successful retry
  that duplicated a write is not a recovery.
- **Truncation:** of visibly shortened responses with observable follow-up,
  how many led to retrieval of omitted content? Check whether the missing
  evidence changed the next decision. Smaller responses can cost more overall.
- **Deadlines:** distinguish foreground time, waiting and background work.
  Use elapsed time for the task budget, not summed parallel durations.

Example: four edits return two complete diffs, a bare acknowledgment and
a truncated diff. One complete diff ends at a trace gap. The other is
followed by a test on that file. Both remaining edits lead to reads.
Report 2/3 observed, one unknown. If the truncated diff omitted a required
check, at most one read is a candidate for removal. Compare a bounded
diff against the acknowledgment while holding task and verifier fixed.
