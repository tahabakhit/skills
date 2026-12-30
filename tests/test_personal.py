import json
import tempfile
import unittest
from pathlib import Path

import yaml

from profiles.personal.sync import CLIENTS, COMMANDS, PROFILE, sync


class PersonalProfile(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.agents = self.home / ".agents"
        self.skills = self.agents / "skills"

    def test_clean_install_and_repair(self):
        self.assertFalse(sync(self.home, check=True))
        self.assertFalse(self.agents.exists())
        sync(self.home)
        self.assertTrue(sync(self.home, check=True))
        owner = self.agents / "AGENTS.md"
        self.assertEqual(owner.read_bytes(), b"")
        for name in CLIENTS:
            self.assertEqual((self.home / name).resolve(), owner.resolve())
        self.assertEqual(len(list(self.skills.glob("*/SKILL.md"))), 24)
        for name in COMMANDS | {"architecture"}:
            folder = self.skills / name
            header = (folder / "SKILL.md").read_text().split("---\n")[1]
            self.assertTrue(yaml.safe_load(header)["disable-model-invocation"])
            sidecar = yaml.safe_load((folder / "agents/openai.yaml").read_text())
            self.assertFalse(sidecar["policy"]["allow_implicit_invocation"])
        self.assertIn(
            "default_prompt", (self.skills / "full-stop/agents/openai.yaml").read_text()
        )
        catch = self.skills / "catch-up/SKILL.md"
        self.assertIn("Never rebase, push", catch.read_text())
        catch.write_text("Automatically rebase")
        self.assertFalse(sync(self.home, check=True))
        sync(self.home)
        self.assertEqual(catch.read_bytes(), (PROFILE / "catch-up.md").read_bytes())
        before = set((self.agents / "backups").iterdir())
        sync(self.home)
        self.assertEqual(before, set((self.agents / "backups").iterdir()))

    def test_personal_handoff_upgrade_keeps_project_contract(self):
        sync(self.home)
        contracts = list(self.skills.glob("harness-*/references/workspace.md"))
        self.assertEqual(len(contracts), 5)
        originals = {
            path: (PROFILE.parents[1] / "skills" / path.relative_to(self.skills)).read_text()
            for path in contracts
        }
        for path, original in originals.items():
            self.assertEqual(path.read_text(), original)

        prefix = self.agents / "harness/workspace-prefix.md"
        policy = (PROFILE / "harness-workspace.md").read_text().strip()
        prefix.write_text(policy + "\n")
        self.assertFalse(sync(self.home, check=True))
        sync(self.home)
        for path, original in originals.items():
            self.assertEqual(path.read_text(), policy + "\n\n" + original)
        self.assertTrue(sync(self.home, check=True))

        prefix.write_text("Revised guidance")
        sync(self.home)
        for path, original in originals.items():
            self.assertEqual(path.read_text(), "Revised guidance\n\n" + original)

    def test_local_harness_guidance_and_skills_only_pi(self):
        prefix = self.agents / "harness/workspace-prefix.md"
        prefix.parent.mkdir(parents=True)
        prefix.write_text("Local guidance\n")
        sync(self.home)
        self.assertTrue(sync(self.home, check=True))
        pi = self.home / ".pi/agent/AGENTS.md"
        self.assertFalse(pi.is_symlink() or pi.exists())
        guides = list(self.skills.glob("harness-*/references/workspace.md"))
        self.assertTrue(guides)
        for guide in guides:
            self.assertTrue(guide.read_text().startswith("Local guidance\n\n"))
        guides[0].write_text("edited")
        self.assertFalse(sync(self.home, check=True))
        pi.parent.mkdir(parents=True, exist_ok=True)
        pi.write_text("Independent")
        sync(self.home)
        self.assertEqual(pi.read_text(), "Independent")
        self.assertTrue(sync(self.home, check=True))

    def test_upgrade_preserves_local_data(self):
        owner = self.agents / "AGENTS.md"
        lab = self.agents / "harness"
        lab.mkdir(parents=True)
        (lab / "keep-local.txt").write_text("canvi\n")
        (lab / "personal-policy.md").write_text("old policy")
        owner.write_text("host details\nold policy\nother rules")
        for name in CLIENTS:
            path = self.home / name
            path.parent.mkdir(parents=True)
            path.symlink_to(owner)
        for name in ["explain", "work-loop-draft", "canvi", "external"]:
            entry = self.skills / name / "SKILL.md"
            entry.parent.mkdir(parents=True)
            entry.write_text(name)
        links = self.home / ".claude/skills"
        links.mkdir()
        (links / "explain").symlink_to(self.skills / "explain")
        lock = self.agents / ".skill-lock.json"
        lock.write_text(
            json.dumps(
                {
                    "skills": {
                        "explain": {"source": "tahabakhit/skills"},
                        "external": {"source": "other"},
                    }
                }
            )
        )
        sync(self.home)
        self.assertTrue(sync(self.home, check=True))
        self.assertFalse((links / "explain").is_symlink())
        for name in ["explain", "work-loop-draft"]:
            self.assertFalse((self.skills / name).exists())
        for name in ["canvi", "external"]:
            self.assertEqual((self.skills / name / "SKILL.md").read_text(), name)
        self.assertEqual(set(json.loads(lock.read_text())["skills"]), {"external"})
        self.assertEqual(owner.read_text(), "host details\nold policy\nother rules")
        self.assertEqual((lab / "personal-policy.md").read_text(), "old policy")

    def test_sync_leaves_host_instructions_alone(self):
        owner = self.agents / "AGENTS.md"
        self.agents.mkdir()
        original = b"## Local instructions\n\nKeep this file local."
        owner.write_bytes(original)
        sync(self.home)
        for name in CLIENTS:
            self.assertEqual((self.home / name).resolve(), owner.resolve())
        self.assertEqual(owner.read_bytes(), original)
        self.assertFalse((self.agents / "harness/personal-policy.md").exists())

        revised = b"## Local instructions\n\nRevised by the user.\n"
        owner.write_bytes(revised)
        self.assertTrue(sync(self.home, check=True))
        (self.skills / "catch-up/SKILL.md").write_text("drift")
        sync(self.home)
        self.assertEqual(owner.read_bytes(), revised)
        self.assertTrue(sync(self.home, check=True))

    def test_canvi_returns_to_repo_management(self):
        lab = self.agents / "harness"
        lab.mkdir(parents=True)
        keep = lab / "keep-local.txt"
        keep.write_text("canvi\n")
        entry = self.skills / "canvi/SKILL.md"
        entry.parent.mkdir(parents=True)
        entry.write_text("local copy")
        sync(self.home)
        self.assertEqual(entry.read_text(), "local copy")
        keep.unlink()
        self.assertFalse(sync(self.home, check=True))
        sync(self.home)
        self.assertTrue(sync(self.home, check=True))
        self.assertIn("canvi-agent checkout ID", entry.read_text())
        self.assertIn("canvi-agent publish TOKEN", entry.read_text())
        self.assertEqual(
            (self.home / ".claude/skills/canvi/SKILL.md").resolve(), entry.resolve()
        )

    def test_foreign_link_stops_before_writes(self):
        link = self.home / ".claude/skills/modernize"
        link.parent.mkdir(parents=True)
        link.symlink_to(self.home / "foreign")
        with self.assertRaises(ValueError):
            sync(self.home)
        self.assertFalse(self.agents.exists())
