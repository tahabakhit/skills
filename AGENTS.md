## PR workflow preferences

Use the reviewers I name for the task. Otherwise:

- `council`: one reviewer each from OpenAI (GPT Sol), Anthropic (Claude Opus) and DeepSeek (V4.1 Flash via OpenCode Go), at high reasoning effort where supported.
- `sol-loop`: one GPT Sol reviewer. Use a fresh review task for each recheck and include the previous findings and objections.

Resolve model versions from the current harness catalog. If a requested family or provider is unavailable, tell me which one is missing and ask before substituting. In T3 Code, use `delegate_task` for reviews and the native PR tools for checks, comments and watching.

Keep these preferences outside the imported skills so upstream updates preserve them.
