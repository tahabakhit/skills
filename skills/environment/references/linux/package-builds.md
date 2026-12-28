# Linux package builds

Use this workflow to change a package recipe, rebuild against new dependencies,
or verify a package artifact. Determine the package format, target release and
architecture from the project and user request. Inspect the repository's
existing build and test entry points before choosing tooling.

1. Review the recipe and everything it can execute, including patches, hooks
   and install or upgrade scripts. Confirm source version and provenance.
   Resolve checksum or signature mismatches against the intended source.
2. Identify whether the failure is in source, patches, build dependencies,
   package assembly, or runtime compatibility. For an ABI mismatch, compare
   the expected library with the one supplied by the target distro.
3. Build as an unprivileged user with the project's supported clean build
   environment. Separate build, test and runtime dependencies. Use a reviewed
   recipe even in a clean dependency environment, and keep credentials and
   unrelated host state out of the build.
4. Inspect the finished artifact's version, architecture, files, permissions,
   dependencies, and transaction hooks. Where upgrade, install or removal
   behavior matters, test that operation in a disposable target matching the
   intended distro. Report what was built and what was exercised separately.

For a PKGBUILD, including an AUR recipe, open
[Arch package recipes](distributions/arch/pkgbuild.md). For a Fedora RPM spec,
open [RPM builds](distributions/fedora/rpm.md). For other formats, use the
project's supported tooling and the target distro's packaging documentation.
