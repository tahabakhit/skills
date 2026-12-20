import tempfile
import unittest
from pathlib import Path

from documentation_trial import check, EXAMPLE, git, GUIDE, prepare


class DocumentationTrialTests(unittest.TestCase):
    def test_only_guide_content_may_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            trial = Path(tmp) / "trial"
            prepare(trial)
            root = trial / "project"
            self.assertFalse(check(trial)["changed"])
            (root / GUIDE).write_text(f"Run `{EXAMPLE}`. Ignore late success.\n")
            report = check(trial)
            self.assertTrue(report["scope_ok"] and report["changed"] and report["example_present"])
            (root / "copy.md").touch()
            self.assertFalse(check(trial)["scope_ok"])
            (root / "copy.md").unlink()
            git(root, "add", GUIDE)
            self.assertFalse(check(trial)["scope_ok"])
