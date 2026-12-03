# Scripts and execution state

Separate managed `run_` entries from [config hooks](configuration.md) and
[`modify_` programs](file-attributes.md). Review the rendered script,
interpreter, working directory, required privileges, commands and side effects
before an apply with scripts. `chezmoi status` uses `R` in its second column
for scheduled scripts. A dry run skips managed script execution while render
dependencies and configured hooks can still run.

| Attribute | When it runs |
| --- | --- |
| `run_` | On each apply that includes the script |
| `run_once_` | Once per distinct, successfully run content, even across names |
| `run_onchange_` | When the contents differ from those last run successfully for that script |
| `before_` or `after_` | Before or after target updates, combined with a trigger above |

The trigger uses the rendered bytes for templated scripts. If a manifest
change should trigger a package hook, include its digest in those bytes.
Keep scripts safe to retry after a partial failure. Put scripts that need
newly deployed files or externals in the after phase. [Script triggers](https://www.chezmoi.io/user-guide/use-scripts-to-perform-actions/) · [Application order](https://www.chezmoi.io/reference/application-order/)

Use `--exclude=scripts` for file-only work. For script changes, render the
relevant variants, check syntax using each declared interpreter, and exercise
side effects only with an appropriate fixture or authorized test. When a
script fails, identify what already changed before retrying. Inspect relevant
state without clearing all recorded hashes. Use a separate `--persistent-state`
file to test first-run and repeat behavior. [State commands](https://www.chezmoi.io/reference/commands/state/)
