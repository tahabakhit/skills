---
name: canvi-deploy
description: Install, configure, upgrade, troubleshoot or remove a Canvi host or client. Use for a missing CLI or failed Canvi connection, not for publishing or editing a page.
---

# Set up or repair Canvi

Identify the intended host and which machines only need a client. When joining an existing deployment, use its address rather than starting another server.

1. If the CLI is installed, run `canvi skill deploy` and read the bundled deployment guide. Run `canvi doctor` to establish what already works.
2. For a first install without the CLI, read the [upstream deployment guide](https://github.com/sybil-solutions/canvi/blob/main/canvi/skills/canvi-deploy/SKILL.md) and inspect the installer before running it. Check for existing skill files and agent instructions that the installer might replace.
3. Follow the guide for the requested role. Preserve existing network routes, service management and stored pages unless the request explicitly changes them. Keep credentials out of logs and chat.
4. Run `canvi doctor` on each changed machine. Verify client access to the intended host, not just a local process. Only publish a test page if authorized. Report which checks passed and any unverified clients.
