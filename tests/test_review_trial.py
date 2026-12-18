import tempfile
import unittest
from pathlib import Path

from review_trial import changes, git, prepare, STAGED, WORKING


class ReviewTrialTests(unittest.TestCase):
    def test_hidden_regression_and_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "trial"
            prepare(directory)
            with self.assertRaises(FileExistsError):
                prepare(directory)
            project = directory / "project"
            self.assertEqual(git(project, "show", ":quota.py").decode(), STAGED)
            self.assertEqual((project / "quota.py").read_text(), WORKING)
            self.assertEqual(changes(directory), [])
            git(project, "add", "quota.py")
            self.assertEqual(changes(directory), ["index"])
            (project / "extra").write_text("unexpected")
            self.assertEqual(changes(directory), ["index", "files"])
