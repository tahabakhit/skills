# Linux host administration

Identify the failing operation, its timestamp, the affected user, and the
relevant namespace. Confirm which init or network manager owns the operation
before using its commands. Start unprivileged and keep logs bounded to the
incident. Select useful fields or redact locally before sharing evidence.

## Services and boot

- With systemd, use `systemctl --failed` to find candidate failures and
  `systemctl status "$unit" --no-pager` for the target. Correlate the first
  failure with `journalctl -b -u "$unit" -n 100 --no-pager`. Use
  `journalctl --list-boots` before looking for a previous boot.
- For user services, run `systemctl --user` and `journalctl --user` in the
  affected user's context. Check socket or timer activation and the target
  service together. A timer can fire while its service still fails.
- Compare the on-disk unit and drop-ins from `systemctl cat "$unit"` with
  the loaded properties from `systemctl show "$unit" -p FragmentPath -p
  DropInPaths -p NeedDaemonReload`. Use `--user` on both for a user unit.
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

Use the `backup-restore` skill for backup coverage, integrity checks, and
scoped restore drills.

For broad instability, correlate time-bounded memory pressure, OOM events,
CPU or I/O pressure, space, and service failures with the incident and recent
changes. Run only probes relevant to the affected host, with output and time
limits. An inaccessible journal, absent utility, or probe timeout leaves a gap
in the evidence.

## Networking and DNS

Work outward from the affected application. Use `ip -br address`, `ip route`,
`getent ahosts "$name"`, or `ss -lnt` as appropriate to check address, routing,
resolution, and local listeners. Check transport, TLS and application response
separately when needed. Use `nmcli device status` for NetworkManager and
`resolvectl status` for systemd-resolved. Keep the current remote route and
rescue access usable before changing networking or mounts.
