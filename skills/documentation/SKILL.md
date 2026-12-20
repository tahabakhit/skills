---
name: documentation
description: Write, update or audit project READMEs, guides, architecture docs, glossaries and decision records (ADRs). Skip brainstorming, design advice and code-only tasks.
---

# Document what the reader needs

Identify the reader and the question they need answered. Check the existing
index, nearby docs and project conventions. Update the authoritative page
rather than copying it. Link from the reader's entry point when needed.
For an audit or a draft in chat, do not edit files.

Choose only the form that fits the request:

- **README:** Show what the project does, prerequisites and the shortest
  path to a working result. Show how to recognize success. Link to details.
- **Guide:** Start from a concrete task. Give steps in order, expected
  results and a recovery path for likely failures. Flag destructive steps
  before the command. For troubleshooting, start with the symptom and a
  check that distinguishes causes.
- **Architecture:** Trace one operation across components. Explain which
  component owns each decision, where state lives and how failures surface.
  Link to stable entry points rather than listing the directory tree.
- **Glossary and rules:** Follow `GLOSSARY-MAP.md` if present. Scope terms
  to the relevant context. Give an example that separates similar concepts
  or tests a boundary: if cancellation is final, late success cannot undo it.
- **Decision record:** Capture status, constraints, choice, alternatives
  and consequences. Follow existing numbering and link superseded records.
  Preserve history. A suggestion in a discussion is not an accepted decision.

Check claims against the relevant version, implementation and tests. If
behavior differs from agreed policy, report both rather than silently
rewriting one. Check affected links and examples. Run safe, relevant checks
when available; distinguish commands verified from those only reviewed.
