---
name: macos
description: "Diagnose and administer macOS hosts and desktops. Use for launchd, login items, permissions and Gatekeeper, Homebrew, Xcode tools, Apple silicon and Rosetta, DNS and VPN, APFS, Time Machine, and Recovery. Use chezmoi for source changes to managed dotfiles."
---

# macOS administration

Identify the affected Mac, release and build with `sw_vers`, and find the
affected user and session. Establish whether the failure occurs in one app,
one session, or across the system. Terminal, SSH, GUI apps, and launchd jobs can
have different environments, architectures, and privacy permissions.

Find the owner of the failing layer. Work through the app, macOS setting,
package manager, device management, or dotfiles source that controls it. Use
installed manuals for command syntax and Apple documentation for the target
release. Open the reference that matches the symptom.

| Task | Reference |
| --- | --- |
| Services, launchd jobs, processes, hangs, or logs | [Administration](references/administration.md) |
| GUI apps, login items, preferences, displays, audio, or sleep | [Desktop](references/desktop.md) |
| Homebrew, app ownership, architecture, developer tools, or OS updates | [Software](references/software.md) |
| File access, privacy grants, app trust, or device management | [Security and privacy](references/security.md) |
| Connectivity, scoped DNS, proxies, VPN, or listening ports | [Networking](references/networking.md) |
| Disk space, APFS, backups, boot failure, or Recovery | [Storage and recovery](references/storage-recovery.md) |

Start with scoped read-only evidence. Keep raw diagnostics and identifiers local.
Before an authorized change, identify the exact target, interruption and way
back. For boot, access or networking changes, confirm that the recovery path
works before proceeding. Repeat the original operation in the affected context
and identify any checks that still need a login session, restart, or hardware.
