---
name: rawmakase
description: Set up or use RAWmakase. Use for connecting NAS photo folders to RAWmakase, migrating Lightroom Classic catalogs into it, managing its presets and profiles, or editing through RAWmakase MCP.
---

# Set up and use RAWmakase

## Inventory the library before changing it

- If the user asks for an inventory, inspect only the approved folders. Report catalog candidates, photo and sidecar formats, and compatible presets and profiles. Keep backups and rendered copies separate from masters in the report. Do not import or sync during an inventory.
- For a plan-only request, name the source catalog, the destination, the folder mappings, and the checks. Wait for a request to proceed before changing anything.

## Migrate and verify the catalog

- Run `rawmakase --version` and `rawmakase catalog-info CATALOG`. The default Linux catalog is `~/.local/share/rawmakase/Photos.rawmakase`. Check for another catalog or a `RAWMAKASE_DATA_DIR` override.
- Use a stable, read-only NAS path for setup. On Linux, check for `ro` with `findmnt -T PATH`. Verify that the editor can read through the mount. Do not relink to a temporary desktop mount. Keep the catalog and preview cache local. Leave originals and sidecars in place. Ask for the share path if needed, never for passwords in chat.
- If the user wants to keep an existing RAWmakase catalog, relink its roots as needed. For a Lightroom Classic migration, copy the verified, closed `.lrcat` to local storage. Use `rawmakase import-catalog SOURCE NEW_CATALOG` to create a separate catalog. Leave the current catalog unchanged.
- If there is no catalog to migrate, use **Catalog > Add photo folder**. Start with one NAS folder. **Import Photos** copies files and is not the right choice for a library that should stay in place.
- After mapping the roots, run `rawmakase catalog-info CATALOG`. Verify the expected photo count and zero offline files. In Develop, open RAWs from the cameras in use. If the source contains them, spot-check a rating, a collection, a virtual copy, and an existing edit. Confirm that MCP reads the new catalog without saving edits.

## Preview additions before syncing

- To review additions, run `rawmakase sync-folder CATALOG` without `--apply` after verifying the catalog. Report unlisted RAWs separately from rendered files. Do not include backups or unrelated libraries in the sync.
- If the native preview does not finish, compare catalog paths with the NAS listing. Call the result a list of unmatched paths. It does not establish whether the file contents are duplicates. Apply a sync only for the scope the user has approved.

## Import presets and profiles

- Use **Develop > Presets > Manage Presets > Import Folder** for an identified Lightroom preset folder. This import also recognizes XMP look profiles. Do not treat XMP sidecars next to photos as presets.
- Use **Import Profiles** in RAWmakase or `rawmakase import-profiles` for identified DCP files, XMP looks, or LUTs. Use `rawmakase import-lens-profiles` for Adobe LCP files. Keep the source files. A display ICC profile is not a camera profile.
- Start with a few presets and their required profiles. Check compatibility with `rawmakase control presets` or MCP `list_presets` on a RAW from the intended camera. Apply and render a sample in a separate test catalog. Add only the tested set to the working library. Report any profiles RAWmakase refuses. Leave the RAW defaults alone unless the user asks to change them.

## Control the running editor

- Use the local `rawmakase` MCP server for live edits. If it cannot reach the app, check that RAWmakase is running and **Preferences > General > Scripting > Allow local scripts and applications** is on. Check that the bundled MCP extension is enabled. Use `rawmakase control state` for a local connection check. Never read or print the contents of `control.json`.
- Read `get_state` before acting. Check the photo ID, generation, and revision. Use fresh guards from the latest state after each change. If the target is stale or the outcome is unknown, read state before sending another command.
- Verify edits on one photo before a batch. RAWmakase can autosave live edits, including when you switch photos. Use a virtual copy for trials that must not change the master edit.
- Use `preview_photo` only when the user asks for visual review or an image preview. MCP is local, but its preview pixels enter the model conversation. Keep exports out of the NAS source folders unless the user names a destination there. Check `get_job` for completion before reporting an export.

See the [RAWmakase MCP guide](https://github.com/pch/rawmakase/blob/v0.9.0/docs/mcp.md) and the [catalog guide](https://github.com/pch/rawmakase/blob/v0.9.0/docs/catalogs.md).
