---
name: grill
description: Interview the user in rounds until a plan, design or new project is fully decided, and record the project's language in GLOSSARY.md and its hard-to-reverse decisions as ADRs while doing so. Use to scaffold a project, stress-test a plan before building it, settle terminology, or when the user says "grill me".
---

# Grill a plan into shape

Reach a shared understanding before anything is built. Act on the result only
after the user confirms it.

## Ask in rounds

1. Map the decisions as a tree: each decision opens the ones that depend on it.
2. Ask every decision that is ready now, meaning its prerequisites are settled.
   Leave a question for a later round if its answer depends on another open
   question.
3. Number the questions. Put each in one or two sentences with its choices,
   followed by your recommendation and a short reason. Word the question so
   that "yes" accepts the recommendation.
4. Wait for the answers, then recompute what is ready and ask the next round.
5. Stop when no decision is left open or silently assumed. Summarize what was
   decided and ask the user to confirm it.

Find facts yourself: read the code, docs and tools before asking. Ask the user
only for decisions and for knowledge you cannot look up. If someone else holds
an answer, offer to write their questions to a Markdown file the user can send.

## Sharpen the language

- When a term is vague or overloaded, propose one precise term and name the
  alternatives to avoid. "Account" can mean the customer or the login; pick one.
- When the user's wording conflicts with `GLOSSARY.md` or with what the code
  does, say so at once and ask which is right.
- Test boundaries with concrete scenarios, especially edge cases: what happens
  to X when Y is cancelled halfway?

## Write it down as it settles

Create files only when there is something to write, and update them in the same
turn a term or decision settles. Follow [formats](references/formats.md).

- **`GLOSSARY.md`** at the repository root: the project's own terms, one or two
  sentences each, with no implementation detail. Outside a repository, keep the
  glossary in the conversation summary instead.
- **ADRs** in `docs/adr/`: only for a decision that is hard to reverse, would
  surprise a future reader, and came from a real trade-off. Skip the rest.

If the project already keeps terms or decisions somewhere else, such as an
existing docs folder or the README, write there instead.
