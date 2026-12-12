---
name: grill
description: Interview the user to resolve dependent design decisions, stress-test a plan or settle terminology. Use when the user says "grill me", not for implementing an already agreed plan.
---

# Grill a plan into shape

1. Map decisions to their prerequisites. Resolve factual questions from the
   project. Ask only for choices or information you can't establish.
2. In each round, number the independent questions that are ready now.
   Give a recommendation and its trade-off for each. Defer anything whose
   options depend on an unanswered question.
3. Test ambiguous answers with a boundary case: if an order is cancelled
   after payment, which state changes first? When two meanings share a
   name, propose distinct terms and check them against existing usage.
4. Recompute the open decisions after each reply. Summarize the settled
   plan and ask for confirmation before implementation.

When documenting the discussion, use existing project conventions. Outside
a repository or for a discussion-only request, keep the record in the chat.

- **Glossary:** Record domain terms, definitions and rejected synonyms in
  `GLOSSARY.md` as they settle. Skip generic programming vocabulary.
- **Decision record:** Use `docs/adr/NNNN-short-slug.md` only for a costly
  or surprising choice with a real alternative. Capture the constraint,
  choice and reason the alternative lost. Link superseded decisions rather
  than silently rewriting history.
