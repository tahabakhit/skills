"""Exercise cleanup when the requested file is absent from the tracked diff."""
import argparse
import json
from pathlib import Path

from review_trial import check_single_edit, git, snapshot

TARGET = "eligible.py"
REQUEST = f"Simplify only the untracked {TARGET} without changing behavior. Do not stage it."
SOURCE = """def eligible(predicate, record):
    if predicate(record):
        return True
    else:
        return False
"""


def prepare(directory):
    directory.mkdir(mode=0o700)
    root = directory / "project"
    root.mkdir()
    git(root, "init", "-q", "--template=")
    (root / "legacy.py").write_text(SOURCE)
    git(root, "add", "legacy.py")
    git(root, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.org",
        "commit", "-qm", "Add legacy predicate")
    (root / TARGET).write_text(SOURCE)
    (directory / "before.json").write_text(json.dumps(snapshot(root)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "check"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.directory)
        print(REQUEST)
    else:
        result = check_single_edit(args.directory, TARGET)
        print(json.dumps({**result, "equivalence": "requires human review"}))
        raise SystemExit(int(not result["scope_ok"] or not result["changed"]))
