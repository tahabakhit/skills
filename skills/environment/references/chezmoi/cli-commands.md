# CLI commands and drift

Compare the source files, the target rendered on this machine, and the
actual destination. The last state written by chezmoi provides the
baseline for detecting local edits. After reviewing render-time dependencies,
inspect one file using its actual destination path.

```sh
target="$HOME/.config/example/config.toml"
chezmoi managed --path-style=absolute -- "$target"
chezmoi source-path -- "$target"
chezmoi status -- "$target"
chezmoi diff -- "$target"
```

`source-path` can return a plausible path for an unmanaged entry. Check
`managed` and use `chezmoi cat` to inspect the rendered target when its
contents are safe to display. For a directory preview, pass `--recursive`.
Use `--parent-dirs` in both preview and apply if the selected change includes
creating or repairing managed ancestors. Review their modes too. [Status](https://www.chezmoi.io/reference/commands/status/) · [Diff](https://www.chezmoi.io/reference/commands/diff/)

| Status column | Compare | Use it to decide |
| --- | --- | --- |
| First | Last written to actual destination | Whether the local copy changed since the last apply |
| Second | Actual destination to rendered target | What apply would change, including `R` for a scheduled script |

A change in both columns can arise from a destination edit alone.
Compare the source revision and current template inputs before inferring
an independent source change. If the rendered and actual contents already
agree, avoid importing just to clear the first column.

Review both sides when they diverge. Edit the owning source for template
changes. `add` imports a destination entry and `re-add` can import destination
edits into existing source files. Review for private values and keep template
logic in source. Use a scoped merge or reconcile manually when both sides
contain edits to keep. Read [`re-add`](https://www.chezmoi.io/reference/commands/re-add/) and [`merge`](https://www.chezmoi.io/reference/commands/merge/) for their exact behavior.

For an authorized file-only apply, keep the same targets and exclusions from
preview through verification. `--error-on-conflict` stops on a conflict it
encounters. A multi-file apply may already have written earlier targets.

```sh
chezmoi diff --exclude=scripts -- "$target"
chezmoi apply --exclude=scripts --error-on-conflict -- "$target"
chezmoi verify --exclude=scripts -- "$target"
```

After a failure, recheck status before retrying. Use the desired checkout and
review its Git changes before applying. `chezmoi update` can fetch or pull and
then apply. Read its flags before using it for any of those steps alone.
[Apply](https://www.chezmoi.io/reference/commands/apply/) · [Update](https://www.chezmoi.io/reference/commands/update/)
