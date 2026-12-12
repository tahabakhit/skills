# Agent skills

Personal skills for Claude Code, Pi and other agents that read `SKILL.md`.

| Skill | Use |
| --- | --- |
| [chezmoi](skills/chezmoi/SKILL.md) | Dotfiles managed with chezmoi |
| [code-review](skills/code-review/SKILL.md) | Review changes for concrete regressions without editing |
| [coding-agents](skills/coding-agents/SKILL.md) | Agent tools, harnesses, instructions and sessions |
| [grill](skills/grill/SKILL.md) | Settle a plan or new project in rounds of questions; keep a glossary and ADRs |
| [hindsight](skills/hindsight/SKILL.md) | Recall and retain in the shared Hindsight memory |
| [linux](skills/linux/SKILL.md) | Linux hosts and desktops, Arch/CachyOS and Fedora |
| [macos](skills/macos/SKILL.md) | macOS hosts and desktops |
| [new-repo](skills/new-repo/SKILL.md) | Start a repository with the standard baseline: checks, CI, PR workflow |
| [rawmakase](skills/rawmakase/SKILL.md) | RAWmakase photo library and editing |
| [simplify](skills/simplify/SKILL.md) | Simplify changed lines without changing behavior |

In Pi, use `/skill:code-review --staged` or `/skill:simplify --ref=HEAD~1`.
Both accept repository-relative paths after the options.

Agents on the tailnet get these skills from Aperture's skill library, which
follows this repository. To install them locally instead, with Node.js 22.20
or later:

```sh
npx skills add tahabakhit/skills --global --agent claude-code pi --skill '*' --yes
```

Replace `'*'` with a skill name to install one skill. Owner material is
[MIT licensed](LICENSE); each skill keeps its own license notice.
