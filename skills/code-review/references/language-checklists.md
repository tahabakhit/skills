# Checks by language

Use the relevant questions to trace a changed path, not as a list of findings.

- **TypeScript / JavaScript:** Can external data bypass a type assertion?
  Can a stale promise overwrite newer state, or a rejection escape its owner?
- **Go:** Does cancellation unblock senders and close resources? Can a typed
  nil cross an interface or an error lose its identity?
- **Rust:** Can valid input reach a panic? Does a guard survive across an
  await or cancellation leave partial state?
- **Python:** Can defaults or caches leak state between calls? Do exceptions
  or early returns skip cleanup or swallow a failure?
- **Shell:** Try spaces, leading dashes, empty matches and failed pipelines.
  Check the script against its declared interpreter.
- **Java / PHP:** Check nulls and coercion at input boundaries. Follow
  exceptions through transactions and verify rollback and cleanup.
- **SQL / migrations:** Try existing rows and mixed application versions.
  Check locks, null semantics, retries and compatibility during rollout.
