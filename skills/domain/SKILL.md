---
name: domain
description: Use when defining or reconciling project concepts, ownership, invariants and state transitions, editing a glossary or recording an architecture decision (ADR). Skip routine renames, reading existing terms and generic code design.
---

# Define the project's language

Start with one real action and the words the user uses for it. Check the
nearest docs, CLI help, examples, tests and code. Follow GLOSSARY-MAP.md
if present. Two parts of a project can use the same word differently;
identify the scope before declaring a conflict.

For a wording dispute, a scoped definition and a distinguishing example
may settle it. For lifecycle or ownership questions, trace the action.

1. Identify what keeps its identity over time. If a job retries, is that
   one run or two? Name each relationship, how many are allowed and who
   owns the decision to create or end it.
2. Check the rule against a concrete sequence. For example, suppose a run
   owns many attempts but at most one may be active. Failure permits a
   retry; cancellation ends the run. Can a late failure restart a cancelled
   run? Identify the forbidden transition and who must reject it. Test
   the proposed rule with a counterexample before treating it as settled.
3. Show where current behavior and intended meaning disagree. Cite the
   path or example. Recommend a term and ask only about unresolved choices.
   Don't silently turn an implementation detail into a business rule.
4. Restate the rule as an observable example. Return it to the plan or
   use it as a first check when scaffolding. Don't rename code or create
   project files just to settle vocabulary.

## Record only what was agreed

For discussion or work outside a repository, keep the result in chat.
When asked to document, distinguish proposals from accepted decisions.
Check for an existing record before assigning an ADR number.
Follow local conventions. Create missing files only for actual content.

- **Glossary:** In the relevant GLOSSARY.md, define project terms in one
  or two sentences. Link related concepts by name. Include a rejected
  synonym only if someone might actually confuse it. Keep storage,
  implementation and decision history out of definitions.

  **Attempt:** One execution of a **Run**. A retry starts another attempt
  of the same run. Avoid: run.

- **Decision:** Offer an ADR only for a costly-to-reverse choice with a
  real alternative and a reason a future reader would otherwise miss.
  In docs/adr/NNNN-short-slug.md, give the constraint, choice, rejected
  alternative and consequence. Link superseded records; preserve history.
