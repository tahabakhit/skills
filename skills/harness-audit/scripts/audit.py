#!/usr/bin/env python3
"""Local setup, Codex usage and skill-read evidence. Python 3.11+."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import math
import os
from pathlib import Path
import re
import sys
import tomllib

sys.dont_write_bytecode = True
from sessions import instant, skill_names, when

try:
    from compression import zstd
except ImportError:  # Python < 3.14 or built without libzstd
    zstd = None

STREAM_ERRORS = (OSError, EOFError, TypeError, KeyError, AttributeError, ValueError)
if zstd is not None:
    STREAM_ERRORS += (zstd.ZstdError,)


def profile(client):
    if client == "pi":
        return Path(os.getenv("PI_CODING_AGENT_DIR", "~/.pi/agent")).expanduser()
    return Path(os.getenv("CODEX_HOME", "~/.codex")).expanduser()


def setup(client, cwd):
    base = profile(client)
    config = base / ("settings.json" if client == "pi" else "config.toml")
    result = {"client": client, "config": "absent", "instructions": 0, "instruction_bytes": 0}
    if config.exists():
        if not config.is_file() or config.stat().st_size > 2**21:
            raise ValueError
        data = config.read_text()
        parsed = json.loads(data) if client == "pi" else tomllib.loads(data)
        if not isinstance(parsed, dict):
            raise ValueError
        result["config"] = "parsed"
        for field in (("packages", "extensions", "skills") if client == "pi"
                      else ("profiles", "mcp_servers")):
            value = parsed.get(field, [])
            result[field] = len(value) if isinstance(value, (dict, list)) else None

    roots = {base / "skills", Path.home() / ".agents/skills"}
    contexts = {base}
    for directory in (cwd, *cwd.parents):
        contexts.add(directory)
        roots.add(directory / ".agents/skills")
        if client == "pi":
            roots.add(directory / ".pi/skills")
        if (directory / ".git").exists():
            break
    names = Counter()
    for root in roots:
        if root.is_dir():
            for child in root.iterdir():
                if not child.name.startswith(".") and (child / "SKILL.md").is_file():
                    names[child.name] += 1
    for directory in contexts:
        candidates = ["AGENTS.md"] if client == "pi" else ["AGENTS.override.md", "AGENTS.md"]
        for name in candidates:
            path = directory / name
            if path.is_file() and path.stat().st_size:
                result["instructions"] += 1
                result["instruction_bytes"] += path.stat().st_size
                break
    return dict(result, skill_candidates=names.total(),
                duplicate_names=sum(n > 1 for n in names.values()),
                limits="Static candidates only. Trust, overrides and actual injection may differ.")


def records(stream, stats):
    """Bound memory and report incomplete streams without echoing raw lines."""
    total = 0
    while line := stream.readline(16 * 1024 * 1024 + 1):
        total += len(line)
        if total > 64 * 1024 * 1024 or len(line) > 16 * 1024 * 1024:
            stats["truncated"] += 1
            return
        try:
            obj = json.loads(line)
            if not isinstance(obj, dict) or not isinstance(obj.get("type"), str):
                raise ValueError
        except (ValueError, RecursionError):
            stats["skipped"] += 1
            yield {}
        else:
            yield obj


def trace(client, skill):
    stats, pending, events = Counter(), set(), []
    rows = records(sys.stdin.buffer, stats)
    header = "session" if client == "pi" else "thread.started"
    if next(rows, {}).get("type") != header:
        raise ValueError
    for line, row in enumerate(rows, 2):
        kind = row.get("type")
        if kind in ("session", "thread.started") or not kind:
            raise ValueError
        if client == "pi":
            if kind != "message":
                continue
            msg = row["message"]
            if msg["role"] == "user":
                stats["turns"] += 1
            elif msg["role"] == "assistant":
                for part in msg.get("content", []):
                    if isinstance(part, dict) and part.get("type") == "toolCall":
                        if skill in skill_names(part.get("name"), part.get("arguments")):
                            pending.add(part["id"])
                            events.append([line, "attempt"])
            elif msg["role"] == "toolResult" and msg.get("toolCallId") in pending:
                pending.remove(msg["toolCallId"])
                events.append([line, {True: "failed", False: "success"}.get(msg.get("isError"), "unknown")])
        elif kind == "turn.started":
            stats["turns"] += 1
        elif kind in ("item.started", "item.completed"):
            item = row["item"]
            if item["type"] != "command_execution":
                continue
            key = item["id"]
            if key not in pending and skill in skill_names("bash", item):
                pending.add(key)
                events.append([line, "attempt"])
            if kind == "item.completed" and key in pending:
                pending.remove(key)
                code = item.get("exit_code")
                failed = item.get("status") == "failed" or code not in (None, 0)
                ok = code == 0 or item.get("status") == "completed"
                events.append([line, "failed" if failed else "success" if ok else "unknown"])
    if not stats["turns"] or stats["truncated"]:
        raise ValueError
    return dict(stats, observations=events, missing_results=len(pending),
                limits="Direct reads and simple shell candidates only. Command status does not prove a file was read.")


def outcome(tool, output):
    if isinstance(output, list):
        output = output[0].get("text", "") if output and isinstance(output[0], dict) else ""
    if isinstance(output, str):
        if tool == "exec":
            if output.startswith("Script completed"):
                return "success"
            if output.startswith("Script failed"):
                return "failed"
        if tool in ("exec_command", "write_stdin"):
            match = re.search(r"^(?:Process exited with code |Exit code: )(-?\d+)$",
                              output.partition("\nOutput:")[0], re.M)
            if match:
                return "success" if match[1] == "0" else "failed"
    return "unknown"


def scan(stream, cwd, start, end, stats, tools):
    rows = records(stream, stats)
    header = next(rows, {})
    if header.get("type") != "session_meta":
        stats["invalid_headers"] += 1
        return
    project = header["payload"]["cwd"]
    if cwd is not None and project != str(cwd):
        return
    active, tasks, prompts = False, 0, 0
    pending = {}
    last_total = None
    for row in rows:
        if not row:
            continue
        try:
            stamp = instant(row["timestamp"])
            if not start <= stamp < end:
                continue
            p = row["payload"]
            kind = (row["type"], p.get("type"))
            active = True
            if kind == ("event_msg", "task_started"):
                tasks += 1
            elif kind == ("event_msg", "user_message"):
                prompts += 1
            elif kind == ("event_msg", "token_count"):
                info = p.get("info") or {}
                usage = info.get("last_token_usage")
                total = info.get("total_token_usage")
                if not usage or (total and total == last_total):
                    continue
                amounts = [usage.get(k, 0) for k in ("input_tokens", "cached_input_tokens", "output_tokens")]
                if any(type(n) is not int or n < 0 for n in amounts) or amounts[1] > amounts[0]:
                    raise ValueError
                last_total = total
                stats.update(dict(zip(("input", "cached", "output"), amounts)))
                stats["samples"] += 1
            elif row["type"] == "response_item" and kind[1] in ("function_call", "custom_tool_call"):
                name = p["name"]
                pending[p["call_id"]] = name
                tools[name if name in ("exec", "exec_command", "apply_patch", "write_stdin",
                                       "shell", "shell_command", "update_plan") else "other"] += 1
            elif row["type"] == "response_item" and kind[1] in ("function_call_output", "custom_tool_call_output"):
                name = pending.pop(p["call_id"], None)
                stats[outcome(name, p.get("output")) if name else "unmatched"] += 1
        except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
            stats["skipped"] += 1
    stats["sessions"] += int(active)
    stats["turns"] += tasks or prompts
    stats["missing_results"] += len(pending)


def sessions(cwd, start, end, rates):
    root = profile("codex") / "sessions"
    if not root.is_dir() or start >= end:
        raise ValueError
    stats, tools = Counter(), Counter()
    for path in root.rglob("rollout-*.jsonl*"):
        if path.is_symlink() or not path.is_file():
            continue
        compressed = path.name.endswith(".jsonl.zst")
        if not compressed and path.suffix != ".jsonl":
            continue
        if compressed:
            plain = path.with_suffix("")
            if plain.is_file() and not plain.is_symlink():
                stats["duplicate_archives"] += 1
                continue
            if zstd is None:
                stats["unsupported_archives"] += 1
                continue
        # Discard partial counts if a corrupt stream fails partway through.
        local, calls = Counter(), Counter()
        try:
            opener = zstd.open if compressed else open
            with opener(path, "rb") as stream:
                scan(stream, cwd, start, end, local, calls)
        except STREAM_ERRORS:
            stats["skipped_files"] += 1
            continue
        stats.update(local)
        tools.update(calls)
        if compressed:
            stats["compressed_sessions"] += local["sessions"]
    estimate = None
    if rates:
        a, b, c = map(float, rates.split(","))
        if not all(math.isfinite(x) and x >= 0 for x in (a, b, c)):
            raise ValueError
        if stats["samples"]:
            estimate = ((stats["input"] - stats["cached"]) * a + stats["cached"] * b +
                        stats["output"] * c) / 1e6
    return dict(stats, sessions=stats["sessions"], turns=stats["turns"], tools=tools,
                since=start.isoformat(), until=end.isoformat(), estimated_usd=estimate,
                scope="all" if cwd is None else "cwd",
                limits="Wrapper status excludes nested commands. Replayed sessions may overlap.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("setup", "trace", "sessions"):
        sub = commands.add_parser(command)
        if command != "sessions":
            sub.add_argument("client", choices=("codex", "pi"))
        if command == "trace":
            sub.add_argument("skill")
        elif command == "setup":
            sub.add_argument("--cwd", type=Path, default=Path.cwd())
        else:
            scope = sub.add_mutually_exclusive_group()
            scope.add_argument("--cwd", type=Path, default=Path.cwd())
            scope.add_argument("--all-projects", action="store_true")
            sub.add_argument("--since", type=when)
            sub.add_argument("--until", type=when, default=datetime.now(timezone.utc))
            sub.add_argument("--rates", metavar="INPUT,CACHED,OUTPUT")
    args = parser.parse_args()
    if args.command == "trace":
        return trace(args.client, args.skill)
    cwd = args.cwd.resolve(strict=True)
    if not cwd.is_dir():
        raise ValueError
    if args.command == "setup":
        return setup(args.client, cwd)
    start = args.since or args.until - timedelta(days=7)
    return sessions(None if args.all_projects else cwd, start, args.until, args.rates)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), allow_nan=False))
    except (OSError, KeyError, ValueError, TypeError, AttributeError, OverflowError):
        sys.exit("Invalid or unavailable scope, configuration, rates or trace. Check --help.")
