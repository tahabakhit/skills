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

    def test_wizard_confirmation(self):
        library = (SKILLS / "wizard/template.sh").read_text().split("# STAGES:", 1)[0]
        for reply in ("y", "Yes", "YES", "yesterday", "yes please", "no", ""):
            with self.subTest(reply=reply):
                result = self.command("bash", check=False, script=library +
                                      f'confirm "Continue?" <<< "{reply}"')
                self.assertEqual(result.returncode, 0 if reply.lower() in ("y", "yes") else 1)
        for gate in ("pause", "confirm"):
            result = self.command("bash", check=False, script=library +
                                  f'{gate} "Continue?" </dev/null')
            self.assertNotEqual(result.returncode, 0)

    def test_declined_secret_is_optional(self):
        template = (SKILLS / "wizard/template.sh").read_text()
        script = template.split("# STAGES:", 1)[0] + """
run_wizard() {
  ask NAME "Name:"
  write_env NAME "$NAME"
  ENV_FILE=/dev/null ask_secret TOKEN "Token:"
  if confirm "Save to CI?"; then set_secret TOKEN "$TOKEN"; fi
  finish
}
gh() { touch called; return 1; }
run_wizard <<'INPUT'
demo
dummy_token
no
INPUT
"""
        result = self.command("bash", script=script)
        self.assertFalse((self.root / "called").exists())
        self.assertNotIn("still to do", result.stdout)
        self.assertEqual((self.root / ".env").read_text(), "NAME='demo'\n")
        self.assertNotIn("dummy_token", result.stdout + result.stderr)

    def test_wizard_example(self):
        for reply in ("yes", "no"):
            result = self.command("bash", SKILLS / "wizard/template.sh", check=False,
                                  script=f"\n{reply}\n")
            self.assertEqual(result.returncode, 0 if reply == "yes" else 1)
            self.assertEqual("Setup complete" in result.stdout, reply == "yes")
            self.assertFalse((self.root / ".env").exists())

    def test_wizard_upsert(self):
        library = (SKILLS / "wizard/template.sh").read_text().split("# STAGES:", 1)[0]
        env = self.root / ".env"
        result = self.command("bash", script=library + """
write_env KEY old
write_env KEY "dummy secret"
""")
        self.assertNotIn("dummy secret", result.stdout + result.stderr)
        self.assertEqual(env.read_text(), "KEY='dummy secret'\n")
        self.assertEqual(env.stat().st_mode & 0o777, 0o600)
        self.command("bash", script=library + """
ENV_FILE=/dev/null ask_secret KEY "Prompt" <<< ""
[[ -z "$KEY" ]]
""")
        result = self.command("bash", check=False, script=library + """
grep() { return 2; }
write_env KEY replacement
""")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(env.read_text(), "KEY='dummy secret'\n")
