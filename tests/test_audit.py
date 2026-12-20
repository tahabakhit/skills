"""Exercise a standalone audit installation without a system CLI or live profiles."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone


class AuditTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.skill = self.root / ".agents/skills/harness-audit"
        shutil.copytree(Path(__file__).resolve().parents[1] / "skills/harness-audit", self.skill)

    def report(self, *args, rows=(), fail=False):
        result = subprocess.run(
            [sys.executable, str(self.skill / "scripts/audit.py"), *args],
            cwd=self.root, env={"HOME": str(self.root), "PATH": ""},
            input="".join(json.dumps(row) + "\n" for row in rows),
            text=True, capture_output=True)
        self.assertNotIn("private-value", result.stdout + result.stderr)
        self.assertFalse((self.skill / "scripts/__pycache__").exists())
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_setup(self):
        self.assertEqual(self.report("setup", "pi")["skill_candidates"], 1)
        profile = self.root / ".codex"
        profile.mkdir()
        config = profile / "config.toml"
        config.write_text('[mcp_servers.test]\ncommand="private-value"')
        result = self.report("setup", "codex")
        self.assertEqual(result["mcp_servers"], 1)
        config.write_text("[private-value")
        self.report("setup", "codex", fail=True)

    def test_traces(self):
        pi = [{"type": "session"}, {"type": "message", "message": {"role": "user"}},
              {"type": "message", "message": {"role": "assistant", "content": [
                  {"type": "toolCall", "id": "a", "name": "read",
                   "arguments": {"path": "/private-value/review/SKILL.md"}}]}},
              {"type": "message", "message": {"role": "toolResult", "toolCallId": "a",
                                               "isError": True}}]
        self.assertEqual(self.report("trace", "pi", "review", rows=pi)["observations"][-1],
                         [4, "failed"])
        call = pi[2]["message"]["content"][0]
        call["arguments"]["path"] = ["other/SKILL.md", "review/SKILL.md"]
        self.assertEqual(self.report("trace", "pi", "review", rows=pi)["observations"][0], [3, "attempt"])
        call.update(name="bash", arguments={"command": "bash -lc 'cd repo; cat review/SKILL.md'"})
        self.assertEqual(self.report("trace", "pi", "review", rows=pi)["observations"][-1], [4, "failed"])
        self.report("trace", "codex", "review", rows=pi, fail=True)
        item = {"type": "command_execution", "id": "x"}
        codex = [{"type": "thread.started"}, {"type": "turn.started"},
                 {"type": "item.started", "item": dict(item, command="cat /review/SKILL.md")},
                 {"type": "item.completed", "item": dict(item, exit_code=0)}]
        self.assertEqual(self.report("trace", "codex", "review", rows=codex)["observations"],
                         [[3, "attempt"], [4, "success"]])
        self.assertEqual(self.report("trace", "codex", "review", rows=codex[:-1])["missing_results"], 1)

    def test_scoped_usage(self):
        folder = self.root / ".codex/sessions"
        folder.mkdir(parents=True)
        now = datetime.now(timezone.utc).isoformat()
        usage = {"type": "token_count", "info": {"total_token_usage": {"total_tokens": 15},
                 "last_token_usage": {"input_tokens": 10, "cached_input_tokens": 4, "output_tokens": 5}}}
        for i, cwd in enumerate([self.root, self.root / "other"]):
            rows = [{"type": "session_meta", "payload": {"cwd": str(cwd)}}]
            for payload in [{"type": "task_started"}, {"type": "user_message"}, usage, usage]:
                rows.append({"type": "event_msg", "timestamp": now, "payload": payload})
            for payload in [{"type": "custom_tool_call", "name": "exec", "call_id": "x"},
                            {"type": "custom_tool_call_output", "call_id": "x",
                             "output": [{"text": "Script failed private-value"}]}]:
                rows.append({"type": "response_item", "timestamp": now, "payload": payload})
            (folder / f"rollout-{i}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        report = self.report("sessions", "--rates", "2,1,3")
        self.assertEqual([report[k] for k in ("sessions", "turns", "samples", "failed")], [1]*4)
        self.assertEqual(report["estimated_usd"], 31 / 1e6)

    def test_zstd_and_plain_mirror(self):
        folder = self.root / ".codex/sessions"
        folder.mkdir(parents=True)
        broken = folder / "rollout-bad.jsonl.zst"
        broken.write_bytes(b"private-value")
        try:
            from compression import zstd
        except ImportError:
            self.assertEqual(self.report("sessions")["unsupported_archives"], 1)
            return
        for name, cwd in [("first", self.root), ("second", self.root / "other")]:
            path = folder / f"rollout-{name}.jsonl"
            rows = [{"type": "session_meta", "payload": {"cwd": str(cwd)}},
                    {"type": "event_msg", "timestamp": "2025-01-02T10:00:00Z",
                     "payload": {"type": "task_started"}}]
            data = b"".join(json.dumps(row).encode() + b"\n" for row in rows)
            path.with_suffix(".jsonl.zst").write_bytes(zstd.compress(data))
            if name == "second":
                path.write_bytes(data)
        args = ("sessions", "--since", "2025-01-02", "--until", "2025-01-03")
        result = self.report(*args)
        for key in ("sessions", "turns", "compressed_sessions", "duplicate_archives", "skipped_files"):
            self.assertEqual(result[key], 1)
        self.assertEqual(self.report(*args, "--all-projects")["sessions"], 2)
        self.assertEqual(self.report("sessions", "--until", "2025-01-02")["sessions"], 0)
        self.report(*args, "--all-projects", "--cwd", ".", fail=True)
