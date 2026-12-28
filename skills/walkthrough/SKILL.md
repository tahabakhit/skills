---
name: walkthrough
description: Guide someone through setup, provisioning, migration or a manual handoff when asked to walk them through it or generate an interactive script. Skip unattended work, ordinary troubleshooting, code tours and setup documentation.
---

# Guide only the parts a person needs to do

Use for requested guidance or an interactive handoff, not unattended setup,
code tours or a README. Find the first step requiring the person.
Check project examples, configuration and existing tools before asking for
information. Confirm the account, host, repository and environment before
consequential actions. A request for guidance alone does not authorize writes.

Choose the lightest useful format:

- **Live:** for a short task, give the next action, what to expect and how
  to confirm it. Wait at the actual handoff. Don't generate a script by default.
- **Hybrid:** perform the authorized steps you can verify, then pause for
  access, approval or physical interaction. Check the result before continuing.
  Don't ask the user to repeat work you can already verify.
- **Reusable:** when asked for a script or a repeatable procedure, adapt the
  [Bash template](templates/walkthrough.sh). For a one-off, use a scratch
  path. For a project deliverable, give a stable location and usage instructions.

For each step state who acts, where, what changes and how to tell it worked.
Verify unfamiliar dashboard labels against current documentation. Before
an irreversible step, name the impact and recovery options and obtain an
explicit decision. On refusal or uncertainty, stop dependent work.

- For keys, CI or vaults, map [credential destinations](references/credentials.md).
  Never ask for a secret in chat.
- For SSH, browser handoffs or constrained terminals, use
  [remote interaction](references/remote.md).
- For scripts, retries and interrupted work, follow the
  [stage and verification contract](references/verification.md).

Report verified outcomes, human attestations, skips and remaining work
separately. For a generated script, report what was tested and how to run it,
not that the user's setup is complete.
