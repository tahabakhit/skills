---
name: scaffold
description: Bootstrap a new project or bare repository with a working entry point and a check that reproduces from a clean copy. Not for product design or adding features to an existing application.
---

# Scaffold a repository

1. Resolve the destination, stack and smallest observable result from the
   request and workspace. Ask only about consequential gaps. Check the
   parent workspace and Git root before running an initializer: it might
   create a nested repository, overwrite files or install dependencies.
   In a nonempty directory, generate a comparison in a temporary directory
   and bring over only missing pieces. If a generated file conflicts with
   an existing one, preserve the original and explain any remaining gap.
2. Use the stack's existing toolchain and lockfile conventions. Connect one
   public entry point to one check: invoke the CLI and assert its output or
   import the library and verify a result. A generated placeholder test
   doesn't count. If CI is requested, run that same command there.
3. Document prerequisites, setup, first run, expected result and check command.
   Rehearse the README in a clean copy containing only intended project files,
   without local dependencies, ignored config or credentials. Verify that the
   check exercises the promised behavior. If a placeholder could pass,
   introduce a wrong result in the disposable copy, confirm the expected
   failure, then restore and rerun. A missing dependency is no such proof.
4. Report the location and exact commands verified. Don't infer a license,
   hosting provider or visibility. Before an authorized push, check the remote
   namespace and scan staged changes for secrets. Stop on findings.
