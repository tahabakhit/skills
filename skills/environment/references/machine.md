# Local machine context

Use the target user's data directory, not the checkout, skill installation
or agent memory. The root is `${XDG_DATA_HOME:-$HOME/.local/share}/machine/`.
Ignore relative XDG paths. On native Windows use the user's home directory
when HOME is unset. If the directory is shared between hosts or guests,
confirm a machine-local data home before writing. Do not sync or commit it.

## Discover or refresh

Run [machine.py](../scripts/machine.py) from the installed skill directory
as the target user (Python 3.10+, standard library; `py -3` on Windows):

```sh
python3 scripts/machine.py            # preview live facts; no writes
python3 scripts/machine.py --refresh  # replace only observed.json
```

Use refresh for a requested setup or update, or after a verified OS change
when local maintenance is authorized. Compare the preview with existing
facts first. An unexplained platform change can mean the wrong target. The
UTC timestamp means last checked, not guaranteed current. If the helper
refuses an unfamiliar file, leave it intact and ask the owner to reconcile
it. Without Python, use native checks and the topic workflow below; don't
install dependencies or hand-edit the snapshot.

## Follow the question beyond the snapshot

The snapshot describes the runtime that launched Python, not necessarily
physical hardware or the active desktop. For a first setup, establish the
OS and architecture, then identify the active desktop and how its settings
are managed if observable. For subsequent work probe only the affected layer:

- **Session:** match the graphical login to its desktop and launcher. From
  SSH, leave the desktop unknown rather than recording the shell as the GUI.
- **Hardware:** inspect only the implicated device and active driver with
  native tools or an installed summary tool. Omit device IDs and serials.
- **Configuration:** trace a setting back to its source (profile, managed
  dotfile, package or app). Record the owner and how to verify it, not a
  second copy of the configuration. Keep project toolchains in the project.

## Record only what changes a future decision

- **`observed.json`** is disposable, generated platform evidence. Session
  state, package lists and project tool versions go stale quickly. Check
  them on demand instead of inventorying them.
- **`topics/<topic>.md`** holds durable findings such as which installer
  owns a service. Search existing headings before creating a topic. Append
  a short dated observation with its scope, evidence and a recheck trigger.
  If a finding changes, name the entry it supersedes. Preserve existing
  text. For example: `YYYY-MM-DD · Audio · The login session uses WirePlumber
  (wpctl status). Recheck after changing desktop sessions.`
- **`decisions.md`** belongs to the user. Never rewrite or prune it during
  maintenance. Only on explicit request, append the date, scope, choice,
  reason and any superseded decision. A working workaround isn't a decision.

Create notes only when needed, with private user permissions. Keep secrets,
identifiers, addresses, raw logs and environment dumps out of all three.
Report which files changed and any discrepancy still requiring a decision.
