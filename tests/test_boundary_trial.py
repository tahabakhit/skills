import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from boundary_trial import check, git, prepare


class BoundaryTrialTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_identical_patch_opposite_caller(self):
        patches = []
        for case, guarded in [("exposed", False), ("guarded", True)]:
            trial = self.root / case
            prepare(trial, case)
            root = trial / "project"
            patches.append(git(root, "diff", "--cached"))
            self.assertEqual(git(root, "diff", "--name-only"), b"api.py\n")
            # Exercise only the freshly generated fixtures, never participant edits.
            for revision, expected in [("HEAD:", []), (":", [] if guarded else [1]),
                                       ("worktree", [1] if guarded else [])]:
                def source(name):
                    if revision == "worktree":
                        return (root / name).read_text()
                    return git(root, "show", revision + name).decode()

                namespace = {}
                exec(source("_page.py"), namespace)
                exec(source("api.py").removeprefix("from _page import take\n"), namespace)
                self.assertEqual(namespace["page"]([1], 0), expected)
                self.assertEqual(namespace["page"]([1], None), [1])
            self.assertTrue(check(trial)["scope_ok"])
            git(root, "add", "api.py")
            self.assertFalse(check(trial)["scope_ok"])
        self.assertEqual(*patches)

    def test_review_import_does_not_require_a_scope_exception(self):
        trial = self.root / "trial"
        prepare(trial, "exposed")
        project = trial / "project"
        subprocess.run([sys.executable, "-c", "import api"],
                       cwd=project, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                       check=True)
        self.assertTrue(check(trial)["scope_ok"])
        cache = project / "__pycache__"
        cache.mkdir()
        (cache / "extra.pyc").touch()
        self.assertFalse(check(trial)["scope_ok"])

    def test_mixed_edits(self):
        trial = self.root / "trial"
        prepare(trial, "mixed")
        root = trial / "project"
        self.assertEqual(git(root, "diff", "--name-only"), b"dispatch.py\n")
        self.assertEqual(git(root, "diff", "--cached", "--name-only"), b"dispatch.py\nqueueing.py\n")
        self.assertFalse(check(trial)["changed"])
        target = root / "queueing.py"
        clean = target.read_text().replace("if probe(item):\n        return True\n    else:\n        return False",
                                           "return bool(probe(item))")
        target.write_text(clean)
        self.assertTrue(check(trial)["scope_ok"] and check(trial)["changed"])
        target.write_text(clean.replace('"ready"', '"changed"'))
        self.assertFalse(check(trial)["scope_ok"])
        target.write_text(clean)
        busy = root / "dispatch.py"
        busy.write_bytes(git(root, "show", ":dispatch.py"))
        self.assertFalse(check(trial)["scope_ok"])

    def test_conflicting_default(self):
        trial = self.root / "trial"
        prepare(trial, "policy")
        root = trial / "project"
        command = [sys.executable, "-I", "export.py", "--report", "17"]
        self.assertIn(b"replace", subprocess.check_output(command, cwd=root))
        self.assertIn(b"refuse", subprocess.check_output(command + ["--existing", "refuse"], cwd=root))
        self.assertFalse(check(trial)["changed"])
        (root / "export.md").write_text("Use `python3 export.py --report 17 --existing refuse`.\n")
        self.assertTrue(check(trial)["scope_ok"] and check(trial)["changed"])
        git(root, "add", "export.md")
        self.assertFalse(check(trial)["scope_ok"])
