# macOS host administration

Record the failing action and time first. Use `sw_vers` for the release and
build, `sysctl -n hw.model` when model differences matter, and `id` for the
current account. Identify the original process or login context before
comparing environments. Collect individual facts instead of a full hardware
report or an environment dump.

## launchd jobs

Identify the job label, execution user, owner and domain. Jobs in
`~/Library/LaunchAgents` belong to a user, `/Library/LaunchAgents` provides
per-user jobs, and `/Library/LaunchDaemons` provides system jobs. Leave
Apple-owned `/System/Library` definitions with the OS. App-bundled helpers
registered through Service Management and Homebrew-managed services should
be controlled by their owner. [Apple launchd guide](https://support.apple.com/en-mide/guide/terminal/apdc6c1077b-5d5d-4d35-9c19-60f2397b2369/mac) · [Service Management](https://developer.apple.com/documentation/servicemanagement/)

- Inspect one job with `launchctl print "gui/$uid/$label"`,
  `launchctl print "user/$uid/$label"`, or `launchctl print "system/$label"` in
  its actual domain. A GUI domain requires a GUI login. From SSH, identify the
  intended login and UID separately. `stat -f '%Su' /dev/console` can help
  identify the current console user. A fast-user-switching setup may have
  other GUI sessions. Treat `launchctl print` as diagnostic output whose
  format may change.
- When the loaded program differs from a plist on disk, check for another
  domain or a stale registration before editing either. Compare the loaded
  executable and arguments with the intended job under the affected UID.
- For a plist-backed job, `plutil -lint "$plist"` checks syntax. Inspect its
  `Label`, `ProgramArguments`, executable, working directory, and log paths.
  `ProgramArguments` is an argument vector. Use explicit paths and an
  explicit shell if shell syntax is required. GUI and launchd processes can
  see a different `PATH` from an interactive shell.
- Correlate registration and exit status with the incident. An idle job can
  be normal for an on-demand service. Check the socket, timer, or other trigger
  if it never starts. If disabled state matters, inspect the exact label in
  `launchctl print-disabled "$domain"`. Avoid exposing unrelated labels or
  environment values from these outputs.
- For a Homebrew service, use `brew services info "$formula"` in the owning
  context and correlate its label with launchd. Running `brew services` under
  sudo changes the scope to system services. [Homebrew services](https://docs.brew.sh/Manpage#services-subcommand)

For an authorized change to a plist you own, keep the prior definition and
registration state. Use the installed `man launchctl` and `man launchd.plist`
to distinguish `bootstrap`, `bootout`, `enable` and `kickstart`. Restarting a
registered job and replacing its definition are separate operations. Verify
the job in the same domain and exercise the operation it serves.

## Processes, pressure and logs

- Use Activity Monitor to identify the process and observe CPU, memory pressure,
  swap, and Energy during reproduction. A high memory total alone is weak
  evidence of pressure. Use the process's **Kind** there to check whether an
  individual running app is translated. For a hang, sample that process from
  Activity Monitor before proposing a force quit. [Activity Monitor](https://support.apple.com/guide/activity-monitor/welcome/mac) · [Memory pressure](https://support.apple.com/en-euro/guide/activity-monitor/-actmntr1004/mac)
- Use a bounded unified-log query such as
  `log show --last 10m --predicate 'process == "example-worker"'`, substituting
  the actual executable name. Use `man log` for predicates and flags on the
  target release. Start with the time, process, or subsystem closest to the
  failure. Distinguish absent messages from incomplete access or retention.
- For a crash or spin, use Console's Reports view to select the matching event
  by process and timestamp. Share the termination reason or relevant frames
  instead of the full report. [Console reports](https://support.apple.com/en-asia/guide/console/cnsl664be99a/mac)
