# Agent skills

With Node.js 22.20 or later, list the catalog without installing anything:

```sh
npx skills add tahabakhit/skills --list
```

Install all skills globally for Claude Code, Codex, and Pi:

```sh
npx skills add tahabakhit/skills --global --agent claude-code codex pi --skill '*' --yes
```

The [skills CLI](https://github.com/vercel-labs/skills) uses symlinks by default where it needs to link an agent's skill directory to the shared install. Replace `'*'` with a skill name to install just that skill. [Statechart](skills/statechart/SKILL.md) also needs Java and a separately installed TLC JAR.

Owner material is [MIT licensed](LICENSE). Per-skill license notices are retained in their respective directories.
