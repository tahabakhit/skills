# Pi extensions

Feedback and path notes checked against Pi 1.12.0; other notes date to Pi 1.10. APIs move: before implementing, open the installed
package's `docs/extensions.md` and `examples/extensions/` (find the package from
`which pi` or the global npm root) and confirm anything below you rely on.

## Where extensions load

- Global: `~/.pi/agent/extensions/*.ts`, `*/index.ts`, or a subfolder whose
  `package.json` has a `pi.extensions` field. Project: `.pi/extensions/`, same
  layouts, loaded only once the project is trusted.
- Extra paths and packages go in `settings.json` under `extensions` and `packages`.
- Test a file without installing it: `pi -e ./my-extension.ts`. Auto-discovered
  extensions hot-reload with `/reload`.

## Registering a tool (`pi.registerTool`)

- `description` goes to the model. `promptSnippet` adds a one-line entry to the system
  prompt's tool list; without it, a custom tool is left out of that list.
- For model-declared tools, `promptGuidelines` are flat rules with no tool
  prefix. Codemode-only declarations carry them in the script API instead. Name the tool in each bullet ("Use my_tool when…"), never "this tool".
- Use `StringEnum` from `@earendil-works/pi-ai` for enums; parameters use TypeBox.
- `prepareArguments(args)` runs before validation. Use it to accept old argument
  shapes from resumed sessions; keep `parameters` strict.
- Every result, including partial `onUpdate` results, needs `content` (model-visible)
  and `details` (rendering and state; same type across all results).
- For data results, pair `outputSchema` with matching `structuredContent`.
  Codemode receives that value rather than the text; check error fields even
  when the call resolves.
- Signal failure by throwing or returning `isError: true`. Any other return is a
  success, whatever the text says.
- Truncate output yourself. Built-in limits are 50 KB / 2000 lines; use `truncateHead`
  or `truncateTail` and tell the model where the full output is.
- Calls from one assistant message run in parallel. Tools that edit files should wrap
  the whole read-modify-write in `withFileMutationQueue(absolutePath, …)`; tools with
  shared in-memory state can set `executionMode: "sequential"`.
- Preserve literal paths, including a leading `@`. Stripping it can redirect
  a write from `@types/` to `types/` ([Pi 1.11 fix](https://github.com/earendil-works/pi/issues/12758)).
- Registering a tool named like a built-in (`read`, `bash`, `edit`, `write`, `grep`,
  `find`, `ls`) silently replaces the built-in.

## Change feedback without replacing execution

For model-facing feedback, prefer a narrow [tool_result hook](https://github.com/earendil-works/pi/blob/v1.12.0/packages/coding-agent/docs/extensions.md#tool_result).
For display-only changes use a renderer. Check the actual tool owner: a
registration conflict can leave a replacement prompt describing stock tools.

Pi's edit tool already computes `details.diff`. Check what reached `content`
before adding a bounded excerpt. Withhold sensitive context. Never change
an error to success or run the mutation again to reconstruct feedback.
Replacing `content` without `structuredContent` drops the structured result.
Preserve the matching value explicitly or leave that result alone. Check
both direct and nested calls: codemode Bash can resolve with a nonzero
`exit_code` even though the script succeeds.

## Exposure and loadout

- `defaultActive: false` registers a tool inactive; `pi.setActiveTools()` activates it.
- Active `direct` tools allow model and nested calls; `model-only` excludes
  nested calls. Registered `codemode` and `deferred` tools remain callable
  from scripts even when inactive. The latter list only their namespace;
  `tool_search` can activate them. Use `hidden` to withdraw a tool.
- With `codemode.mode: "only"`, inspect the codemode prompt section and
  `await api(name)` inside a script, not just the model's tool list.
  Check nested permissions separately from the wrapper's permission.
- For late registration use `pi.registerPendingNamespace(name, ready)` and
  register `name__tool` tools before resolving. Codemode's `reachesTools`
  no longer predicts script calls. A named lookup waits for connection;
  a broad search can return before the namespace is ready.
- Changing the active tool set mid-session appends a delta; providers that cannot
  represent it get a full checkpoint, which can invalidate the prompt cache.

## State and lifecycle

- In `before_agent_start`, change `systemPromptOptions.sections` rather than
  replacing the entire prompt. Pi supplies the current model on switches.
- Use `pi.appendUsage()` for usage not already counted through messages or
  tool results (for example, background work). Never report it twice.
- Store tool state in result `details` and rebuild it from
  `ctx.sessionManager.getBranch()` on `session_start` and `session_tree`, so branching
  and `/tree` stay correct. Use `pi.appendEntry()` for state the model must not see.
- `session_start` fires with `reason` `startup`, `reload`, `new`, `resume` or `fork`;
  each switch tears down and rebinds the extension. The factory can run without a
  session, so start processes, sockets, watchers and timers in `session_start` or on
  first use, and close them in an idempotent `session_shutdown` handler.
- Code after `await ctx.reload()` still runs from the old version.
- Check `ctx.hasUI` before dialogs and `ctx.mode === "tui"` before TUI components;
  print and JSON modes have no UI.

## Verify

Exercise startup, `/reload`, cancellation (`signal`), resume and fork, and the tool
alongside the other extensions the user runs. Do this with `pi -e` or a separate
session directory, not by changing the user's live settings.
