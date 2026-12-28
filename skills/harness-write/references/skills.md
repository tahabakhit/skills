# Write a skill

Choose a name that identifies the task even without a description. Compare it
with neighboring skills and native commands. Use the description to state
when to open the skill and distinguish the nearest competing task. Put any
constraint that matters after selection in the body too.

## Invocation

- **Automatic:** the task itself calls for the procedure.
- **User intent:** wait for a request in plain language. This is a behavior,
  not a client setting. Say what counts as a request in the body so that a
  mistaken selection doesn't authorize edits.
- **Command-only:** require explicit invocation. Set the client's policy,
  then check both the command and the same request without the command.

Inspect the actual client version, profile and visible catalog. For example:

- Pi advertises names and descriptions. `disable-model-invocation: true`
  in frontmatter keeps `/skill:name` available without advertising the skill.
- [Claude Code](https://code.claude.com/docs/en/skills) supports the same
  field and `/name`. Check bundled names, overrides and listing limits.
- [Codex CLI](https://learn.chatgpt.com/docs/build-skills) defaults to names
  and locations without descriptions starting in 0.176.0. For explicit
  `$name` only, set `policy.allow_implicit_invocation` to `false` in
  `agents/openai.yaml` as nested YAML, not a frontmatter key.

Do not rely on discovery settings to enforce permissions. Verify the selected
copy, not just whether the name appears. A same-named bundled command can
change what a baseline without the custom skill does.

## Packaging

Follow the [Agent Skills specification](https://agentskills.io/specification).
Match the directory and `name` (up to 64 lowercase letters, digits and
single internal hyphens). Keep `description` within 1,024 characters.
Keep the procedure in `SKILL.md`; link optional references directly and
resolve scripts relative to the skill. Test a standalone copy.

Split when tasks need different triggers or permissions. If the decision
is the same but only a few cases need more detail, use a reference instead.
