# Secrets and encryption

Keep values in the existing password manager, OS keychain, or approved secret
store. Store only references in source templates. Use encryption when the
whole file belongs in source as ciphertext. Check recipients, key availability
and recovery on each intended platform before migrating encrypted content.
Keep identities and recovery material outside the repo. [Password managers](https://www.chezmoi.io/user-guide/password-managers/) · [Encryption](https://www.chezmoi.io/user-guide/encryption/)

When a render fails, identify whether the entry uses an encrypted source
file, a recognized secret function, or a custom provider command. Check the
configured provider, authentication scope, and destination permissions using
nonsecret evidence. Prefer a fake provider or fixture value to exercise the
same branch in tests. `--skip-secrets` can omit secret templates. Custom
command or file lookups still require review. [Global flags](https://www.chezmoi.io/reference/command-line-flags/global/)

Track where plaintext can appear, including a rendered target, diff,
`cat` output, editor temp files, logs and caches. Set a suitably private
mode for files that need plaintext, or let the application retrieve its own
credential. Keep sensitive rendered content out of reports and staged
changes. If a secret reaches Git, coordinate revocation or rotation with
the credential owner and review history separately.
