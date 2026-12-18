# Audit agent behavior with the harness skill

The [harness skill](../skills/harness/SKILL.md) owns the workflow. The
optional [private Agent Audit CLI](https://github.com/tahabakhit/agent-audit)
collects local evidence for Pi and Codex. No Pi extension, profile or
startup hook is required. The CLI is distributed separately from this
MIT-licensed catalog. The skill works without it.

## Installation and migration

Install the harness skill like any other skill in this catalog. For CLI
reports, select a [release](https://github.com/tahabakhit/agent-audit/releases)
for Linux or macOS and amd64 or arm64. Verify the archive against the
release SHA256SUMS, extract into an empty directory and put agent-audit
on PATH. Check `agent-audit capabilities` before choosing a report.

The standalone command replaces the old /audit extension and pi-audit
binary. Use `agent-audit pi` for Pi diagnostics. History requires an
explicit scope. Existing installations may retain old files. Check which
profile owns them before removing local copies. No migration of settings
or history is needed to use the skill.

## Evidence and limits

Use the [skill audit procedure](../skills/harness/references/skill-audit.md)
to distinguish discovery, selection and the result. Check the installed
client and model before interpreting historical evidence. Setup reports
show candidates. A missing file read can mean the skill was injected.
A successful read cannot establish that a rule affected a decision.

Keep reports local. Check skipped records, missing results, time ranges
and workload before comparing counts. Pi and Codex expose different tool
and cache semantics. Codex exec wrapper status describes the wrapper
alone. Supplied rates give an estimate for one tariff. Absent pricing
is unknown. No scheduled collection, model calls or automatic repairs
are part of the skill.

The [staged review exercise](../tests/outcomes.md) demonstrates how to
check the result independently of trace evidence. It measures changes
to the index and working copy. A reviewer still grades the finding.
