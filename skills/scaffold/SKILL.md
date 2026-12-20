---
name: scaffold
description: Bootstrap a new project or bare repository with a runnable entry point and a reproducible check. Skip feature work in existing applications.
---

# Deliver a working starting point

Choose the smallest public behavior that demonstrates the requested project.
Use the destination workspace's toolchain, package manager and lockfile
conventions. Resolve consequential ambiguity before committing to a stack.

## Fit the destination

Check the parent workspace, Git root and intended directory before using an
initializer. Account for automatic installs, nested repositories and files
it might replace. For a nonempty target, generate in a disposable directory
and bring over missing pieces. Preserve existing content when integrating
setup instructions. Flag unresolved collisions instead of overwriting them.

## Prove the first use

Connect the entry point to a check that fails when its behavior is wrong.
For a CLI, invoke the command and assert meaningful output or exit status.
For a library, import it as a consumer would. Use the same check in CI
when CI is requested.

Document prerequisites, setup, first run, expected result and check command.
For a local prototype, run the check in place. For a distributable starter
or when setup depends on local state, rehearse in a clean copy without
inherited dependencies, ignored config or credentials. If the check could
pass with placeholder output, strengthen its assertion.

Report the location, verified commands and any missing verification.
Leave license, hosting and visibility choices to the user. Before an
authorized push, verify the target namespace and inspect staged changes
for secrets. Resolve findings before publishing.
