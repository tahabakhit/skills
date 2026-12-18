---
name: chezmoi
description: Set up, edit, or diagnose chezmoi-managed dotfiles. Use for source mapping, drift, apply previews, configuration, machine differences, templates, externals, scripts, and secrets.
---

# Chezmoi

For an existing target, map the destination with `chezmoi source-path` and
inspect source Git status. Distinguish a local edit from a change in template
inputs before importing destination state. If both changed, compare the
local edit with the intended rendering before choosing an import or apply.
For a new machine without a source, start with [Init](references/init.md).

| Task | Reference |
| --- | --- |
| Map a file, reconcile drift, preview, apply, or verify | [CLI commands](references/cli-commands.md) |
| Locate or change the config, tools, hooks, or Git settings | [Configuration](references/configuration.md) |
| Fetch upstream files, archives, or Git repositories | [Externals](references/externals.md) |
| Decode source names, modes, symlinks, or explicit removals | [File attributes](references/file-attributes.md) |
| Bootstrap a machine, regenerate config, or migrate a source | [Init](references/init.md) |
| Handle platform branches, local overrides, and ignore rules | [Machine configuration](references/machine-config.md) |
| Review when scripts run and debug package hooks or retries | [Scripts](references/scripts.md) |
| Resolve secrets, decrypt files, or diagnose provider access | [Secrets management](references/secrets-management.md) |
| Edit Go templates, shared fragments, functions, and prompts | [Templating](references/templating.md) |

Before rendering, inspect hooks, template command execution, secret providers,
externals, modify scripts, and configured diff tools where present. A preview
can execute code or disclose rendered data. Use an isolated source,
destination, config, cache, and persistent state with no live credentials for
fixtures. Preview the narrowest scope, including intended modes and deletions.
Use existing authorization for source sync and live changes. After a scoped
apply, verify the same targets and check the application that consumes them.
