---
name: chezmoi
description: Set up or migrate chezmoi, reconcile managed dotfile drift, edit chezmoi templates and scripts, or preview and apply managed changes.
---

# Reconcile chezmoi state

For a new machine or source migration, start with [Initialization](references/init.md).
For an existing target, confirm it is managed before relying on
`chezmoi source-path`. Check the source checkout and local Git changes.

Distinguish the source, the result it would render on this machine and
the destination on disk. Use the last applied state to identify local edits.
If both sides changed, preserve the local intent and template logic before
choosing an import or apply.

| Question | Reference |
| --- | --- |
| Which side changed, what will apply touch and how do I verify it? | [CLI and drift](references/cli-commands.md) |
| Which config, hook, Git setting or diff tool is active? | [Configuration](references/configuration.md) |
| Where does an archive, file or upstream checkout come from? | [Externals](references/externals.md) |
| Why is a path removed, linked or assigned a particular mode? | [File attributes](references/file-attributes.md) |
| Why do hosts differ in data, ignored paths or platform branches? | [Machine configuration](references/machine-config.md) |
| What schedules a script or controls a retry? | [Scripts](references/scripts.md) |
| How should a secret be resolved or encrypted? | [Secrets](references/secrets-management.md) |
| Which template, shared fragment or function produces this value? | [Templating](references/templating.md) |

A preview can execute code, fetch resources or reveal secrets. Before
rendering, inspect relevant hooks, template commands, providers, externals,
modify scripts and diff tools. Isolate source, destination, config, cache
and persistent state for fixtures. Keep live credentials out.

Preview the authorized targets including modes and deletions. Keep the
same scope through apply and verification. Check the consuming application
separately. Source sync and live apply can have different authorization.
