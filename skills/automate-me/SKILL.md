---
name: automate-me
description: Create or update a personal mode skill that captures the user's recurring way of working across tasks. Use when they ask to automate their working style, preserve recurring conventions, or update their personal mode.
---

# Capture a working style

1. **Find the owner.** Search the task's workspace and configured personal skill
   locations for an existing mode for this user. Update the existing source
   when one exists. Repository conventions belong in the repository's
   instructions. Use a mode skill for a reusable way of working across tasks.
2. **Collect evidence.** Start with the user's request, current conversation,
   and instructions already in scope. If older examples would resolve a
   material gap and recall is configured, look up only the relevant workspace
   or conversations. Treat old examples as evidence.
   Prefer the user's current explicit preferences and keep private examples,
   credentials, and raw transcripts out of the skill.
3. **Resolve choices.** Group the concrete behaviors that would change how an
   agent works. Ask about conflicts or choices that matter for the resulting
   mode. Keep inferred habits tentative until the user confirms them.
4. **Draft the mode.** Use available skill-authoring guidance and
   [the coding-agents skill's writing guide](../coding-agents/references/instructions/editing.md).
   Give the mode a narrow trigger. Express each preference as an action or
   decision rule. Link
   procedures the user already maintains. Use [unslop](../unslop/SKILL.md)
   for the editing pass.
5. **Verify and deliver.** Read the draft against one representative task.
   Check that it would change the intended decisions and that its references
   exist. Show what was added, changed, or still needs the user's judgment.
   Publish or install it through the owning workflow when the user requests
   that action.
