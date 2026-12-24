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

    @staticmethod
    def bash_preview(command, status="ok", output=""):
        call = dict(name="bash", args=command, status=status)
        return message("toolResult", output, toolName="codemode", details=dict(calls=[call]))

    def test_visible_despite_failure(self):
        self.session(message("user", "try again"),
                     self.bash_preview('{"command":"cat ~/skills/rex/SKILL.md; ls ...',
                                       "error", "---\nname: rex\n---"))
        for args in [("skills",), ("routing", "again", "--skill", "rex")]:
            row = self.run_cli(*args)["rows"][0]
            self.assertEqual((row["bash_failed"], row["bash_visible"]), (1, 1))

    def test_no_guessed_skill(self):
        self.session(*(self.bash_preview('{"command":"' + cmd + '...', output="---\nname: rex\n---")
                       for cmd in ("echo /rex/SKILL.md;", "cat /rex/SKILL.md")))
        self.assertEqual(self.run_cli("skills")["rows"], [])

    def test_prefix_is_not_exact(self):
        prefix = '{"command":"ls ' + "x" * 120 + "..."
        self.session(message("user", "try again"), self.bash_preview(prefix, "error"),
                     self.bash_preview(prefix))
        row = self.run_cli("summary")["rows"][0]
        self.assertEqual((row["retries"], row["possible_retries"], row["corrections"]), (0, 1, 1))

    def test_exact_retry_and_turn_reset(self):
        command = '{"command":"pwd"}'
        self.session(message("user", "try again"), self.bash_preview(command, "error"),
                     self.bash_preview(command, "error"), message("user", "try another directory"),
                     self.bash_preview(command))
        row = self.run_cli("summary")["rows"][0]
        self.assertEqual((row["retries"], row["possible_retries"], row["corrections"]), (1, 0, 1))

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
        self.assertEqual([r["name"] for r in tools], ["read", "codemode", "bash"])
        self.assertEqual((tools[0]["calls"], tools[0]["errors"], tools[0]["retries"]), (2, 1, 1))
        errors = self.run_cli("show", "--session", "abc", "--errors-only")["rows"]
        self.assertEqual([row["tool"] for row in errors], ["read", "bash"])
        self.assertEqual(self.run_cli("skills")["rows"], [
            dict(name="harness-audit", explicit=1, reads=1, failed=1, bash_candidates=0, bash_failed=0, bash_visible=0)])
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

    def test_wrapper_and_retrieval_have_independent_denominators(self):
        fetch = dict(name="mcp__donsetch__web_fetch", status="ok")
        self.session(
            message("toolResult", '[meta] {"ok":true,"degraded":true}\n{"ok":false}',
                    toolName="codemode", details={"calls": [fetch, fetch]}),
            message("toolResult", r'[meta] {\"content_ok\":false}', toolName="codemode",
                    details={"calls": [fetch, dict(name="bash", status="error")]}),
            message("toolResult", toolName="codemode", isError=True,
                    details={"calls": [dict(name="bash", status="ok")]}),
            message("toolResult", toolName="codemode"),
            message("toolResult", '[meta] {"ok":false}', toolName="bash"))
        row = self.run_cli("summary")["rows"][0]
        self.assertEqual((row["wrappers"], row["wrapper_errors"]), (4, 1))
        self.assertEqual((row["calls"], row["errors"]), (6, 1))
        self.assertEqual((row["nested_calls"], row["nested_errors"]), (5, 1))
        self.assertEqual((row["web_results"], row["web_status_visible"],
                          row["web_failure_markers"], row["web_degraded_markers"]), (2, 2, 1, 1))
        tools = {r["name"]: r for r in self.run_cli("tools")["rows"]}
        self.assertEqual(tools["codemode"]["error_pct"], 25)
        self.assertEqual(tools[fetch["name"]]["errors"], 0)

    def test_skill_candidates_do_not_count_as_reads(self):
        self.session(message("user", "review this"),
                     message("assistant", [dict(type="toolCall", id="a", name="bash",
                         arguments={"command": 'cat "$HOME/skills/review/SKILL.md"; echo done'})]),
                     message("toolResult", toolName="bash", toolCallId="a"),
                     message("toolResult", toolName="codemode", details={"calls": [
                         dict(name="read", args={"path": ["review/SKILL.md", None,
                              "other/SKILL.md", "README.md"]}, status="ok"),
                         dict(name="bash", args={"command": "echo foo/SKILL.md"}, status="ok"),
                         dict(name="bash", args={"command": "cat x > foo/SKILL.md"}, status="ok"),
                         dict(name="bash", args={"command": "head -5 review/SKILL.md"}, status="error")]}))
        report = self.run_cli("skills")
        self.assertEqual(report["warnings"], {})
        self.assertEqual([r["name"] for r in report["rows"]], ["review", "other"])
        route = self.run_cli("routing", "review", "--skill", "review")["rows"][0]
        self.assertEqual((route["reads"], route["bash_candidates"], route["bash_failed"]), (1, 1, 1))
        self.assertEqual(self.run_cli("summary")["rows"][0]["calls"], 5)

    def test_volume_counts_text_once_per_result(self):
        self.session(message("toolResult", "x" * 9999, toolName="bash"),
                     message("toolResult", [{"type": "text", "text": "y" * 10000},
                                            {"type": "image", "data": "private"}],
                             toolName="codemode", details={"calls": [{"name": "bash"}, {"name": "read"}]}),
                     message("toolResult", "private", toolName="codemode",
                             details={"calls": [{"name": "bash"}, {"name": "bash"}]}))
        rows = self.run_cli("volume")["rows"]
        self.assertEqual([(r["name"], r["chars"], r["large_results"]) for r in rows],
                         [("codemode:mixed", 10000, 1), ("bash", 9999, 0), ("codemode:bash", 7, 0)])
        self.assertNotIn("private", str(rows))

    def test_native_profile_is_separate(self):
        import os
        runs = self.root / "agents/runs/job"
        runs.mkdir(parents=True)
        (self.root / "sessions").mkdir()
        self.session(message("assistant", usage=USAGE)).rename(runs / "session.jsonl")
        for source, count in [("main", 0), ("linked", 0), ("native", 1)]:
            output = subprocess.check_output([sys.executable, str(CLI), "summary", "--json",
                "--source", source, "--since", DAY], cwd=self.root,
                env={"PI_CODING_AGENT_DIR": str(self.root), "PATH": os.environ["PATH"]})
            self.assertEqual(json.loads(output)["sessions"], count)


if __name__ == "__main__":
    unittest.main()
