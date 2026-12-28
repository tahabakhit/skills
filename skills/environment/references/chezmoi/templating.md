# Templating

Chezmoi uses Go `text/template` with built-in data, Sprig functions, and its
own helpers. Look up a function's exact arguments and supported version.
Treat missing required keys as configuration errors. For optional nested
values, check the parent as well as the key, or use a supported lookup with
an explicit fallback. Match whitespace and escaping to the file format.
[Template reference](https://www.chezmoi.io/reference/templates/)

For optional local data, `{{ dig "overlay" true . }}` defaults only when the
key is missing. `{{ .overlay | default true }}` can fail on a missing key and
turns an explicit `false` into `true`. Test both cases.

Keep shared blocks in `.chezmoitemplates/` and pass the intended data context
at the call site. Inside `range` or `with`, `.` can change. Save the original
context if the block still needs root data. For machine-level choices, see
[machine configuration](machine-config.md). For setup prompts, use the
config template and `prompt*Once` where prior answers should carry forward.
[Shared fragments](https://www.chezmoi.io/reference/special-directories/chezmoitemplates/) · [Setup prompts](https://www.chezmoi.io/user-guide/setup/)

After reviewing command calls and secret lookups, use `chezmoi execute-template`
with controlled inputs to isolate an expression or reproduce a syntax error.
For init templates, use `--init` and fixture prompt answers. Then render the
actual destination with `chezmoi cat -- "$target"` and validate the result
with the consumer's parser or interpreter. Check the supported data branches
and look for accidental whitespace or quoting changes. Keep rendered secrets
and personal data out of test output. [Execute-template](https://www.chezmoi.io/reference/commands/execute-template/)
