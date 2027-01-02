"""Opt in to T3 delivery independently of the ordinary personal profile."""
import argparse
import shutil
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BEGIN = "<!-- t3-delivery:start -->"
END = "<!-- t3-delivery:end -->"
RULE = """## T3 delivery

In a top-level T3 project thread, route substantial multi-step implementation through the t3-delivery skill at ~/.agents/skills/t3-delivery/SKILL.md. Use t3-deliver for local implementation and Sol review, or --review council for high-impact architecture, security and infrastructure. Only open a PR when explicitly requested. Never infer merge permission. Do simple edits directly. Questions, read-only requests, named skills, goals and existing runs keep their own scope. Do not launch nested workflows from workers or delegates. Respect narrower permissions, provider and delegation limits.
"""


def install(home, check=False):
    agents = home / ".agents"
    owner = (home / ".codex/AGENTS.md").resolve()
    if owner.parent != agents.resolve() or not owner.is_file():
        raise ValueError("Expected a shared instruction file under ~/.agents")
    if (home / ".claude/CLAUDE.md").resolve() != owner:
        raise ValueError("Check Claude and Codex instruction links")
    current = owner.read_text()
    block = BEGIN + "\n" + RULE + END
    if BEGIN in current or END in current:
        if current.count(BEGIN) != 1 or current.count(END) != 1 or current.index(END) < current.index(BEGIN):
            raise ValueError("Unexpected routing markers")
        text = current.split(BEGIN)[0] + block + current.split(END)[1]
    else:
        text = current + "\n" + block + "\n"
    skill = agents / "skills/t3-delivery"
    targets = {
        owner: (text, owner.stat().st_mode & 0o777),
        skill / "SKILL.md": ((HERE / "SKILL.md").read_text(), 0o600),
        home / ".local/bin/t3-deliver": ((HERE / "t3-deliver").read_text(), 0o755),
        home / ".t3/workflows/delivery.ts": ((HERE / "delivery.ts").read_text(), 0o600),
    }
    link = home / ".claude/skills/t3-delivery"
    if (link.exists() or link.is_symlink()) and (not link.is_symlink() or link.resolve() != skill.resolve()):
        raise ValueError("Unrelated Claude skill")
    changes = {}
    for path, (content, mode) in targets.items():
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink at {path}")
        if not path.exists() or path.read_text() != content or path.stat().st_mode & 0o777 != mode:
            changes[path] = (content, mode)
    if not changes and link.is_symlink():
        return True
    if check:
        print("Delivery drift", *changes, "" if link.is_symlink() else link)
        return False
    backups = agents / "backups"
    backups.mkdir(exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix="t3-delivery-", dir=backups))
    print("Backup", backup)
    for path, (content, mode) in changes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            saved = backup / path.relative_to(home)
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, saved)
        with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False) as f:
            f.write(content)
        tmp = Path(f.name)
        tmp.chmod(mode)
        tmp.replace(path)
    if not link.is_symlink():
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(skill)
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    raise SystemExit(not install(Path.home(), parser.parse_args().check))
