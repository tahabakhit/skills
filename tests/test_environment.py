"""Check the standalone environment skill and its optional-data example."""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


CHEZMOI = shutil.which("chezmoi")
SKILL = Path(__file__).resolve().parents[1] / "skills/environment"
REFERENCES = SKILL / "references/chezmoi"


class EnvironmentTests(unittest.TestCase):
    def test_chezmoi_references_are_reachable_from_entry_point(self):
        entry = (SKILL / "SKILL.md").read_text()
        self.assertTrue((REFERENCES / "cli-commands.md").is_file())
        for reference in REFERENCES.glob("*.md"):
            with self.subTest(reference=reference.name):
                self.assertIn(f"({reference.relative_to(SKILL).as_posix()})", entry)

    @unittest.skipUnless(CHEZMOI, "requires chezmoi")
    def test_optional_boolean_example(self):
        # Only run this literal expression, never arbitrary Markdown content.
        expression = '{{ dig "overlay" true . }}'
        self.assertIn(expression, (REFERENCES / "templating.md").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / "config.toml"
            config.touch()
            for directory in ("source", "home"):
                (root / directory).mkdir()
            command = [
                CHEZMOI, "--config", str(config),
                "--source", str(root / "source"),
                "--destination", str(root / "home"),
                "--cache", str(root / "cache"),
                "--persistent-state", str(root / "state"),
                "execute-template", "--override-data",
            ]
            cases = [({}, "true"), ({"overlay": False}, "false"), ({"overlay": True}, "true")]
            for data, expected in cases:
                with self.subTest(data=data):
                    result = subprocess.check_output(
                        [*command, json.dumps(data), expression], cwd=tmp, text=True,
                    )
                    self.assertEqual(result.strip(), expected)
