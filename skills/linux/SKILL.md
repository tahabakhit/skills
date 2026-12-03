---
name: linux
description: "Diagnose Linux hosts and desktops, handle distro updates and recovery, or build Linux packages. Use for services, storage, networking, Wayland/X11, audio and portals, Arch and CachyOS, PKGBUILDs and AUR, Fedora, and RPM."
---

# Linux

Identify the affected host, VM, container, or login session before running
commands. For host work, check `/etc/os-release`, the running kernel as
relevant, and the owner of the failing subsystem. The host kernel and a
container's distribution can differ. For a package build, identify the target
distro, release and architecture from the recipe and user request. The build
machine can differ from the target.

Open the reference that matches the task.

| Task | Reference |
| --- | --- |
| Services, logs, disks, mounts, resource pressure, routing or DNS | [Administration](references/administration.md) |
| Graphical sessions and apps, Wayland/X11, displays, PipeWire, screen sharing or portals | [Desktop](references/desktop.md) |
| Build a package, change a PKGBUILD or RPM spec, or diagnose a build failure | [Package builds](references/package-builds.md) |
| Pacman transactions, AUR package origin, upgrades, boot, drivers or tuning on Arch and CachyOS | [Arch-family operations](references/distributions/arch/operations.md) |
| DNF/RPM transactions, Fedora upgrades, rpm-ostree, bootc, or SELinux | [Fedora operations](references/distributions/fedora/operations.md) |

Collect evidence before modifying the failing layer. For a change that can
interrupt boot or remote access, confirm the affected target and usable fallback
before activation. After an authorized change, retry the original operation in
the affected context and state which boot, login, or hardware checks remain.
