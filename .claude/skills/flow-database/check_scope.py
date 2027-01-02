#!/usr/bin/env python3
"""Shows exactly which files an agent of the flow changed, and whether it was allowed to.

    check_scope.py save <snapshot folder>
    check_scope.py compare <snapshot folder> [--build-log doc/flows/<part>/database/build-log.md]

`save` is run before an agent starts: it remembers the commit and copies every uncommitted file.
`compare` is run after it and lists what differs. With --build-log (after the builder) it fails
when a changed file isn't in the newest entry of the log, or when a test file was changed.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

MANIFEST = "snapshot.json"
# Written by the reading skills while an agent works, so never the agent's own change.
SAVED_ANSWERS = ("doc/fiscalization-serbia/", "doc/competitors/", "doc/screens/", "doc/decisions/")


def git(*arguments):
    return subprocess.run(["git", *arguments], check=True, capture_output=True, text=True).stdout


def names(output):
    return {name for name in output.split("\0") if name}


def uncommitted():
    return names(git("diff", "--name-only", "--no-renames", "-z", "HEAD")) | names(
        git("ls-files", "--others", "--exclude-standard", "-z"))


def content(path):
    return path.read_bytes() if path.is_file() else None


def committed(commit, name):
    shown = subprocess.run(["git", "show", f"{commit}:{name}"], capture_output=True)
    return shown.stdout if shown.returncode == 0 else None


def save(root, folder):
    if folder.exists():
        if any(folder.iterdir()) and not (folder / MANIFEST).is_file():
            sys.exit(f"{folder} is not a snapshot folder: nothing was deleted")
        shutil.rmtree(folder)
    files = folder / "files"
    files.mkdir(parents=True)
    dirty = sorted(uncommitted())
    for name in dirty:
        if (root / name).is_file():
            (files / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / name, files / name)
    (folder / MANIFEST).write_text(json.dumps({"commit": git("rev-parse", "HEAD").strip(), "dirty": dirty}))
    print(f"snapshot: {len(dirty)} uncommitted files saved")


def changed_since(root, folder):
    if not (folder / MANIFEST).is_file():
        sys.exit(f"{folder} holds no snapshot: run `save` before the agent starts")
    before = json.loads((folder / MANIFEST).read_text())
    dirty, commit = set(before["dirty"]), before["commit"]
    candidates = dirty | uncommitted() | names(
        git("diff", "--name-only", "--no-renames", "-z", commit, "HEAD"))
    return sorted(
        name for name in candidates
        if content(root / name) != (content(folder / "files" / name) if name in dirty
                                    else committed(commit, name)))


def newest_entry(build_log):
    entries = re.split(r"^## Build ", build_log.read_text(), flags=re.M)
    if len(entries) < 2:
        sys.exit(f"{build_log} has no entry `## Build <n>`")
    return entries[-1]


def is_named(name, entry):
    return re.search(rf"(?<![\w./-]){re.escape(name)}(?![\w/-]|\.\w)", entry) is not None


def is_test(name):
    return name.endswith("_tests.rs") or "/tests/" in name


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["save", "compare"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--build-log", type=Path)
    args = parser.parse_args()
    root = Path(git("rev-parse", "--show-toplevel").strip())

    if args.command == "save":
        save(root, args.folder)
        return 0

    record = entry = None
    if args.build_log:
        entry = newest_entry(args.build_log)
        record = args.build_log.resolve().parent.relative_to(root.resolve()).as_posix() + "/"
    failed = 0
    changed = changed_since(root, args.folder)
    for name in changed:
        if name.startswith(SAVED_ANSWERS):
            note = "saved by a reading skill"
        elif entry is None:
            note = "changed"
        elif is_test(name):
            note, failed = "A TEST FILE: the builder never changes one", failed + 1
        elif name.startswith(record):
            note = "the record"
        elif is_named(name, entry):
            note = "in the build log"
        else:
            note, failed = "NOT IN THE BUILD LOG", failed + 1
        print(f"{name}: {note}")
    print(f"scope: {len(changed)} files changed" + (f", {failed} not allowed" if entry else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
