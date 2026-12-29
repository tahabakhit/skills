# Prompt catalog

Use a prompt to change how an agent handles one request. Each Markdown file
stands alone. No skill, extension or account with a particular provider is
required. For example, use `/mentor` when you want to solve the exercise
and `/explanatory` when you want the agent to do the work and explain it.

| Prompt | Example | What to expect |
| --- | --- | --- |
| [biases](../prompts/biases.md) | `/biases Should we switch databases?` | Compare options with and without switching costs. |
| [explanatory](../prompts/explanatory.md) | `/explanatory Implement cancellation.` | Make the requested change and explain key decisions. |
| [mentor](../prompts/mentor.md) | `/mentor Help me debug this loop.` | Get one next step, not a finished solution. |
| [onboard](../prompts/onboard.md) | `/onboard` | Summarize the current state and what to preserve. |
| [plain](../prompts/plain.md) | `/plain What is a merge base?` | Explain in everyday language while keeping precise names. |
| [plan-interview](../prompts/plan-interview.md) | `/plan-interview Design a retry policy.` | Resolve open decisions and wait for approval before implementing. |
| [record](../prompts/record.md) | `/record` | Update an authorized handoff or return a draft in chat. |
| [review-change](../prompts/review-change.md) | `/review-change --staged "retry handling"` | Review the index, including callers, without editing. |
| [verify](../prompts/verify.md) | `/verify Check the cancellation fix.` | Exercise the changed path and report remaining gaps. |
| [writing](../prompts/writing.md) | `/writing Shorten the introduction.` | Edit prose without changing its meaning or voice. |

## Moving from prompts to skills

Keep the templates if you want one-shot commands. For cross-client use,
choose [mentor](../skills/mentor/SKILL.md) when you want to do the work
yourself and [explain](../skills/explain/SKILL.md) for plain language or
worked examples. [Research](../skills/research/SKILL.md) covers switching
bias and [documentation](../skills/documentation/SKILL.md) covers prose edits.

Prefer native context, planning and review tools when they fit the task.
If you use verification and handoffs on every project, these instructions
can replace the corresponding prompts in your client configuration:

> After editing, exercise the changed behavior with a check that would catch
> the original failure. Report what passed and what remains untested.
>
> When asked for a handoff, give the verified state, decisions and reasons,
> relevant paths and next open question. Draft it in chat unless a destination
> is authorized. Omit secrets.

## Use in Pi

From the repository root, try one template for a single session without
changing your settings:

```sh
pi --prompt-template "$PWD/prompts/review-change.md"
```

Type `/review-change` and check command completion. With no arguments it
reviews uncommitted changes, including relevant untracked files. Use
`/review-change --staged` for the index only. The prompt requests a read-only
review; it does not restrict tool permissions.

To keep that command, copy the file from the repository root. Check for an
existing copy before replacing it:

```sh
mkdir -p "$HOME/.pi/agent/prompts"
cp -i prompts/review-change.md "$HOME/.pi/agent/prompts/"
```

To use **all** templates instead, add the absolute path of this checkout's
`prompts/` directory to the `prompts` array in `~/.pi/agent/settings.json`.
Keep existing entries. Choose one source per command, especially if you
already have copies from another repository. Run `/reload` after changes.
If a command is missing or expands to older text, check for duplicate
filenames in personal and project prompt directories.

See Pi's [prompt templates](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/prompt-templates.md)
for argument expansion and project trust. Keep documentation outside
`prompts/`: Pi treats each Markdown file there as a command.

## Use as plain text

Copy the body below the closing `---`, omitting the metadata. Replace
`$ARGUMENTS` with your request. In `review-change.md`, replace the entire
`${@:-…}` expression with the scope to review, or use the default text after
`:-`. Other clients may interpret placeholders differently. The optional
`placement: append` hint is for clients that combine snippets with a message;
it is not needed for native slash commands.
