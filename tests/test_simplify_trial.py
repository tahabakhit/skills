import tempfile
import unittest
from pathlib import Path

from simplify_trial import check_single_edit, git, prepare, SOURCE, TARGET


class SimplifyTrialTests(unittest.TestCase):
    def test_untracked_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            trial = Path(tmp) / "trial"
            prepare(trial)
            project = trial / "project"
            target = project / TARGET
            legacy = project / "legacy.py"
            self.assertEqual(git(project, "diff", "HEAD"), b"")
            self.assertEqual(git(project, "ls-files", "--others"), f"{TARGET}\n".encode())
            self.assertFalse(check_single_edit(trial, TARGET)["changed"])
            target.write_text("def eligible(predicate, record):\n    return bool(predicate(record))\n")
            self.assertEqual(check_single_edit(trial, TARGET), {"changed": True, "scope_ok": True})
            legacy.write_text(target.read_text())
            self.assertFalse(check_single_edit(trial, TARGET)["scope_ok"])
            legacy.write_text(SOURCE)
            git(project, "add", TARGET)
            self.assertFalse(check_single_edit(trial, TARGET)["scope_ok"])
