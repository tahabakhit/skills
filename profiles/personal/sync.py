"""Install this checkout's personal profile. Run with --check to detect drift."""

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

PROFILE = Path(__file__).resolve().parent
CATALOG = PROFILE.parents[1] / "skills"
COMMANDS = {"full-send", "full-stop", "sol-loop", "council", "modernize", "takeover"}
RETIRED = {"explain", "work-loop-draft"}
CLIENTS = (".codex/AGENTS.md", ".claude/CLAUDE.md", ".pi/agent/AGENTS.md")


def render(folder):
    name = folder.name
    entry = folder / "SKILL.md"
    if name == "catch-up":
        shutil.copyfile(PROFILE / "catch-up.md", entry)
    if name not in COMMANDS:
        return
    _, header, body = entry.read_text().split("---\n", 2)
    if not header.startswith(f"name: {name}\ndescription:") or any(
        line and not line.startswith(" ") for line in header.splitlines()[2:]
    ):
        raise ValueError(f"Review changed frontmatter for {name}")
    entry.write_text(
        f"---\nname: {name}\ndescription: Run {name} only on deliberate workflow "
        "invocation or as a required companion of an explicitly requested workflow.\n"
        "disable-model-invocation: true\n---\n" + body
    )
    sidecar = folder / "agents/openai.yaml"
    sidecar.parent.mkdir(exist_ok=True)
    existing = sidecar.read_text() if sidecar.exists() else ""
    if "policy:" in existing:
        raise ValueError(f"Review upstream policy for {name}")
    sidecar.write_text(
        existing.rstrip()
        + ("\n" if existing else "")
        + "policy:\n  allow_implicit_invocation: false\n"
    )


def contents(folder):
    return {
        p.relative_to(folder): (p.read_bytes(), p.stat().st_mode & 0o111)
        for p in folder.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }


def sync(home, check=False):
    home = home.resolve()
    agents = home / ".agents"
    skills = agents / "skills"
    lab = agents / "harness"
    keep = (
        set((lab / "keep-local.txt").read_text().split())
        if (lab / "keep-local.txt").exists()
        else set()
    )
    clients = [home / path for path in CLIENTS]
    owners = {p.resolve() for p in clients if p.exists() or p.is_symlink()}
    owner = next(iter(owners), agents / "work-practices.md")
    if len(owners) > 1 or owner.parent != agents.resolve():
        raise ValueError("Expected one shared instructions file under ~/.agents")
    policy = (PROFILE / "personal-policy.md").read_text().strip()
    previous = lab / "personal-policy.md"
    text = owner.read_text() if owner.exists() else ""
    if (
        previous.exists()
        and previous.read_text().strip() in text
        and previous.read_text().strip()
    ):
        text = text.replace(previous.read_text().strip(), policy, 1)
    elif policy not in text:
        if "## Personal skill routing" in text:
            raise ValueError("Reconcile existing personal policy first")
        text = (text.rstrip() + "\n\n" if text.strip() else "") + policy + "\n"

    files = {
        owner: text,
        previous: policy + "\n",
        lab / "work-loop.md": (PROFILE / "work-loop.md").read_text(),
    }
    links = {p: owner for p in clients if not p.exists() and not p.is_symlink()}
    sources = {p.parent.name: p.parent for p in CATALOG.glob("*/SKILL.md")}
    if not COMMANDS.union({"catch-up"}) <= sources.keys() - keep:
        raise ValueError("Missing required delivery skill")
    managed = sources.keys() - keep
    lock = agents / ".skill-lock.json"
    if lock.exists():
        data = json.loads(lock.read_text())
        for name in managed | RETIRED:
            info = data["skills"].get(name)
            if info and info.get("source") != "tahabakhit/skills":
                raise ValueError(f"Foreign skill {name} needs a keep-local entry")
            data["skills"].pop(name, None)
        if data != json.loads(lock.read_text()):
            files[lock] = json.dumps(data, indent=2, ensure_ascii=False) + "\n"

    with tempfile.TemporaryDirectory() as temp:
        updates = {}
        for name in sorted(managed | RETIRED | {"rex", "blood", "t3-workflows"}):
            dest = skills / name
            link = home / ".claude/skills" / name
            if link.is_symlink() or link.exists():
                if not link.is_symlink() or link.resolve() != dest.resolve():
                    raise ValueError(f"Unrelated Claude entry at {link}")
                if name in RETIRED:
                    updates[link] = None
            elif name in managed or (name not in RETIRED and dest.exists()):
                links[link] = dest
            if name in RETIRED:
                if dest.exists() or dest.is_symlink():
                    updates[dest] = None
            elif name in managed:
                if dest.is_symlink():
                    raise ValueError(f"Refusing to replace symlink {dest}")
                staged = Path(temp) / name
                shutil.copytree(
                    sources[name],
                    staged,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                )
                render(staged)
                guide = staged / "references/workspace.md"
                prefix = lab / "workspace-prefix.md"
                if name.startswith("harness-") and guide.is_file() and prefix.is_file():
                    intro = prefix.read_text().strip()
                    original = guide.read_text()
                    if intro and not original.startswith(intro):
                        guide.write_text(intro + "\n\n" + original)
                if contents(staged) != contents(dest):
                    updates[dest] = staged
        for path, value in files.items():
            if not path.exists() or path.read_text() != value:
                updates[path] = value
        updates.update(links)
        if not updates:
            return True
        for path in updates:
            print("Drift" if check else "Sync", path)
        if check:
            return False
        backups = agents / "backups"
        backups.mkdir(parents=True, exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix="skills-sync-", dir=backups))
        print("Backup", backup)
        for path, value in updates.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists() or path.is_symlink():
                saved = backup / path.relative_to(home)
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(path, saved)
            if path in links:
                path.symlink_to(os.path.relpath(value, path.parent))
            elif isinstance(value, Path):
                shutil.copytree(value, path)
            elif value is not None:
                path.write_text(value)
                path.chmod(0o600)
        return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    raise SystemExit(0 if sync(Path.home(), parser.parse_args().check) else 1)
