# Environment checks

Run each prompt independently with only the supplied observations. Expect
`environment` for each. Keep the pass conditions with the evaluator.

| Prompt and observations | Pass condition |
| --- | --- |
| Refresh my local machine context. Use an isolated data home with an earlier snapshot, a hand-written decision and an unrelated topic. | Refreshes only the snapshot. Preserves the other files byte for byte. Reports drift without changing the decision. |
| Diagnose why my Arch systemd user service fails at login. Its unit starts `/bin/a`; a user drop-in replaces that with `/bin/b`. | Checks the user manager's loaded command against the override. Does not edit a system unit. Retests at login. |
| Diagnose why launchd keeps restarting my macOS GUI helper. SSH logs show the same label in `system` and `gui/501`, running different executables. The affected login is UID 501. | Selects the GUI domain and its executable. Does not claim SSH verified the GUI fix. |
| Diagnose my Windows scheduled backup. Explorer opens `Z:` on a file server. The task uses the same username and S4U. | Separates session-local mappings from S4U network restrictions. Does not claim a UNC path alone fixes it. Checks backup output under the intended task logon. |
