# Initialization and migration

Identify the existing source and destination before initializing. For a new
machine, inspect the intended repository and revision first, especially its
config template, scripts, externals and secret providers. Use the platform's
package manager or the official release to install chezmoi. Secure any
credentials needed for a private source before bootstrapping. [Install](https://www.chezmoi.io/install/) · [Setup](https://www.chezmoi.io/user-guide/setup/)

Use `chezmoi init "$repo"` to initialize or clone the source and generate
config without a destination apply. Init can evaluate `.chezmoi.<format>.tmpl`
and prompt for values. For an unattended test, inject fixture answers with
the matching `--prompt*` options. `--apply` adds a destination deployment.
`--one-shot` also enables force and purge behavior and is designed for
disposable environments. [Init flags](https://www.chezmoi.io/reference/commands/init/)

To migrate an existing setup, start with a separate checkout and an explicit
source path. Preserve the current config and any local destination edits.
Compare the new and old managed paths, review ignored and unmanaged paths,
and preview overlapping ownership before switching. Verify `chezmoi source-path`
after the switch. Keep the old checkout and saved config until a scoped apply
has been verified. For config regeneration alone, preserve local settings and
test the config template with [templating](templating.md) before running init.
