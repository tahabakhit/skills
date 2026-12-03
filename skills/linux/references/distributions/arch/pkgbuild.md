# Arch package recipes

PKGBUILDs are used for official Arch packages, local recipes, and AUR packages.
Use the [shared package-build checks](../../package-builds.md) for source review,
build isolation, and package verification.

Before a tool sources a PKGBUILD, inspect its top-level shell statements, build
functions and any `.install` script. Treat metadata extraction that evaluates
the PKGBUILD as execution. Use the clean build workflow supported by the
project. Keep the Arch dependency fields `depends`, `makedepends` and
`checkdepends` aligned with what the installed package, the build and the tests
actually need.

## AUR

`pacman -Qm` lists installed packages missing from the configured sync
databases. Determine whether the package is from AUR, a local build, or a repo
that is no longer configured. Inspect what an AUR helper is about to build and
what transaction it will pass to pacman. Use
[Arch-family operations](operations.md#package-state-and-transactions) for
system dependency changes.

When maintaining an AUR submission, regenerate its tracked `.SRCINFO` from
the reviewed final PKGBUILD and inspect the diff. Report the build, any
workstation installation, and any publication as separate outcomes.
