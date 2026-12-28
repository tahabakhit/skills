# CachyOS

Verify the installed CachyOS component that affects the task. For normal
transactions or PKGBUILD work, use [Arch-family operations](operations.md) or
[Arch package recipes](pkgbuild.md).

## Repositories and CPU tiers

Read the effective repository order with `pacman-conf --repo-list`, including
repos brought in by includes. Check current CachyOS compatibility guidance
against CPU features exposed to the actual host or VM. A CPU brand or
`uname -m` only identifies part of that contract. Treat a tier change as a
coordinated package migration. Preserve repository priority and signature
policy while diagnosing incorrect package selection.

## Kernels, drivers, and boot

Compare `uname -r` with the installed kernel and driver packages queried
through `pacman -Q`. Use `lspci -nnk` to identify bound PCI drivers. For
external modules, determine whether the module is packaged per kernel or built
with DKMS. Where DKMS is in use, compare `dkms status` and the headers for the
kernel that will boot. Where chwd is installed, inspect its supported commands
and list the applicable hardware profiles before proposing a profile change.
A listed profile says nothing about the driver currently bound.

Identify the real boot manager and mounted boot paths. Keep a known-good entry
and kernel available during testing. After an authorized reboot, check the
running kernel, driver binding and original symptom before retiring the
fallback. See [Arch upgrade and recovery](operations.md#upgrade-and-boot-recovery)
for pacman and boot-artifact repair.

## Scheduler and tuning

Distinguish CPU scheduling, frequency policy and block I/O. Before changing
sched-ext, identify the running kernel's support, active scheduler and its
owning service or manager. Preserve package defaults and use a supported local
override. Compare one policy change against the same workload and power mode,
with comparable thermals. Verify the active policy before interpreting the
benchmark and restore the baseline if the experiment adds regressions.
