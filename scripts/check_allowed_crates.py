#!/usr/bin/env python3
"""Fails when a crate under crates/ depends on a library that is not in ADR-0040.

Reads `cargo metadata --no-deps --format-version 1` on stdin and lint/allowed-crates.txt.
Our own crates (path dependencies) and dev-dependencies are not checked.
"""
import json
import sys
from pathlib import Path

ALLOWED_FILE = Path(__file__).resolve().parent.parent / "lint" / "allowed-crates.txt"

allowed = {
    line.strip()
    for line in ALLOWED_FILE.read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#")
}
not_allowed = sorted({
    f"{package['name']}: `{dependency['name']}` is not in ADR-0040"
    for package in json.load(sys.stdin)["packages"]
    if "/crates/" in package["manifest_path"]
    for dependency in package["dependencies"]
    if dependency.get("path") is None and dependency["kind"] != "dev" and dependency["name"] not in allowed
})
print("\n".join(not_allowed) if not_allowed else "clean")
sys.exit(1 if not_allowed else 0)
