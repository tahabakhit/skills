# Stages and verification

A successful command is not necessarily the desired state. For a service,
check readiness rather than launch. For DNS, query the intended record and
allow bounded propagation time. For a migration, verify the target revision
and a user-visible invariant. If only a person can verify something, ask
what they see and label the result as manual confirmation.

## Generate a standalone script

Copy the template and replace only the section below the STAGES marker.
Use Bash 3.2 syntax. Keep the final invocation. Put **only** a public title,
function definitions and literal declarations there. The script enumerates
the stages twice; even a command substitution in a label runs during preview.
List the target and effect in each label. Never put probes, browser launches,
credential prompts or writes outside callbacks.

    stages() {
      stage required "Verify tool version on this host" check_tool install_tool
      stage optional "Configure local completion" check_completion add_completion
    }

- The check receives `before` or `after`. Return 0 for a confirmed result,
  1 for known pending work and 2 for unknown state. Check errors explicitly:
  Bash disables errexit inside a function used as a condition. A network
  failure does not mean an object is absent.
- The action runs only for pending work. Use `say`, `pause`, `open_url`
  and `confirm "Exact effect on target?" || cancel`. A pause is not consent.
  Use `fail` for errors and `incomplete` for blocked or uncertain outcomes.
  Only mark a stage optional if later stages do not depend on it.
- Preflight tools, identity and privileges before requesting secrets.
  Recheck state immediately before irreversible operations. Never retry
  a migration on the strength of a previous timeout.

## Run and resume

`--plan` lists stages without executing checks or actions. Normal execution
also previews the plan and requires a terminal. All runs skip satisfied
stages. `--resume` checks live state from the beginning and asks before
repeating pending work. No answer file is saved. Design each check to work
in a fresh shell; re-request ephemeral inputs where needed.

Exit 0 means all required checks passed, 1 a script failure, 2 incomplete,
130 cancellation. Declining an optional step is not a failure.

Before handing off: run `bash -n`, ShellCheck if available, inspect the
preview path, make the file executable and run `./setup.sh --plan`.
Use disposable inputs and stubs for interruption, decline, drift and
failure tests. Leave real browser and provisioning actions to the user.
