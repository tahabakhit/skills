---
name: linux
description: "Diagnose Linux hosts and desktops, handle distro updates and recovery, or build Linux packages. Use for services, storage, networking, Wayland/X11, audio and portals, Arch and CachyOS, PKGBUILDs and AUR, Fedora, and RPM."
---

# Linux

Separate the running kernel from the userspace in `/etc/os-release`.
A container may report the host kernel; a package recipe may target
neither system. For desktop failures, probe the affected login session.
For a service, identify the owning system or user manager and inspect its
effective unit including overrides before changing a package default.

| Task | Reference |
| --- | --- |
| Services, logs, disks, mounts, resource pressure, routing or DNS | [Administration](references/administration.md) |
| Graphical sessions and apps, Wayland/X11, displays, PipeWire, screen sharing or portals | [Desktop](references/desktop.md) |
| Build a package, change a PKGBUILD or RPM spec, or diagnose a build failure | [Package builds](references/package-builds.md) |
| Pacman transactions, AUR package origin, upgrades, boot, drivers or tuning on Arch and CachyOS | [Arch-family operations](references/distributions/arch/operations.md) |
| DNF/RPM transactions, Fedora upgrades, rpm-ostree, bootc, or SELinux | [Fedora operations](references/distributions/fedora/operations.md) |

Before a change that could break boot or remote access, confirm a usable
fallback. Retest from the affected session, not just a privileged shell.
