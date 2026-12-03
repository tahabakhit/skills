# Machine configuration

Use `.chezmoi.os` and `.chezmoi.arch` for platform branches. Use capabilities
or an explicit local profile for machines that share a platform but need
different behavior. Keep shared nonsecret defaults in `.chezmoidata/` and
local choices in the machine config's `[data]` table or existing local
overrides. Where keys collide, inspect the effective data. Files under
`.chezmoidata/` merge in lexical order. [Machine differences](https://www.chezmoi.io/user-guide/manage-machine-to-machine-differences/) · [Data merge rules](https://www.chezmoi.io/reference/special-directories/chezmoidata/)

Use `.chezmoiignore` when an entire target should be absent from management
on a platform. It is itself a template. Match destination names such as
`.config/example`, and account for ignore files scoped to subdirectories.
A template rendering to an empty file can lead to target removal unless
`empty_` is set. Compare the managed set and intended deletions separately.
[Ignore rules](https://www.chezmoi.io/reference/special-files/chezmoiignore/) · [Target types](https://www.chezmoi.io/reference/target-types/)

Render the project's supported OS and architecture combinations with
sanitized fixtures. Use `--override-data` or `--override-data-file` where
useful. Check both the managed paths and rendered contents. Data overrides
exercise template branches. They cannot reproduce native executable behavior,
filesystem permissions, platform-specific path handling, or package installs.
