"""Black-box checks: never inspect real sessions."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "skills/harness-audit/scripts/sessions.py"
DAY = "2025-01-02"
USAGE = dict(input=4, output=2, cacheRead=4, cacheWrite=2, cost={"total": .25})


def entry(kind, /, **fields):
    return dict(type=kind, timestamp=DAY + "T10:00:00Z", **fields)


def message(role, content="", **fields):
    return entry("message", message=dict(role=role, content=content, **fields))


class Sessions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def session(self, *events, sid="abc123", **props):
        header = dict(type="session", timestamp=DAY, id=sid, cwd=str(self.root))
        header.update(props)
        path = self.root / (sid + ".jsonl")
        path.write_text("".join(json.dumps(event) + "\n" for event in (header, *events)))
        return path

    def run_cli(self, *args, fail=False):
        window = [] if args[0] == "compare" else ["--since", DAY, "--until", "2025-01-03"]
        result = subprocess.run([sys.executable, str(CLI), *args, "--root", str(self.root),
                                 "--json", *window], cwd=self.root, capture_output=True, text=True)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_compare_requires_both_windows(self):
        self.run_cli("compare", "--at", DAY, "--limit", "1", fail=True)
        result = self.run_cli("compare", "--at", DAY, "--limit", "2")
        self.assertEqual([row["group"] for row in result["rows"]], ["before", "after"])

    def test_pi_usage_and_linked_child_do_not_stack(self):
        self.session(message("assistant", usage=USAGE, model="alias", responseModel="real", provider="p"),
                     message("toolResult", toolName="Agent", usage=USAGE),
                     entry("usage", kind="cache_warm", usage=USAGE, provider="p", model="real"),
                     entry("compaction", usage=USAGE), entry("branch_summary", usage=USAGE))
        self.session(message("assistant", usage=USAGE), sid="child", parentSession="abc123.jsonl")
        row = self.run_cli("summary")["rows"][0]
        self.assertEqual((row["usd"], row["tokens"], row["cache_pct"], row["compactions"]),
                         (1.25, 60, 40, 1))
        models = self.run_cli("cost", "--by", "model")["rows"]
        self.assertEqual({r["group"]: r["usd"] for r in models},
                         {"p/real": .5, "Tools/summaries": .75})
        self.assertEqual(self.run_cli("summary", "--source", "linked")["rows"][0]["usd"], .25)

    def test_fork_only_counts_new_activity_and_uses_entry_time(self):
        event = message("assistant", usage=USAGE)
        self.session(event)
        later = message("assistant", usage=USAGE)
        later["timestamp"] = DAY + "T16:00:00Z"
        self.session(event, later, sid="fork", parentSession="abc123.jsonl", timestamp=DAY+"T12:00:00Z")
        self.assertEqual(self.run_cli("summary")["rows"][0]["usd"], .5)
        rows = self.run_cli("compare", "--at", DAY+"T12:00:00Z")["rows"]
        self.assertEqual([(r["group"], r["usd"]) for r in rows], [("before", .25), ("after", .25)])

    def test_nested_and_direct_tools(self):
        read = {"path": "/home/me/.agents/skills/harness-audit/SKILL.md"}
        self.session(message("user", '<skill name="harness-audit" location="x">\nprivate\n</skill>\n\nHelp'),
                     message("assistant", [dict(type="toolCall", name="read", arguments=read, id="c")]),
                     message("toolResult", toolCallId="c", toolName="read", isError=True),
                     message("toolResult", toolName="codemode", details={"calls": [
                         dict(name="read", args=json.dumps(read), status="ok"),
                         dict(name="bash", args="truncated...", status="error")]}))
        tools = self.run_cli("tools")["rows"]
        self.assertEqual([r["name"] for r in tools], ["read", "bash"])
        self.assertEqual((tools[0]["calls"], tools[0]["errors"], tools[0]["retries"]), (2, 1, 1))
        errors = self.run_cli("show", "--session", "abc", "--errors-only")["rows"]
        self.assertEqual([row["tool"] for row in errors], ["read", "bash"])
        self.assertEqual(self.run_cli("skills")["rows"], [
            dict(name="harness-audit", explicit=1, reads=1, failed=1)])
        self.assertNotIn("private", str(self.run_cli("prompts", "--text")))

    def test_routing_matches_only_the_prompt_before_a_load(self):
        self.session(message("user", "Review my branch"),
                     message("toolResult", toolName="codemode", details={"calls": [
                         dict(name="read", status="ok", args={"path": "code-review/SKILL.md"})]}),
                     message("user", "Review again"),
                     message("user", '<skill name="code-review" location="x">rules</skill>Review diff'))
        rows = self.run_cli("routing", "review", "--skill", "code-review")["rows"]
        self.assertEqual([(r["explicit"], r["reads"]) for r in rows],
                         [(True, 0), (False, 0), (False, 1)])

    def test_narrow_filters_and_duplicate_activity(self):
        event = message("assistant", usage=USAGE, model="test", provider="p")
        event["id"] = "same"
        self.session(event, event, message("assistant", model="other", usage=USAGE))
        result = self.run_cli("cost", "--by", "session", "--model", "P/test")
        self.assertEqual(result["rows"][0]["usd"], .25)
        self.assertEqual(result["warnings"]["duplicate_entries"], 1)
        self.run_cli("search", fail=True)
        self.run_cli("routing", "query", fail=True)
        self.run_cli("tools", "--limit", "0", fail=True)

    def test_privacy_scope_search_and_bad_line(self):
        path = self.session(message("user", "No, use local data. token=HIDDEN"),
                            message("assistant", [dict(type="thinking", thinking="private"),
                                                  dict(type="text", text="Done")]),
                            message("toolResult", "private", toolName="bash"),
                            message("system", "private"))
        self.session(message("user", "Other project"), sid="abc456", cwd="/other")
        with path.open("a") as stream:
            stream.write('{"partial":')
        before = path.read_bytes()
        self.assertNotIn("local data", str(self.run_cli("prompts")))
        result = self.run_cli("corrections", "--text")
        self.assertEqual(result["matches"], 1)
        self.assertNotIn("HIDDEN", str(result))
        self.assertEqual(result["warnings"]["invalid_entries"], 1)
        shown = self.run_cli("show", "--session", "abc", "--text")
        self.assertNotIn("private", str(shown))
        self.assertNotIn("Other project", str(shown))
        self.assertEqual(self.run_cli("search", "LOCAL", "--role", "user")["matches"], 1)
        self.assertEqual(self.run_cli("search", "private")["matches"], 0)
        self.run_cli("show", "--session", "abc", "--all-projects", fail=True)
        self.run_cli("show", fail=True)
        self.assertEqual(before, path.read_bytes())


if __name__ == "__main__":
    unittest.main()
