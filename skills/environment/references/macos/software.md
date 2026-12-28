# macOS software and toolchains

Determine how the exact app or binary was installed. Apple software, the
App Store, an app's updater, a package manager, a vendor installer, and device
management have different update and removal paths. Use the same owner for
repairs. A `pkgutil --pkg-info "$receipt"` result establishes a receipt. Confirm
the actual file or application separately before treating it as installed.

## Apple silicon, Intel and Rosetta

- In the failing shell, compare `arch`, `command -v tool`, and `file "$binary"`
  after resolving the executable. On Apple silicon,
  `sysctl -in sysctl.proc_translated` can show whether that command context is
  translated (`1`). Observe the **Kind** of the affected running app in
  Activity Monitor. Finder's Get Info describes the app bundle and any Rosetta
  launch option. Check the helper process separately when it is affected.
- For a load error, check the binary and the plugin, library or helper it
  loads. A process and its dynamically loaded code must use matching
  architectures. Prefer native or universal builds. Apple's current plan
  provides general-purpose Rosetta through macOS 27 and limits macOS 28
  support to certain older games. Check the target release and app vendor
  before relying on translation for an upgrade. [Apple Rosetta technical guide](https://developer.apple.com/documentation/Apple-Silicon/about-the-rosetta-translation-environment)

## Homebrew

- Run `command -v brew`, `brew --prefix` and `brew --version` in the affected
  shell. `/opt/homebrew` is the standard Apple silicon prefix and `/usr/local`
  is the standard Intel prefix. Migration or a translated terminal can leave
  both in use. Diagnose the shell and installed package in the selected prefix
  before changing PATH or touching the other installation. [Homebrew common issues](https://docs.brew.sh/Common-Issues#multiple-homebrew-installations)
- Check the installed formula or cask with `brew list --versions "$formula"`
  or `brew list --cask --versions "$cask"`. Inspect the exact target and
  dependencies before an authorized transaction. Keep formulae, casks,
  versioned runtimes, and services under their own manager. For service scope,
  use [administration](administration.md#launchd-jobs).
- Read a Brewfile before evaluating it. It is Ruby. Use `brew bundle check`
  on a trusted file to check declared dependencies. `brew bundle install --no-upgrade`
  skips routine upgrades while still allowing dependency changes needed for
  installation. Inspect the transaction and any installer prompts. Choose a
  scoped transaction for repairs. [Homebrew Bundle](https://docs.brew.sh/Brew-Bundle-and-Brewfile) · [brew manual](https://docs.brew.sh/Manpage)

## Xcode, Command Line Tools and macOS updates

Use `xcode-select --print-path` to identify the active developer directory,
`xcrun --find clang` to see the selected compiler, and
`pkgutil --pkg-info com.apple.pkg.CLTools_Executables` for the standalone
Command Line Tools receipt. Xcode can supply the tools without this receipt.
When comparing Xcode installations, set `DEVELOPER_DIR` for the single test
command. The global selection affects other projects. [Apple tool selection](https://developer.apple.com/documentation/xcode/configuring-command-line-tools-settings) · [Command Line Tools](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools/)

Handle OS updates through Software Update or the device-management owner.
Confirm the build, compatibility, available space, recovery access, and a
recent recoverable backup before approval. `softwareupdate --list` can
contact Apple's update service. `softwareupdate --list-full-installers`
reports compatible full installers and is a different catalogue. After an
update, verify the new build with `sw_vers` and retest the toolchain or app
that motivated the change. [Apple installation guidance](https://support.apple.com/en-us/102662)
