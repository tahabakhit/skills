# Fedora operations

Identify the Fedora release and whether the host is managed by DNF,
rpm-ostree, or bootc. A DNF executable inside Toolbox or another container
identifies only that environment.

## DNF and RPM

Check the installed DNF generation, enabled repositories, and transaction
history. Use `dnf5 repo list` on DNF5 or `dnf repolist` on DNF4. Use
`rpm -qf "$path"` to identify which package owns the file. Trace solver failures
to the conflicting package and repo, and review proposed replacements and removals
before changing them. Adding a third-party repo, trusting its signing key, and
allowing solver-driven erasures each changes the transaction's scope.

For changes to an RPM spec or a build failure, use [RPM builds](rpm.md).

For a release upgrade, confirm the edition's supported path, space, backup
coverage, compatibility of third-party repos, and recovery route. On DNF5,
`dnf5 system-upgrade download --releasever="$release"` stages an upgrade for
an offline reboot, so treat it as part of the authorized change. A history
undo depends on availability of the old packages. Check the booted release
and affected workload after the upgrade.

## Atomic desktops and bootc

Use `rpm-ostree status` or `bootc status` to determine the booted, pending,
and fallback deployments. Check the supported layering, rebase, or image
workflow for that edition and identify where the image is built. Flatpak and
Toolbox can provide application and development dependencies in their
respective scopes.

Preserve a usable deployment while testing changes. Verify which persistent
data and configuration a rollback covers separately from the system image.
After activation, check the booted deployment and the affected operation.

## SELinux

Check `getenforce` and correlate the incident with relevant AVC records when
the audit log is available. Distinguish an SELinux label or policy issue from
ordinary permissions and application sandboxing. Check expected labels or the
existing policy before choosing a persistent fix. Preserve enforcement while
investigating an unexplained denial.
