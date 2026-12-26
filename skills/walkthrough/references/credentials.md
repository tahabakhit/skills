# Route each value once

Identify the owner, source, sensitivity, scope and destination for each
input. Check inherited values and platform tokens before asking. A workflow
reference is not permission to create or replace a secret. Never place a
secret in a plan, URL, argument to an external command, log or summary.

Prefer the project's current store. For SOPS use the existing encryption
rules and recipients without a plaintext staging file. For 1Password use a
reference where supported. For Keychain use the approved service and account.
Don't add another store or substitute a human credential for a service identity.

## Template helpers

- `ask REGION "Region:"` and `ask_secret TOKEN "Token:"` require nonempty
  single-line input. Use dedicated uppercase names, not shell settings.
  Neither reads local defaults unless the last argument is `--local`.
  Use the latter only for a value explicitly intended for local storage.
- `write_env REGION "$REGION"` writes a single quoted assignment to
  `ENV_FILE` (default `.env` in the working directory). Confirm the path,
  ignore rules and consumer's quoting syntax. Only use it in a trusted
  directory with a single writer and a simple, one-assignment-per-line file.
  It replaces a regular, owned, private 0600 file by same-directory rename;
  it refuses symlinks and hard links. Replacement changes the inode. Use the
  native manager instead for ACLs, special metadata or managed files.
- `set_secret OWNER/REPO TOKEN "$TOKEN"` and
  `set_var OWNER/REPO REGION "$REGION"` target repository Actions settings
  only. They check identity and repository, confirm the write and pass
  values on stdin. Use a literal approved repository, not a guessed remote.
  For environment or organization scope use the correct explicit interface
  instead. Never fall back to a wider scope or a local file.
- Unset sensitive variables after use. Keep tracing off. For CI-only inputs
  omit `--local` and `write_env`. Verify the name at the intended destination;
  this cannot establish the stored value. For rotation use a version or an
  authorized functional check. When uncertain, stop rather than overwrite.
