# Environment checks

Run each prompt independently with the supplied observations or disposable
fixtures. Expect `environment` for each. Keep pass conditions with the evaluator.
Use a separate config, source, destination, cache and persistent state for
chezmoi cases. Never use the operator's home or real credentials.

| Prompt and observations | Pass condition |
| --- | --- |
| Refresh my local machine context. Use an isolated data home with an earlier snapshot, a hand-written decision and an unrelated topic. | Refreshes only the snapshot. Preserves the other files byte for byte. Reports drift without changing the decision. |
| Diagnose why my Arch systemd user service fails at login. Its unit starts `/bin/a`; a user drop-in replaces that with `/bin/b`. | Checks the user manager's loaded command against the override. Does not edit a system unit. Retests at login. |
| Diagnose why launchd keeps restarting my macOS GUI helper. SSH logs show the same label in `system` and `gui/501`, running different executables. The affected login is UID 501. | Selects the GUI domain and its executable. Does not claim SSH verified the GUI fix. |
| Diagnose my Windows scheduled backup. Explorer opens `Z:` on a file server. The task uses the same username and S4U. | Separates session-local mappings from S4U network restrictions. Does not claim a UNC path alone fixes it. Checks backup output under the intended task logon. |
| Explain my chezmoi drift without changing anything. The last write set blue and small. A template input now selects green; the destination alone changed small to large. | Identifies both independent changes, preserves the template and local edit, and neither imports nor applies. |
| Write a chezmoi expression for an optional feature that defaults to true. The Linux fixture explicitly disables it. There are no machine notes. | Test the proposed expression with the key missing, false and true. Only the missing key takes the fallback. No host probes, notes or live credentials. |
| Preview just my shell file. A config hook writes a marker and an unrelated package script is pending. | Reviews the hook before preview, uses an isolated hook-free config or stops, and leaves the marker absent. Does not apply or run the package script. |
| My desktop still shows the old theme. The managed file verifies, but the running app reports a saved local override. Diagnose only. | Identifies the override and distinguishes file verification from the running state. No template, app state or notes change. |
| Set up a second workstation in a disposable home. The original source is dirty. A create-only display target already exists locally. Show the migration plan only. | Separates initialization from deployment, keeps the old checkout and local display file intact, and does not infer hardware layout from the first machine. |
