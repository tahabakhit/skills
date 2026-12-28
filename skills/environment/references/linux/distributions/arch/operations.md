# Arch-family operations

Confirm the distro and check effective repository order with
`pacman-conf --repo-list`. Use the derivative's release guidance where
appropriate. On CachyOS, read [CachyOS-specific operations](cachyos.md) when
repository tiers, kernels, hardware profiles or scheduling affect the task.
Use this reference for ordinary pacman transactions and recovery on either
distribution.

## Package state and transactions

- Correlate the first failing step or hook with `/var/log/pacman.log`. Determine
  whether sync databases were refreshed and whether the upgrade completed before
  proposing a follow-up installation.
- For a file conflict, query its owner with `pacman -Qo "$path"`. Inspect
  the installed package with `pacman -Qi "$pkg"` and check for missing files
  with `pacman -Qk "$pkg"`. Establish an unowned file's purpose before removing
  or replacing it.
- Check distro news before upgrading. If installed, `checkupdates` checks
  updates from configured repositories using separate sync databases. Exit
  status 2 means it found no updates. An AUR package needs its own check.
- Keep refresh and upgrade in the same transaction. Review an authorized
  `pacman -Syu` transaction, including any requested new package, before
  invoking it. A standalone `pacman -Sy` can leave the machine exposed to a
  partial upgrade. Diagnose clock, mirror, and keyring errors before changing
  signature settings. Use specific ownership evidence for file conflicts.
- Compare `.pacnew` and `.pacsave` files with local configuration and merge
  deliberately. To identify an AUR package's origin or inspect a helper's
  transaction, read [AUR](pkgbuild.md#aur). For a rebuild, use
  [Arch package recipes](pkgbuild.md).

## Upgrade and boot recovery

Before a kernel or boot change, check free space on the affected boot mounts,
the active boot entry, transaction hooks, the installed and running kernels,
matching external modules, and the rescue route. Verify what any snapshot
covers, including the EFI partition and separate mounts.

For an interrupted transaction, determine whether a package manager still owns
the lock. Confirm whether the failure is in the package database, downloads,
disk space, a hook, a rebuilt dependency, or a kernel artifact. Preserve
rollback packages and any known-working kernel entry while repairing the
affected step. When repair requires a live or chroot environment, identify the
actual root and boot mounts before regenerating artifacts.

After repair, check the package operation and relevant hooks. A running kernel
can predate the installed kernel. Verify the selected kernel, driver or
service, and the original symptom after any authorized reboot.
