# Write a skill

A skill is a document with a trigger. The description is always loaded and
decides when the body is read, so write it as a pointer: what the skill does,
then the cases that should open it.

## Invocation

| Mode | Frontmatter | Cost | Choose it when |
| --- | --- | --- | --- |
| Automatic | A description that lists triggers | The description is loaded on every turn | The agent, or another skill, must reach it unprompted |
| User intent | A description that waits for a plain request | Same | A request in plain language should open it, and routine tasks should not |
| Command-only | `disable-model-invocation: true` | None | Only you start it. You must remember that it exists. |

A command-only skill has no model-facing description, so write one line for
people. Several command-only skills are too many to remember: add one
command-only router that names the others and says when to use each. It can
only hint, because nothing but a person can start them.

## Limits

These are Anthropic's published limits for Claude. Other clients may differ,
so staying inside them keeps a skill portable.

| Item | Limit |
| --- | --- |
| `name` | 64 characters or fewer: lowercase letters, digits and hyphens |
| `description` | 1,024 characters or fewer, no XML tags, says what and when |
| `SKILL.md` body | Under 500 lines |
| Reference files | Linked from `SKILL.md`, one level deep, because an agent may read only the top of a file reached through another file |
| Reference over 100 lines | Starts with a contents list |
| Extra files | No README, CHANGELOG or install notes inside a skill |

## Splitting

- By sequence: split when the steps that come later pull the agent away from
  the current one. Hiding them works only across a real context boundary,
  such as a handoff or a subagent.
- By invocation: split off an Automatic skill only when it needs a trigger
  word of its own or another skill must reach it. It adds one always-loaded
  description.

Reference that two command-only skills both need cannot live in either one,
because neither can start the other. Put it in a plain file and point to it,
or make it an Automatic skill.
