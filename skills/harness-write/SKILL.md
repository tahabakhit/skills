---
name: harness-write
description: Write, revise or simplify instructions and documents that agents read, such as skills, AGENTS.md, CLAUDE.md and the docs they link to. Skip controlled trials, tool design and session diagnosis.
---

# Write documents agents follow

Start from the run, not the text. Name the decision the document must change,
then read the draft as the agent would, holding only what is loaded at that
moment. A document works when the agent takes the same process on every run.
The wording of the output may vary.

| Question | Reference |
| --- | --- |
| How should a skill's frontmatter, invocation, size and split be chosen? | [Skills](references/skills.md) |
| How should instructions be scoped and checked? | [Acceptance criteria](references/acceptance.md) |

Use `harness-design` to decide whether a rule belongs in a tool, a hook, a
skill or always-loaded text. Use `harness-audit` to diagnose a past session.
Use `harness-eval` for controlled behavioral comparisons.

## Levers

- Pointers. A skill description, a line in `AGENTS.md` and a link are all
  pointers: they name material held elsewhere. Their wording, not their
  target, decides whether the agent opens it. Fix a weak pointer before you
  inline the target. Say what the material is and which cases should open it.
  Give each distinct case one trigger, lead with the word that identifies it
  and leave out what the target already says.
- Depth. Order content by how soon the agent needs it: steps, then rules
  consulted on demand, then material behind a pointer. Inline what every path
  needs and link what only some paths reach. Keep a concept's rule, exception
  and reason under one heading. Hiding too much starves the agent. Hiding too
  little buries the steps.
- Done conditions. End each step with a condition that the agent can check
  and that demands completeness, such as "every changed model has a verdict".
  A vague condition ("understood") lets the agent drift to the next step.
  Sharpen the wording first. Split the document across a real boundary, a
  handoff or a subagent, only if the condition stays fuzzy and you see
  rushing.
- Known words. A term the model already knows (a tight loop, a red test)
  carries a whole behavior in one token. Use it where you now spend a
  sentence, and repeat the same word in prompts, docs and code. A coined term
  costs a definition and recruits nothing.
- Positive targets. Say what to do. A bare ban puts the banned act in view.
  Keep a ban for a hard limit and write the wanted behavior beside it.
- Pruning. Keep one source for each fact. Do not copy what the environment
  shows, such as package scripts, config and `--help`. Copy what no lookup
  reveals: an unwritten convention, a reason, a trap. Delete a sentence when
  the agent behaves the same without it, and settle doubt by running both
  versions. Delete whole sentences, not words. An agent asked to shorten a
  document unreviewed cuts function to cut length.

## Budgets

Always-loaded text costs the agent's attention on every turn, so spend it
only on constraints that hold across the session. Every extra document costs
you memory of which documents exist and when to use them, so spend that only
where your judgment matters.

For durable findings and changes follow the [workspace handoff](references/workspace.md).
