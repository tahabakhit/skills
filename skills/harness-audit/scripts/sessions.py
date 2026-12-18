#!/usr/bin/env python3
"""Read-only Pi JSONL diagnostics. Python 3.10+, standard library only."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys

UTC = timezone.utc
NOW = datetime.now(UTC)
COMMANDS = ("summary", "cost", "tools", "skills", "prompts", "corrections",
            "search", "show", "compare", "routing")
CORRECTION = re.compile(
    r"^(?:no\b|nope\b|wrong\b|actually\b|stop\b|don['’]t\b|do not\b|"
    r"i (?:said|meant|asked|already told)\b|that['’]s not\b|not what\b|"
    r"you (?:missed|forgot|should|didn['’]t)\b)", re.I)
SKILL = re.compile(r'^<skill name="([^"]+)"[^>]*>.*?</skill>\s*', re.S)
SECRET = re.compile(
    r"(?i)-----BEGIN [^-]*PRIVATE KEY-----.*|(?:bearer\s+|(?:password|token|"
    r"secret|api[_-]?key)[\"']?\s*[:=]\s*[\"']?)[^\s,]+|"
    r"(?:sk-|gh[pousr]_|github_pat_|AKIA)[\w-]{10,}")


def instant(value):
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value / 1000, UTC)
    dt = datetime.fromisoformat(value.removesuffix("Z") + ("+00:00" if value.endswith("Z") else ""))
    return dt.replace(tzinfo=dt.tzinfo or UTC).astimezone(UTC)


def when(value):
    match = re.fullmatch(r"(\d+)([mhdw])", value)
    try:
        if match:
            return NOW - timedelta(minutes=int(match[1]) *
                                   dict(m=1, h=60, d=1440, w=10080)[match[2]])
        return instant(value)
    except (ValueError, OverflowError):
        raise argparse.ArgumentTypeError("use 7d, 12h or an ISO timestamp (default UTC)")


def options():
    p = argparse.ArgumentParser(description=__doc__, epilog=(
        "Default: current project, last 7 days UTC, no linked child sessions. "
        "Text is opt-in. Compare uses equal windows around --at."))
    p.add_argument("report", choices=COMMANDS)
    p.add_argument("query", nargs="?", help="literal search phrase, case insensitive")
    scope = p.add_mutually_exclusive_group()
    scope.add_argument("--cwd", type=Path, help="exact project directory")
    scope.add_argument("--all-projects", action="store_true")
    p.add_argument("--root", type=Path, help="Pi sessions directory (overrides profile)")
    p.add_argument("--session", help="unique session ID or prefix within scope")
    p.add_argument("--source", choices=("main", "linked"), default="main",
                   help="linked: child/ambiguous sessions only; never sum both sources")
    p.add_argument("--since", type=when)
    p.add_argument("--until", type=when)
    p.add_argument("--at", type=when, help="change boundary for compare")
    p.add_argument("--by", choices=("total", "project", "session", "model", "day", "kind"))
    p.add_argument("--model", help="substring of provider/model for usage reports")
    p.add_argument("--skill", help="skill name to check with routing")
    p.add_argument("--role", choices=("user", "assistant"), help="search only")
    p.add_argument("--errors-only", action="store_true", help="only failures in tools or show")
    p.add_argument("--text", action="store_true", help="include short, sensitive excerpts")
    p.add_argument("--limit", type=int, default=20, help="1-200 rows (default 20)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if not 1 <= a.limit <= 200:
        p.error("--limit must be 1-200")
    if (a.report in ("search", "routing")) != bool(a.query):
        p.error("provide a nonempty phrase for search or routing only")
    if (a.report == "routing") != bool(a.skill):
        p.error("use routing PHRASE --skill NAME")
    if a.role and a.report != "search":
        p.error("--role applies to search only")
    if a.errors_only and a.report not in ("tools", "show"):
        p.error("--errors-only applies to tools and show only")
    if a.report == "show" and not a.session:
        p.error("show requires --session ID")
    if (a.model or a.by) and a.report not in ("cost", "summary"):
        p.error("--by and --model apply to summary and cost only")
    if a.report == "compare":
        if a.limit < 2:
            p.error("compare needs --limit of at least 2 for both windows")
        if not a.at or a.until or a.since:
            p.error("compare needs --at instead of --since/--until")
        span = min(timedelta(days=7), NOW - a.at)
        if span <= timedelta(0):
            p.error("--at must be in the past")
        a.since, a.until = a.at - span, a.at + span
    elif a.at:
        p.error("--at is for compare only")
    a.until = a.until or NOW
    a.since = a.since or a.until - timedelta(days=7)
    if a.since >= a.until:
        p.error("--since must precede --until")
    a.cwd = None if a.all_projects else str((a.cwd or Path.cwd()).expanduser().resolve())
    a.by = a.by or ("day" if a.report == "cost" else "total")
    return a


def session_root(a):
    agent = Path(os.getenv("PI_CODING_AGENT_DIR", "~/.pi/agent")).expanduser()
    root = a.root or os.getenv("PI_CODING_AGENT_SESSION_DIR")
    settings = agent / "settings.json"
    if not root and settings.is_file():
        root = json.loads(settings.read_text()).get("sessionDir")
    path = Path(root or agent / "sessions").expanduser()
    if not path.is_dir():
        raise ValueError("sessions directory unavailable; specify --root")
    return path


def sessions(a, root, warnings):
    # Only inspect headers to establish scope. Never follow parentSession paths.
    selected = []
    for path in root.rglob("*.jsonl"):
        if path.is_symlink() or not path.is_file():
            continue
        try:
            with path.open("rb") as stream:
                head = json.loads(stream.readline(65536))
            if not isinstance(head, dict) or head.get("type") != "session":
                continue
            sid, cwd = head["id"], head["cwd"]
            if not isinstance(sid, str) or not isinstance(cwd, str):
                raise ValueError
            if a.cwd and os.path.normpath(cwd) != a.cwd:
                continue
            if a.session and not sid.startswith(a.session):
                continue
            selected.append((instant(head["timestamp"]), sid, cwd, path, bool(head.get("parentSession"))))
        except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError):
            warnings["invalid_headers"] += 1
    if a.session and len(selected) != 1:
        raise ValueError(f"session prefix matches {len(selected)} headers in scope; use a unique ID")
    return sorted(selected)


def entries(path, warnings):
    with path.open("rb") as stream:
        next(stream, None)
        for line, raw in enumerate(stream, 2):
            try:
                entry = json.loads(raw)
                msg = entry.get("message", {}) if entry["type"] == "message" else {}
                yield line, instant(entry.get("timestamp") or msg["timestamp"]), entry, msg
            except (ValueError, TypeError, KeyError, AttributeError, OverflowError, OSError):
                warnings["invalid_entries"] += 1


def body(msg):
    content = msg.get("content", "")
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content
                     if isinstance(b, dict) and b.get("type") == "text")


def safe(value):
    return SECRET.sub("[redacted]", " ".join(str(value).split()))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).digest()


def usage(entry, msg):
    kind = entry["type"]
    if msg.get("role") == "assistant":
        record, kind = msg, "assistant"
    elif msg.get("role") == "toolResult":
        record, kind = msg, "tool:" + msg.get("toolName", "?")
    elif kind in ("usage", "compaction", "branch_summary"):
        record = entry
        if kind == "usage":
            kind = "usage:" + entry.get("kind", "?")
    else:
        return None, None, {}
    model = record.get("responseModel") or record.get("model")
    key = f"{record.get('provider', '?')}/{model}" if model else "Tools/summaries"
    return key, kind, record.get("usage") or {}


def operations(msg, pending):
    """Prefer actual nested records over guesses from JavaScript source."""
    if msg.get("role") == "assistant":
        for block in msg.get("content", []):
            if isinstance(block, dict) and block.get("type") == "toolCall":
                pending[block.get("id")] = block.get("arguments")
    if msg.get("role") != "toolResult":
        return
    args = pending.pop(msg.get("toolCallId"), None)
    name = msg.get("toolName", "?")
    calls = (msg.get("details") or {}).get("calls") if name == "codemode" else None
    if not calls or msg.get("isError"):
        yield name, args, bool(msg.get("isError"))
    for call in calls or []:
        preview = call.get("args")
        if isinstance(preview, str):
            try:
                preview = json.loads(preview)
            except ValueError:
                preview = None
        yield call.get("name", "?"), preview, call.get("status") != "ok"


def account(stats, data):
    if not data:
        return
    values = {key: data.get(key, 0) for key in ("input", "output", "cacheRead", "cacheWrite")}
    if not all(isinstance(n, int) and n >= 0 for n in values.values()):
        raise ValueError("invalid token counts")
    cost = (data.get("cost") or {}).get("total")
    stats.update(values)
    if isinstance(cost, (int, float)) and math.isfinite(cost):
        stats["usd"] += cost
    else:
        stats["unpriced"] += 1


def error_pct(counts):
    return round(100 * counts["errors"] / counts["calls"], 1) if counts["calls"] else None


def metrics(counts):
    tokens = sum(counts[k] for k in ("input", "output", "cacheRead", "cacheWrite"))
    eligible = tokens - counts["output"]
    return dict(usd=round(counts["usd"], 6), tokens=tokens, error_pct=error_pct(counts),
                usd_per_prompt=round(counts["usd"] / counts["prompts"], 6) if counts["prompts"] else None,
                cache_pct=round(100 * counts["cacheRead"] / eligible, 1) if eligible else None,
                **{k: counts[k] for k in ("input", "output", "cacheRead", "cacheWrite",
                  "unpriced", "calls", "errors", "retries", "compactions", "prompts", "corrections")})


class Report:
    def __init__(self, a):
        self.a = a
        self.warnings = Counter()
        self.groups = defaultdict(Counter)
        self.tools = defaultdict(Counter)
        self.skills = defaultdict(Counter)
        self.rows = []
        self.matches = 0
        self.seen = set()
        self.ids = set()
        if a.report == "compare":
            self.groups.update(before=Counter(), after=Counter())

    def add_row(self, row):
        self.matches += 1
        self.rows.append(row)
        if len(self.rows) > self.a.limit:
            self.rows.sort(key=lambda r: (r["time"], r["line"]))
            del self.rows[0]

    def excerpt(self, at, sid, line, role, text, tool, failures):
        a = self.a
        if a.report not in ("prompts", "corrections", "search", "show"):
            return
        if role not in ("user", "assistant") and not (a.report == "show" and tool):
            return
        if a.errors_only and not failures:
            return
        if not text and not tool:
            return
        start = 0
        if a.report == "search":
            if a.role and a.role != role:
                return
            index = text.casefold().find(a.query.casefold())
            if index < 0:
                return
            start = max(0, index - 60)
        elif a.report != "show" and (role != "user" or
                (a.report == "corrections" and not CORRECTION.match(text))):
            return
        row = dict(time=at.isoformat(), session=sid, line=line, role=role)
        if tool:
            row["tool"] = tool[:240]
            row["errors"] = failures
        elif a.text:
            row["excerpt"] = safe(text)[start:start + 240]
        self.add_row(row)

    def scan(self, header):
        created, sid, cwd, path, parent = header
        a = self.a
        # A fork replays entries older than its header. Child runs may also
        # have parentSession. Keep ambiguous linked files separate by default.
        nested = any(part.endswith(".subagents") or part in ("subagents", "agents")
                     for part in path.relative_to(self.root).parts[:-1])
        linked = nested or parent
        pending, previous = {}, {}
        route = None
        first = True
        for line, at, entry, msg in entries(path, self.warnings):
            if first:
                if parent and not nested and at < created:
                    linked = False
                first = False
                if linked != (a.source == "linked"):
                    if a.session:
                        raise ValueError("session is in the other source; switch --source main/linked")
                    return
            if parent and at < created:
                continue
            if not a.since <= at < a.until:
                continue
            try:
                model, kind, data = usage(entry, msg)
                if a.model and (not model or a.model.casefold() not in model.casefold()):
                    continue
                # Pi can copy entries across forked files. Entry IDs alone
                # are short and not globally unique.
                if entry.get("id"):
                    key = (entry["id"], at, entry["type"])
                    if key in self.seen:
                        self.warnings["duplicate_entries"] += 1
                        continue
                    self.seen.add(key)
                self.ids.add(sid)
                role = msg.get("role")
                if a.report == "compare":
                    group = "before" if at < a.at else "after"
                elif a.by in ("model", "kind") and not data:
                    continue
                else:
                    group = dict(total="total", day=at.date().isoformat(), session=sid,
                                 project=cwd, model=model, kind=kind)[a.by]
                counts = self.groups[group]
                account(counts, data)
                if entry["type"] == "compaction":
                    counts["compactions"] += 1
                text = ""
                if role == "user":
                    previous.clear()
                    pending.clear()
                    text = body(msg).strip()
                    expanded = SKILL.match(text)
                    if expanded:
                        self.skills[expanded[1]]["explicit"] += 1
                        text = text[expanded.end():].strip()
                    if a.report == "routing":
                        route = None
                        if a.query.casefold() in text.casefold():
                            explicit = expanded and expanded[1] == a.skill
                            route = dict(time=at.isoformat(), session=sid, line=line,
                                         explicit=bool(explicit), reads=0, failed=0)
                            self.add_row(route)
                    counts["prompts"] += 1
                    if CORRECTION.match(text):
                        counts["corrections"] += 1
                elif role == "assistant" and a.report in ("search", "show"):
                    text = body(msg)
                names, failures = [], 0
                for name, args, failed in operations(msg, pending):
                    failures += int(failed)
                    if a.report == "show" and (not a.errors_only or failed):
                        names.append(name)
                    counts["calls"] += 1
                    counts["errors"] += int(failed)
                    stats = self.tools[name]
                    stats["calls"] += 1
                    stats["errors"] += int(failed)
                    if args is not None:
                        signature = digest(args)
                        last = previous.get(name)
                        if last and last[0] == signature:
                            stats["repeats"] += 1
                            stats["retries"] += int(last[1])
                            counts["retries"] += int(last[1])
                        previous[name] = (signature, failed)
                    else:
                        previous.pop(name, None)
                    if name == "read" and isinstance(args, dict):
                        target = Path(args.get("path", ""))
                        if target.name == "SKILL.md" and target.parent.name:
                            field = "failed" if failed else "reads"
                            self.skills[target.parent.name][field] += 1
                            if route is not None and target.parent.name == a.skill:
                                route[field] += 1
                self.excerpt(at, sid, line, role, text, ",".join(names), failures)
            except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
                self.warnings["invalid_entries"] += 1

    def results(self):
        a = self.a
        self.root = session_root(a)
        for header in sessions(a, self.root, self.warnings):
            try:
                self.scan(header)
            except OSError:
                self.warnings["unreadable_files"] += 1
        if a.report in ("summary", "cost", "compare"):
            rows = [dict(group=k, **metrics(v)) for k, v in self.groups.items()]
            if a.report != "compare":
                rows.sort(key=lambda r: r["group"] if a.by == "day" else r["usd"], reverse=True)
        elif a.report in ("tools", "skills"):
            is_tool = a.report == "tools"
            fields = ("calls", "errors", "repeats", "retries") if is_tool else ("explicit", "reads", "failed")
            table = self.tools if is_tool else self.skills
            rows = [dict(name=k, **{field: v[field] for field in fields}) for k, v in table.items()]
            if a.errors_only:
                rows = [r for r in rows if r["errors"]]
            if is_tool:
                for row in rows:
                    row["error_pct"] = error_pct(row)
            rank = "errors" if a.errors_only else "calls"
            rows.sort(key=lambda r: r.get(rank, 0) + r.get("reads", 0) + r.get("explicit", 0), reverse=True)
        else:
            rows = sorted(self.rows, key=lambda r: (r["time"], r["line"]), reverse=a.report != "show")
        return dict(since=a.since.isoformat(), until=a.until.isoformat(),
                    source=a.source, sessions=len(self.ids), matches=self.matches or len(rows),
                    warnings=dict(self.warnings), rows=rows[:a.limit])


def main():
    a = options()
    result = Report(a).results()
    if a.json:
        print(json.dumps(result, allow_nan=False))
        return
    print(f"{result['since']} to {result['until']} | {a.source} | {result['sessions']} sessions")
    if result["warnings"]:
        print("Skipped:", result["warnings"], file=sys.stderr)
    rows = result["rows"]
    if not rows:
        print("No matching records.")
        return
    if len(rows) < result["matches"]:
        print(f"Showing {len(rows)} of {result['matches']}")
    for row in rows:
        print("  ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in row.items()))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, AttributeError) as exc:
        sys.exit(str(exc) if type(exc) is ValueError else "Could not read profile or session data")
