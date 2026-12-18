---
name: linux
description: Diagnose Linux hosts, systemd services and desktops, recover Arch, CachyOS or Fedora systems, or build Linux packages including PKGBUILDs and RPMs.
---

# Find the Linux environment that owns the problem

Identify where the failing action runs. A container can share the host
kernel while using a different userspace. A package can target a third
environment. Use the relevant release, architecture and manager for the
decision. For a supplied log or build recipe, start with its target.

| Symptom or task | Relevant checks |
| --- | --- |
| Service, boot log, mount, resource pressure, DNS or routing | [Administration](references/administration.md) |
| Login, Wayland/X11, display, PipeWire, capture or portal | [Desktop](references/desktop.md) |
| Package build, dependencies, artifact or install test | [Package builds](references/package-builds.md) |
| Pacman, AUR provenance, Arch upgrades or boot recovery | [Arch operations](references/distributions/arch/operations.md) |
| CachyOS repositories, CPU tiers, kernels or tuning | [CachyOS](references/distributions/arch/cachyos.md) |
| DNF, RPM transactions, rpm-ostree, bootc or SELinux | [Fedora operations](references/distributions/fedora/operations.md) |

For services, identify the system or user manager and inspect the effective
unit and overrides. For desktops, use the affected login session. A command
that succeeds as root can bypass the original failure.

Before risking boot or remote access, identify a usable fallback. Verify
the original operation in the affected context. If that context is
unavailable, distinguish the configuration checked from the retest still due.
