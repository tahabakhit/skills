# Fedora RPM builds

Use the [shared package-build checks](../../package-builds.md) for source
review, build isolation, and package verification. Determine the Fedora
release and architecture from the spec's build target and repository tooling.

Inspect the spec's conditionals, macros, scriptlets and subpackages. Verify
which dependencies are declared in `BuildRequires` and which belong in the
resulting packages. Use the project's clean build target, including its Mock
configuration where supplied. Review the resulting RPMs for the intended
release, including metadata and file ownership across subpackages.

For a solver conflict or an installation on the live host, use
[Fedora operations](operations.md#dnf-and-rpm). For an image-based system,
check [deployment ownership](operations.md#atomic-desktops-and-bootc) before
choosing how to add the package.
