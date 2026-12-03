---
name: create-formal-verification-skill
description: Create or update a reusable project skill that checks a formal property or runs a formal verifier.
---

# Create a formal verification skill

Use this workflow when the user wants a project skill another agent can use
to check a formal property or rerun a formal verifier.

1. **Choose the property.** Start with the code or behavior the user named.
   State a checkable property, why it matters, and the relevant code paths.
   Identify state, observable results, and any operations treated as atomic.
   Resolve questions from the repository before asking about product intent.
2. **Choose the verifier.** Use a bounded model checker for possible state
   transitions and event orderings. Use a check against the real code when
   the property depends on its implementation. Record versions, assumptions,
   and bounds. If the available tools support only generated-input tests,
   report that evidence as testing.
3. **Run and challenge the check.** Check the current behavior. On an
   isolated benign fixture or scratch change, intentionally violate the
   property and confirm that the check reports it. Report existing failures
   in the project's terms and retain the original property. For TLA+ results,
   use [statechart](../statechart/SKILL.md) when available to render traces.
4. **Write the project skill.** Follow the project's skill layout and use
   [instruction authoring guidance](../coding-agents/references/instructions/editing.md).
   Give the generated skill a precise trigger and one reproducible command.
   Record covered files, properties, bounds and exclusions, prerequisites,
   how to interpret exit status, and the revision last checked against the
   implementation. Keep the check runnable with the project's tools.
5. **Verify the handoff.** Run the documented command from a clean state.
   Confirm that the generated skill points to its model or verifier and that
   it gives enough information to rerun the check after a covered change.
   Report any coverage or tooling gap along with the results.
