"""Exercise the portable helper without using the real data directory."""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/environment/scripts/machine.py"
spec = importlib.util.spec_from_file_location("machine", SCRIPT)
machine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(machine)


class MachineTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.data = self.home / "custom data"
        self.root = self.data / "machine"
        self.target = self.root / "observed.json"
        env = patch.dict(os.environ, HOME=str(self.home), XDG_DATA_HOME=str(self.data))
        env.start()
        self.addCleanup(env.stop)

    def test_preview_and_refresh(self):
        cmd = [sys.executable, str(SCRIPT)]
        preview = json.loads(subprocess.check_output(cmd))
        self.assertFalse(self.data.exists())
        subprocess.check_output(cmd + ["--refresh"])
        self.assertEqual(json.loads(self.target.read_bytes())["facts"], preview["facts"])
        if os.name == "posix":
            for path in (self.root, self.target):
                self.assertEqual(path.stat().st_mode & 0o077, 0)

    def test_fallback(self):
        for value in ("", "relative"):
            with patch.dict(os.environ, XDG_DATA_HOME=value):
                self.assertEqual(machine.machine_dir(), self.home / ".local/share/machine")

    def test_only_refresh_generated_file(self):
        (self.root / "topics").mkdir(parents=True)
        notes = [self.root / "decisions.md", self.root / "topics/audio.md"]
        for path in notes:
            path.write_bytes(b"manual decision\r\n")
        previous = machine.discover()
        previous["checked_utc"] = "old"
        machine.refresh(self.root, previous)
        latest = machine.discover()
        machine.refresh(self.root, latest)
        self.assertEqual(json.loads(self.target.read_bytes()), latest)
        for path in notes:
            self.assertEqual(path.read_bytes(), b"manual decision\r\n")

    def test_unrecognized_content_survives(self):
        self.root.mkdir(parents=True)
        manual = machine.discover()
        manual["facts"]["decision"] = "keep"
        for content in (b"not JSON", b"{}", json.dumps(manual).encode()):
            self.target.write_bytes(content)
            with self.assertRaises(ValueError):
                machine.refresh(self.root, machine.discover())
            self.assertEqual(self.target.read_bytes(), content)

    def test_failed_replace_leaves_old_snapshot(self):
        machine.refresh(self.root, machine.discover())
        old = self.target.read_bytes()
        with patch.object(Path, "replace", side_effect=OSError), self.assertRaises(OSError):
            machine.refresh(self.root, machine.discover())
        self.assertEqual(list(self.root.iterdir()), [self.target])
        self.assertEqual(self.target.read_bytes(), old)

    def test_platform_fields(self):
        for system, version in [("Darwin", "14.1"), ("Windows", "10.0.1")]:
            with patch.object(machine.platform, "system", return_value=system), \
                 patch.object(machine.platform, "mac_ver", return_value=("14.1",)), \
                 patch.object(machine.platform, "version", return_value="10.0.1"):
                facts = machine.discover()["facts"]
                self.assertEqual(facts["version"], version)
                self.assertEqual(set(facts), {"os", "architecture", "version"})
