# macOS storage, backups and recovery

Identify the affected filesystem and Mac model before choosing a repair. For
media errors or intermittent detection, preserve accessible data and verify an
independent backup before attempting repairs. Choose the least disruptive
recovery action supported by the evidence.

## Space, APFS and backups

- Use `df -h "$path"` for space on the filesystem that serves the failing
  path. Use `diskutil list`, `diskutil apfs list`, and `diskutil info "$volume"`
  to map the mount point to its volume, container and physical store. APFS
  volumes share container space. Check the relevant volume group before
  comparing numbers from the UI, `df`, and a directory-size estimate.
- Use Disk Utility → View → Show APFS Snapshots on the affected volume.
  `tmutil listlocalsnapshots /` checks local Time Machine snapshots at the
  startup path. Time Machine can reclaim the space those snapshots use when
  needed. Investigate real write failures and backup health before proposing
  snapshot deletion. [Disk Utility snapshots](https://support.apple.com/en-ge/guide/disk-utility/dskuf82354dc/mac) · [Time Machine local snapshots](https://support.apple.com/en-us/102154)
- Use `tmutil status` for the current backup operation. Confirm the backup
  destination and last successful backup separately, then test an authorized
  restore of a representative file to a separate location and check the
  recovered contents. A local snapshot depends on the same disk. If
  encryption matters, `fdesetup status` shows FileVault state. Verify
  recovery-key access without collecting or exposing keys. [Time Machine](https://support.apple.com/en-gb/104984)

Use the `backup-restore` skill for backup coverage, integrity checks, and
scoped restore drills.

## Boot and disk recovery

- Classify the failure as a login problem, a startup problem, a missing
  startup volume, or a hardware symptom. Use Safe Mode to narrow startup
  software and Apple Diagnostics for suspected hardware, using the startup
  sequence for the target model. Record the startup behavior or diagnostic
  reference code. [Apple Safe Mode](https://support.apple.com/en-ie/guide/mac-help/mh21245/27/mac/27) · [Apple Diagnostics](https://support.apple.com/en-ie/102550)
- For an authorized filesystem repair, confirm a recoverable backup and use
  Disk Utility from Recovery for the startup disk. Show All Devices, then
  run First Aid on each volume from the last upward, then each container,
  then the device. If the disk is missing or the errors persist, record the
  failure and establish the backup and hardware condition before escalating
  to erase or replacement. [Apple First Aid sequence](https://support.apple.com/en-euro/102611)
- To enter Recovery on Apple silicon, hold the power button from shutdown
  until startup options load, then choose Options. On Intel, press Command-R
  immediately after power-on. Intel Internet Recovery key combinations can
  select different macOS versions. Identify the correct startup volume and
  required credentials before a reinstall or restore. On eligible Apple
  silicon or T2 Macs, firmware recovery is model-specific. A revive preserves
  data, while a restore erases the Mac. Follow Apple's procedure for the
  exact model and use the restore path only with explicit authorization and
  verified recovery material. [macOS Recovery](https://support.apple.com/en-us/102518) · [Apple firmware recovery](https://support.apple.com/en-us/108900)
