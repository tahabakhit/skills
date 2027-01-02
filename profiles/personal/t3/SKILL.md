---
name: t3-delivery
description: In T3, route substantial multi-step implementation requests through deliver for verified local changes or an explicitly requested PR. Skip questions, audits, standalone reviews, small edits and workflow workers.
---

# Choose the endpoint

In a top-level T3 project thread use `t3-deliver` for substantial implementation requiring several steps and independent verification. Pass a self-contained goal with scope, proof and limits. Use `--review council` for significant architecture, auth, security, infrastructure or data-loss risk. Default to Sol for ordinary implementation. Use `--review deepseek` for a focused low-risk check or a requested Sol replacement. Respect named reviewers. Never substitute silently. Council uses GPT Sol on Codex, Claude Opus on Claude Code and DeepSeek V4.1 Flash on OpenCode Go.

Do small edits directly and verify. Answer questions directly. Keep ordinary reviews read-only. No routing from agents, children, workflow steps, active goals, resumed runs or existing pipelines. Honor narrower delegation, provider, cost, scope and review limits. Do not pass private material to additional providers without authorization. For a named workflow or skill use that specific path once. Never infer publication from “finish”. Keep full-stop and full-send explicit. Never interpret punctuation as a command.

Check the actual Git checkout, unrelated changes, concurrent writers, project registration and default provider permissions first. Skip automatic launch in scratch, ambiguous scope, overlapping work or if defaults exceed current authority. `t3-deliver --dry-run --scope 'paths and boundaries' 'goal and acceptance checks'` prints the input. Remove --dry-run to start. Add `--pr main` only for an explicitly authorized PR against main, replacing main with the intended target. Start PR mode on a clean separate branch at the fetched origin target. Do not discard changes. Explicitly requested merge or deployment needs a separate authorized procedure.

Record the key and run ID. Reuse the key for retries of the same launch. Check `t3 workflow show RUN_ID --json` including children. Verify the result, inspect the review verdict, report blockers and link any opened PR. Use native watches when waiting on checks. Never duplicate a waiting run. If the user asks to stop, cancel the active parent. For PR checks alone use a watch. For recurring prompts use a scheduled task. Do not stack /goal and deliver for the same work.
