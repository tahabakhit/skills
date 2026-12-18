---
name: macos
description: Diagnose macOS launchd jobs, desktop apps, permissions, networking and storage, or manage Homebrew, Xcode, Time Machine and Recovery.
---

# Trace the macOS launch context

Identify the affected account, process and launch path. Terminal, SSH,
GUI apps and launchd can use different environments, architectures and
privacy grants. Use `sw_vers` on the target when the build matters.
For a launchd issue match the loaded domain, label and executable before
editing a plist. A service manager or app may own the definition.

| Decision | Reference |
| --- | --- |
| Which job failed, why a process hangs or which logs matter | [Administration](references/administration.md) |
| What owns a login item, preference, display, audio or sleep issue | [Desktop](references/desktop.md) |
| Which architecture, Homebrew installation, Xcode tools or update applies | [Software](references/software.md) |
| Whether access fails at file permissions, privacy, Gatekeeper or management policy | [Security](references/security.md) |
| Which route, scoped DNS resolver, proxy, VPN or listener is involved | [Networking](references/networking.md) |
| Whether APFS space, a Time Machine backup or a recovery path is usable | [Storage and recovery](references/storage-recovery.md) |

Keep raw diagnostics local. Before changing boot, networking or access,
establish how to recover. Retest from the original process or login.
If only SSH is available, identify the GUI check still outstanding.
