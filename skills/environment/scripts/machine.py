"""Preview local platform facts or refresh the skill-owned snapshot."""

import argparse
import json
import os
import platform
import tempfile
from datetime import datetime, timezone
from pathlib import Path


FORMAT = "environment/platform-v1"
FIELDS = {"os", "architecture", "kernel", "id", "version_id", "variant_id", "version"}


def machine_dir():
    data = Path(os.environ.get("XDG_DATA_HOME", ""))
    if not data.is_absolute():
        data = Path(os.environ.get("HOME") or Path.home()) / ".local" / "share"
    if not data.is_absolute():
        raise ValueError("Expected an absolute home directory")
    return data / "machine"


def discover():
    system = platform.system()
    facts = {"os": system, "architecture": platform.machine()}
    if system == "Linux":
        facts["kernel"] = platform.release()
        try:
            release = platform.freedesktop_os_release()
        except OSError:
            release = {}
        for key in ("ID", "VERSION_ID", "VARIANT_ID"):
            if key in release:
                facts[key.lower()] = release[key]
    elif system == "Darwin":
        facts.update(os="macOS", version=platform.mac_ver()[0])
    elif system == "Windows":
        facts["version"] = platform.version()
    return {
        "format": FORMAT,
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "facts": facts,
    }


def refresh(root, snapshot):
    if root.is_symlink():
        raise ValueError("Refusing a linked machine directory")
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = root / "observed.json"
    if target.is_symlink() or (target.exists() and not target.is_file()):
        raise ValueError(f"Not a regular snapshot: {target}")
    if target.exists():
        old = json.loads(target.read_text(encoding="utf-8"))
        if not (
            isinstance(old, dict)
            and old.keys() == snapshot.keys()
            and old.get("format") == FORMAT
            and isinstance(old["facts"], dict)
            and old["facts"].keys() <= FIELDS
        ):
            raise ValueError(f"Unrecognized snapshot: {target}")

    stream = tempfile.NamedTemporaryFile(dir=root, delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            stream.write((json.dumps(snapshot, indent=2) + "\n").encode())
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="write observed.json")
    args = parser.parse_args()
    try:
        snapshot = discover()
        if args.refresh:
            print(refresh(machine_dir(), snapshot))
        else:
            print(json.dumps(snapshot, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
