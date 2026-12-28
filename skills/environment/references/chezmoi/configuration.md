# Configuration

Identify the active config and any explicit `--config`, `--source`,
`--working-tree`, `--destination`, cache, and persistent state overrides.
The usual config is `chezmoi.<format>` under the XDG config directory's
`chezmoi/` subdirectory. `chezmoi edit-config` edits the local config. The
source's `.chezmoi.<format>.tmpl` generates a config during init. Update the
owner for the intended scope and preserve machine-local values. [Config file](https://www.chezmoi.io/reference/configuration-file/)

- Check local `[data]` and source `.chezmoidata` when a key has an unexpected
  value. Use [machine configuration](machine-config.md) for precedence and
  fixture testing. `dump-config` and `data` can expose credentials. Inspect
  only the necessary keys locally.
- Check Git integration for automatic commits or pushes before `add`, edits,
  or other source-writing operations. Review custom editors, merge tools,
  diff commands, text converters, and interpreter overrides before invoking
  commands that call them. Use `--use-builtin-diff` for a preview that should
  avoid the configured external diff command. [Git integration](https://www.chezmoi.io/user-guide/daily-operations/) · [Diff tools](https://www.chezmoi.io/user-guide/tools/diff/)
- Inspect hooks in the active config. Hooks can run even under `--dry-run`.
  `--exclude=scripts` filters script entries in target state. To test without
  invoking existing hooks, use a separate config without them and set the
  other paths explicitly. [Hooks](https://www.chezmoi.io/reference/configuration-file/hooks/)
