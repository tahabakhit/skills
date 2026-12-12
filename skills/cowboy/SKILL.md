---
name: cowboy
description: Coordinate Pi Cowboy workers in a Git repository. Load before delegating with cowboy_agent, reviewing worker results, recovering stalls or integrating and cleaning up worker branches. Not for the workers themselves.
---

# Delegate through Pi Cowboy

## Plan and launch

Confirm Cowboy tools are active in the intended repository and the parent
is on an unprotected task branch. Record the starting commit, branch and
working tree status. Protect local changes. A clean worker starts at HEAD,
not at the parent's unstaged edits. Check applicable repository rules first.

Keep small or tightly coupled work local. Split independent tasks by ownership
and scope, not to fill slots. Use Code Mode for tool calls. Give each worker a
short unique task name (2–3 words; keep the slug within 15 characters for
an `agent-` prefix), role, objective, base revision, allowed edits, checks and
stop conditions. Do not include credentials or private material in public
searches. Use new isolated worktrees for concurrent writers. Do not allow
recursive delegation, direct tool fallback, pushes or deployment by workers.

Use the available templates by their exact names:

- Explore traces code; Architect compares designs; Research checks public sources.
- Implement edits production code; Test owns tests. Run them in parallel when
  interfaces are settled, otherwise start tests at the implementation revision.
  For dependent tests, use a picked checkout on a new named branch at the
  implementation tip (`git worktree add -b <branch> <path> <test-base>`).
  Record that exact starting SHA as test-base, even if Implement later changes.
  Never give a writer a detached checkout. Validate tests on the completed
  implementation either way.
- Review evaluates another worker's changes. Use general-purpose for other work.

Record returned IDs. Queued tasks are already assigned. Wait for settlement
messages rather than polling, duplicating work or assuming success.

## Recover

For a blocked Claude reviewer, check its Rex pane for the first-run Code Mode
dialog. Ask the operator to select “Yes, turn on Code Mode”. Never accept a
direct-tool fallback or auto-answer approval prompts. Isolated profiles can
ask on every launch.

On a stall, inspect the named worker's status and Rex pane. Wait if it is
working. Escalate access or approval requests; never bypass them. For a
confirmed stall, steer once. If recovery fails, stop the worker, preserve its
checkout and capture what remains. Reassign the remainder once in isolation
only after the original writer stops. Escalate a failed replacement.

## Review and integrate

Verify reports against actual commits, diffs and checks. Every substantive
change needs an independent reviewer, never the implementer. Prefer a different
model family. If unavailable, use a fresh independent session with equivalent
review instructions and Code Mode. If that is not possible, pause integration.

Keep manually picked worktrees outside Cowboy's managed root, following the
repository's worktree convention. For review, use the exact candidate SHA
(e.g. `git worktree add --detach <unused-path> <sha>`). Pass its absolute path
as `worktree: {path: ...}`, the base and tip SHAs, and require HEAD verification.
Do not share a writer's checkout. Record ownership: picked checkouts require
separate cleanup. Review the combined result too if integration changes behavior.

Verify findings before acting. Fix critical/high defects and require independent
re-review. For medium and straightforward in-scope low fixes on the worker
branch, inspect the delta from the reviewed SHA, test it and record the new
verified tip. Re-review substantive fixes independently. Report suggestions
separately. Allow at most two correction rounds,
then escalate unresolved findings. Never integrate unresolved critical/high issues.

On a clean parent task branch, confirm each verified tip is unchanged. Inspect
its diff from the agreed base. Use `git merge --squash <verified-tip>` for
independent branches. After integrating prerequisites, apply only a dependent
branch's own delta, e.g. `git diff --binary <test-base> <test-tip> | git apply --index`.
Use the recorded fork point, never a newer implementation tip. Stop if the
branch was rewritten or the base is uncertain. In both cases inspect and test
the staged result, scan with `gitleaks git --staged`, and commit once per
accepted contribution. Stop on conflict, unexpected overlap, failed checks
or scans, missing scanner or changed inputs. Never use the
Cowboy Merge action or merge_cowboy_branch for this workflow.

Run repository-wide checks on the integrated result. Only after these pass,
clean up settled workers by ID. Preserve dirty, active, unresolved or unverified
work. A squash does not establish Git ancestry: check retained branches against
the reviewed SHA and integrated patch, report leftovers and never force cleanup.
Remove only clean, task-owned picked worktrees after checking path, SHA and
ownership. Follow the repository's approval and publishing rules for one PR.
