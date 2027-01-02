import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from profiles.personal.t3.install import BEGIN, HERE, install


class Delivery(unittest.TestCase):
    def test_opt_in_preserves_host_guidance(self):
        with tempfile.TemporaryDirectory() as path:
            home = Path(path)
            owner = home / ".agents/local.md"
            owner.parent.mkdir()
            owner.write_text("Host only\n")
            for client in [".codex/AGENTS.md", ".claude/CLAUDE.md"]:
                link = home / client
                link.parent.mkdir()
                link.symlink_to(owner)
            self.assertFalse(install(home, check=True))
            self.assertTrue(install(home))
            self.assertTrue(install(home, check=True))
            self.assertTrue(owner.read_text().startswith("Host only\n"))
            self.assertEqual(owner.read_text().count(BEGIN), 1)
            self.assertFalse((home / ".pi").exists())
            owner.write_text(owner.read_text() + BEGIN)
            with self.assertRaises(ValueError):
                install(home)

    def test_launcher_preserves_goal(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path).resolve()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                            "commit", "--no-gpg-sign", "--allow-empty", "-qm", "test"], cwd=root, check=True)
            goal = "Review $(touch unexpected) 'quoted'"
            out = subprocess.check_output([HERE / "t3-deliver", "--dry-run", goal], cwd=root)
            data = json.loads(out)["input"]
            self.assertEqual(data["goal"], goal)
            self.assertEqual(data["finish"], "local")
            self.assertEqual(data["review"], "sol")
            self.assertEqual(data["checkout"], str(root))
            self.assertFalse((root / "unexpected").exists())
