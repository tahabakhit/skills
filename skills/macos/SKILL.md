---
name: macos
description: "Diagnose and administer macOS hosts and desktops. Use for launchd, login items, permissions and Gatekeeper, Homebrew, Xcode tools, Apple silicon and Rosetta, DNS and VPN, APFS, Time Machine, and Recovery."
---

# macOS administration

Check the build with `sw_vers`. Reproduce in the affected launch context:
Terminal, SSH, GUI apps and launchd jobs can differ in architecture,
environment and privacy grants even for the same user. For launchd, match
the job label to its loaded domain and executable before changing a plist.
If only SSH is available, mark GUI validation as outstanding.

| Task | Reference |
| --- | --- |
| Services, launchd jobs, processes, hangs, or logs | [Administration](references/administration.md) |
| GUI apps, login items, preferences, displays, audio, or sleep | [Desktop](references/desktop.md) |
| Homebrew, app ownership, architecture, developer tools, or OS updates | [Software](references/software.md) |
| File access, privacy grants, app trust, or device management | [Security and privacy](references/security.md) |
| Connectivity, scoped DNS, proxies, VPN, or listening ports | [Networking](references/networking.md) |
| Disk space, APFS, backups, boot failure, or Recovery | [Storage and recovery](references/storage-recovery.md) |

Keep raw diagnostics local. Verify a recovery path before changes to boot,
access or networking. A successful shell test doesn't verify a GUI fix.
