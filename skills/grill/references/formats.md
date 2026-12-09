# Glossary and ADR formats

## GLOSSARY.md

```md
# Project name

One or two sentences on what this project is for.

## Language

**Order**: A request from a **Customer** to buy one or more items.
_Avoid_: purchase, transaction

**Customer**: A person or organization that places an **Order**.
_Avoid_: client, account
```

- Pick one word per concept and list the rejected synonyms under `_Avoid_`.
- Define what a term is, not how the code implements it.
- Bold other glossary terms inside a definition.
- Leave out general programming concepts such as retries or caches.
- Group terms under subheadings once clusters appear.
- If the repository has several separate areas with their own language, put a
  `GLOSSARY.md` in each area and list them in a root `GLOSSARY-MAP.md` with one
  line per area and how the areas relate.

## ADR

Name each file `docs/adr/NNNN-short-slug.md`, numbered one above the highest
existing number.

```md
# Use PostgreSQL for the write model

Orders need transactions across several tables, and the team already runs
PostgreSQL. We chose it over a document store, which would need hand-written
consistency checks.
```

One paragraph is enough: the context, the decision and why. Add
**Considered options** or **Consequences** only when a rejected alternative is
likely to be suggested again or an effect is not obvious.

When a later decision replaces an ADR, write a new ADR that mentions the old
approach and why it was dropped, then delete the old file. Git keeps it.
