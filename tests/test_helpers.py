"""Run bundled shell helpers against disposable inputs without model calls."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class HelperTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def command(self, *args, check=True, script=None):
        return subprocess.run(
            args, cwd=self.root, text=True, capture_output=True, input=script,
            check=check, env={"HOME": str(self.root), "PATH": os.environ["PATH"],
                             "GIT_CONFIG_NOSYSTEM": "1", "TMPDIR": str(self.root)},
        )

    def test_diff_scopes(self):
        self.command("git", "init", "-q")
        target = self.root / "a[1]"
        target.write_text("base\n")
        (self.root / "a1").write_text("base\n")
        self.command("git", "add", ".")
        self.command("git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                     "commit", "-qm", "base")
        target.write_text("staged\n")
        (self.root / "a1").write_text("unrelated\n")
        self.command("git", "add", ".")
        target.write_text("working\n")
        for helper in (SKILLS / "code-review/scripts/changed-files.sh",
                       SKILLS / "simplify/scripts/changed-lines.sh"):
            with self.subTest(helper=helper):
                staged = self.command("sh", helper, "--staged", "--", target.name).stdout
                self.assertIn("+staged", staged)
                self.assertNotIn("+working", staged)
                self.assertNotIn("+unrelated", staged)
                self.assertIn("+working", self.command("sh", helper, "--", target.name).stdout)
                self.assertNotEqual(self.command("sh", helper, "--ref=missing", check=False).returncode, 0)
        self.assertEqual(target.read_text(), "working\n")
        self.assertEqual(self.command("git", "show", ":a[1]").stdout, "staged\n")
