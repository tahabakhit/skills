# Linux host administration

## Services and boot

- Match the incident to the boot with `journalctl --list-boots`. A query
  scoped to the current boot can miss the failure that forced a reboot.
- For user services, run `systemctl --user` and `journalctl --user` in the
  affected user's context. Check socket or timer activation and the target
  service together. A timer can fire while its service still fails.
- Compare the on-disk unit and drop-ins from `systemctl cat "$unit"` with
  the loaded properties from
  `systemctl show "$unit" -p FragmentPath -p DropInPaths -p ExecStart -p NeedDaemonReload`. Use `--user` on both for a user unit.
  Keep credential-bearing output local. Edit the owning
  configuration or a supported drop-in. Reloading unit definitions and
  restarting a service are separate operations.
- For an earlier boot failure, establish which kernel, boot entry, and
  filesystems were actually used. If an upgrade or driver build introduced the
  failure, follow the package or deployment procedure for that distro.

## Storage and resource pressure

Check device and mount relationships with
`lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS` and `findmnt --target "$path"` for
an affected existing path. Trace the target in the correct namespace. A missing
mount can cause writes to land in its parent filesystem. Use `df -h -- "$path"`
and `df -i -- "$path"` to distinguish capacity from inode exhaustion. If logs
show I/O errors, preserve readable data before attempting repair.

Correlate pressure stalls and OOM events with the failure time. For a
systemd service, check the unit's cgroup limits and memory events even if
the host has free memory.

## Networking and DNS

Check the route to the destination and the listener in the affected process's
network namespace. Host loopback and a container's loopback are distinct.
Compare `getent ahosts "$name"` in the target userspace with the app's own
lookup. On systemd-resolved, inspect per-link DNS routing domains with
`resolvectl status` before changing a VPN or replacing `/etc/resolv.conf`.
