# A cross-harness auditor

## Implementation status, 2026-12-18

A separate private local project named `agent-audit` now holds the Go
module, legacy Pi entry point and optional extension. The upstream package
is marked private and unlicensed. The source stays outside this MIT catalog.
The [harness skill](../skills/harness/references/skill-audit.md) can consume
the CLI when present. It still works without it.

The first version has a capability query, scoped Pi diagnostics and two
explicit JSONL trace adapters. The Codex reader targets the documented
[exec JSON stream](https://developers.openai.com/codex/noninteractive/).
Synthetic tests exercise successful, missing and failed reads and absent
matches. The extracted Pi adapter passed the offline packed smoke test.
The [staged review fixture](../tests/outcomes.md) checks changes to the
index and working copy independently of the agent's findings.

No distribution, automatic discovery of Codex histories, cross-client
snapshot conversion, model trials or consumer cutover has occurred. The
sections below describe the design and remaining acceptance criteria.

## Start with the existing tool

Extract the [pi-audit package](https://github.com/tahabakhit/pi-extensions/tree/ab131601bbbc8f39322c241e477c3ec5501e4807/packages/pi-audit)
into a separately released Go CLI. Keep one implementation and publish a
small skill for interpretation through the existing harness entry point.
Keep the Pi extension as an optional client. A second automatic audit skill
would compete with harness for the same requests. Split it only if users
need to install the audit workflow independently.

The [upstream manual](https://github.com/tahabakhit/pi-extensions/blob/ab131601bbbc8f39322c241e477c3ec5501e4807/packages/pi-audit/README.md)
already covers inventory, context, historical routing, snapshots, comparison
and repair. Its README blob matched GitHub main at review time. Preserve
that version as the migration reference. A copied manual would advertise
Pi-only behavior to other clients and drift as flags change.

There are two levels of portability. Any agent with shell access can call
an installed CLI to inspect Pi today. Inspecting that agent's own runtime
requires its own evidence source. Start with Pi and a second adapter for
explicitly supplied Codex traces. Validate the format against a pinned
client and synthetic fixtures before supporting automatic discovery.

## Ownership and boundaries

| Component | Reuse or move | Keep specific to the client |
| --- | --- | --- |
| Offline core | Report envelope, diagnostics, time windows, aggregation, redaction, snapshot comparison and CLI output | Evidence interpretation and trust decisions |
| Pi adapter | Preserve existing parser and fixtures as the compatibility baseline | Settings, package discovery, branch ancestry, Pi trust, Codemode, release heuristics and repair |
| Live extension | Consume the versioned report and render findings | Pi commands, permission narrowing, editor drafts and consent for isolated model review |
| Skill | Determine scope, choose evidence, investigate counterexamples and propose a regression case | Select only capabilities actually available in the target client |
| Evaluation runner | Replay fixtures separately with explicit budget and tool isolation | Launch flags, invocation syntax, model settings and trace extraction |

The Go package currently shares a single main package. Separate input
decoding from aggregation before moving code. Preserve the upstream
private status and LICENSE.harness notice, Go tests, packed smoke checks and
platform builds. Keep the Python analyzer as a standalone fallback while
the CLI is optional. Use the existing TestPythonOracle differential test
to detect divergence on shared behavior. Do not copy another parser here.

## Proposed report contract

- Record schema, adapter and client versions, capability coverage, scope,
  observation time, source, window and limits. Reject comparisons across
  incompatible scopes, adapters or schemas. Keep old Pi snapshots readable
  through the legacy command or provide an explicit migration.
- Separate declared, visible, explicitly invoked, expanded, read and
  behaviorally verified states. Each observation carries its evidence kind,
  turn, order and workload identifier where available. A missing signal is
  unknown unless the adapter can demonstrate complete coverage.
- Keep the executing client separate from the audited client. Record model
  and effort per event when available. Preserve client usage semantics.
  Never add linked runs twice or compare incompatible cache denominators.
- Retain symbolic resource IDs, local-only processing, bounded inputs,
  private snapshots and expiring acknowledgements. Omit bodies, arguments,
  paths, credentials and raw transcripts by default. Avoid executing
  inspected projects, configuration, plugins or credential helpers.
- Default the new interface to static checks. Require explicit history scope.
  The old bare Pi invocation scans seven days across projects. Preserve that
  only through a documented compatibility path. Keep Pi repair separate
  with preview, approval token, source checks, backup and rollback.
- Preserve exit codes 0 for no unacknowledged findings, 1 for findings and
  2 for usage, scope or report errors. Surface incomplete coverage even
  on exit 0. Unsupported reports must never look like successful empty scans.

## Migration gates

1. Freeze Pi behavior on synthetic fixtures. Check CLI JSON, old snapshot
   comparison, incomplete scans, untrusted project settings, redaction,
   unique session selection and the existing extension against the extracted
   binary. Keep the old entry point working during the transition.
2. Add a capability query and a second trace reader. Replay equivalent
   requests through both adapters, including automatic injection without a
   read, an explicit command, a failed read, a late read, a retry and a
   missing tool result. Assert equivalent observations only where supported.
3. Exercise a real distinction. Give both clients a staged bug hidden by
   an unstaged fix. Verify index and worktree hashes before and after.
   Score whether the finding describes the staged bug independently of
   the recorded skill read. Use the [outcome suite](../tests/outcomes.md).
4. Release the CLI independently, pin a compatible report version in the
   extension and verify offline installation on supported platforms. Move
   consumers before removing the original package. Keep basic skill use
   functional on a machine without the binary.

A change in correction counts after a release is a lead. Check workload
mix, competing skills, tool availability and model changes before claiming
that a rewrite helped. An audit should be useful without paying for inference.
