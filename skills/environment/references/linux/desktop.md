# Linux desktop

Run session checks as the affected user in the affected graphical session, not
under sudo or from an unrelated SSH shell. Determine whether one app, one user
or the whole machine is affected, and how the app was installed. In the session,
`XDG_SESSION_TYPE` and `XDG_CURRENT_DESKTOP` help identify the session and
desktop. From elsewhere on a logind system, use `loginctl list-sessions` then
`loginctl show-session "$session" -p Type -p Desktop -p Remote` for the selected
session rather than inspecting the SSH shell's environment.

Identify the compositor, panel or shell, portal backend, and app as needed.
They can have separate configuration and release cycles. Before editing a
setting, check its owner and use documentation for the running component's
version. A package update can leave the previous version running until the
next login.

## Isolate the failing layer

- **Display and input:** If one app fails, compare a Wayland-native app with an
  Xwayland app when applicable. On Wayland, use compositor or desktop display
  settings to inspect physical outputs; `xrandr` against Xwayland is not
  authoritative for them. If the failure spans sessions and starts after a
  kernel or driver update, inspect `lspci -nnk` and relevant kernel logs. For
  package or driver repair, select the affected distro's guidance, such as
  [Arch-family operations](distributions/arch/operations.md) or
  [Fedora operations](distributions/fedora/operations.md).
- **Audio:** On PipeWire with WirePlumber, use `wpctl status` to compare
  devices, sinks, sources and streams. No device, wrong default, wrong app route
  and muted output are different problems. Inspect the relevant user service
  logs before restarting the audio stack; do not use root to control a user's
  PipeWire session.
- **Flatpak and portals:** Determine the app ID and installation scope. Inspect
  `flatpak info --show-permissions "$app"` and
  `flatpak override --user --show "$app"`; inspect system and global overrides
  when relevant. If the app is installed in both scopes, select `--user` or
  `--system` for `flatpak info`. Static permissions are not evidence that a
  portal request succeeded. For file dialogs or screen sharing, compare with
  another app in the same session and inspect the user journal for the portal
  and selected desktop backend. Do not grant broad filesystem or device access
  as a diagnostic shortcut.

If the fault is a system service or resource problem, use
[host administration](administration.md). For a confirmed Fedora SELinux or
deployment issue, use the matching section in
[Fedora operations](distributions/fedora/operations.md).

Prefer a targeted, reversible setting change. Preserve existing settings and get
confirmation before restarting the compositor or display manager, logging out,
or resetting a profile. Test the same app and operation in the same session
after the change; mention whether the fix is per-app, per-user or system-wide.
