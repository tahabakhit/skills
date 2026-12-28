# Externals

Read `.chezmoiexternal.<format>` declarations and their template inputs.
Confirm the effective URL, target path, origin, version, and ownership before
rendering. Prefer a pinned version and verified checksum for a release
asset. Keep a changing Git checkout only where following updates is intended.

| Type | Inspect |
| --- | --- |
| `file` | Expected bytes, checksum, and executable mode |
| `archive-file` | Archive format and the named member to extract |
| `archive` | Member paths, `stripComponents`, inclusion patterns, and `exact` |
| `git-repo` | Clone and pull arguments, remote, and any local edits in the target repo |

For files and archives, distinguish a cached object from an intended upstream
revision. Check `refreshPeriod`, cache state, and refresh flags. A forced
refresh can change the rendered diff. `--refresh-externals=never` can still
download a cache miss. Use `--exclude=externals` for a preview that omits
external entries, and isolate the process for a network-free test. Review
templating and `filter.command` independently for command execution.
[Refresh flags](https://www.chezmoi.io/reference/command-line-flags/global/)

Test an archive in a disposable destination and compare the resulting names
and modes. `exact = true` can remove local entries missing from the archive.
For an update, review the resolved content, expected removals, and consumer
before applying. [External declarations and cache behavior](https://www.chezmoi.io/reference/special-files/chezmoiexternal-format/)
