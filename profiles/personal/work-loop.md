Launch the standalone loop only on an explicit request such as “Run the work loop: finish the agreed migration, with independent review.” For status or cancellation inspect the existing run; never start another. Prefer native T3 watches for waiting on a PR alone.

Use the selected server and active checkout. Resolve the registered project root and actual checkout to physical absolute paths on that machine. For a linked Git worktree, verify both with `git worktree list --porcelain`; the project is the registered root, not the linked checkout. Never substitute the root for a missing worktree. For scratch, unclear targets, concurrent writers or ambiguous scope, ask first. Don't start on both servers unless explicitly requested.

Build JSON with `project` (registered absolute root), `checkout` (current absolute worktree or intentionally selected root), and `goal` (self-contained objective, agreed items, constraints, permissions and acceptance checks). Workflow agents do not inherit chat history. Include only necessary context, not credentials. Do not authorize publication, merge or deployment by implication. Use project defaults unless the user selects a verified `worker` or `reviewer` as `{ "instanceId": "...", "model": "..." }`. Never raise permissions. If project defaults would exceed the current thread's authority, do not launch.

Optional: `maxRounds` (1–20, default 5), `fresh` (new worker each round), `review` (independent review before accepting completion). Review is off unless requested via `review` or `reviewer`.

Serialize safely, e.g. `jq -n --arg`, not shell interpolation of the goal. With JSON in `payload` and a unique per-request `key`, run:

```sh
t3 workflow start work-loop-draft --key "$key" --input "$payload" --json
```

Reuse the key for any retry of the same launch. Report run ID, server, checkout, budget and review mode. Use Open workflows → All runs for status and Needs you for blockers. A launch isn't completion; distinguish worker evidence from independent review.

For combined implementation and review use the installed t3-delivery skill. Do not start another workflow from inside a worker.
