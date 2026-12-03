# Audit an agent setup

Start with the reported problem and one task where the setup matters. Identify
the client version, working directory, and profile before comparing behavior.
Treat an audit as read-only. Changes to the setup or new model sessions require
a request that covers them.
Keep three kinds of evidence separate:

| Evidence | What to check |
| --- | --- |
| Native | Check the installed client's help and docs for built-in tools, commands, and discovery rules. |
| Configured | Trace global and project settings, instructions, skills, plugins, hooks, and MCP registrations. |
| Available in the session | Check the tools, skills, commands, and instructions that the affected session can use. Record startup warnings and missing resources. |

A file on disk does not prove the session loaded it. If a resource is absent,
check project trust, profile filters, scope, and precedence before calling it
missing. Distinguish what the user sees in a menu from what the model sees.

## Check one real task

- Trace the task through the instruction that applies, the tool or skill that
  handles it, and the result the user can inspect. Check handoff or resume only
  if the task depends on it.
- If two resources offer the same action, check both against the same task.
  Name the one that should own it. Check whether both are actually loaded.
- Check whether scoped instructions arrive before the decisions they govern.
  Look for conflicting rules, dead links, and commands the client cannot find.
- For startup cost, measure the instructions and tool schemas the model receives
  or use provider usage data. Do not use the size of installed folders.
- When a delegated task fails, check whether the user can inspect and stop it.
  Make sure the parent can verify the result without reading the worker's terminal.

Rank findings by the effect on the task. For each finding, cite the evidence,
name the smallest change, and say how to verify it. Label anything you could
not inspect. For a specific failed run, use
[session diagnostics](session-diagnostics.md).
