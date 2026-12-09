# Agent skills

Personal skills for Claude Code, Pi and other agents that read `SKILL.md`.

| Skill | Use |
| --- | --- |
| [chezmoi](skills/chezmoi/SKILL.md) | Dotfiles managed with chezmoi |
| [coding-agents](skills/coding-agents/SKILL.md) | Agent tools, harnesses, instructions and sessions |
| [grill](skills/grill/SKILL.md) | Settle a plan or new project in rounds of questions; keep a glossary and ADRs |
| [linux](skills/linux/SKILL.md) | Linux hosts and desktops, Arch/CachyOS and Fedora |
| [macos](skills/macos/SKILL.md) | macOS hosts and desktops |
| [rawmakase](skills/rawmakase/SKILL.md) | RAWmakase photo library and editing |

Agents on the tailnet get these skills from Aperture's skill library, which
follows this repository. To install them locally instead, with Node.js 22.20
or later:

```sh
npx skills add tahabakhit/skills --global --agent claude-code pi --skill '*' --yes
```

Replace `'*'` with a skill name to install one skill. Owner material is
[MIT licensed](LICENSE); each skill keeps its own license notice.
