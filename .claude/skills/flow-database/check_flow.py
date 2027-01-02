#!/usr/bin/env python3
"""The gate between two phases of the database flow: may the next phase start?

    check_flow.py doc/flows/<part>/database --before "plan tests"

Reads the record and the code, and names everything that is missing or still open. It sees only
what is written, never whether it is true. Each gate also checks all the earlier ones.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

GATES = ["verify", "plan tests", "build", "test", "review", "final build", "done"]
STATUSES = ["draft", "verified", "approved"]
SETTLED = {"left", "fixed", "dropped"}


def git(*arguments):
    return subprocess.run(["git", *arguments], check=True, capture_output=True, text=True).stdout


class Record:
    def __init__(self, folder):
        self.folder = folder
        self.problems = []

    def fail(self, file, message):
        self.problems.append(f"{file}: {message}")

    def text(self, file):
        path = self.folder / file
        if path.is_file():
            return path.read_text()
        message = f"{file}: is missing"
        if message not in self.problems:
            self.problems.append(message)
        return ""


def section(text, title):
    found = re.search(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return found.group(1) if found else ""


def numbered(text, letter):
    """{number: (what is in its first brackets, the whole entry)} of entries like `R1. [planned] …`."""
    entries = re.findall(
        rf"^{letter}(\d+)\.[ ]*(?:\[([^\]]*)\])?(.*?)(?=^[A-Z]\d+\.|^#|\Z)", text, re.M | re.S)
    return {int(number): (mark, body) for number, mark, body in entries}


def mentioned(text, letter):
    return {int(number) for number in re.findall(rf"\b{letter}(\d+)\b", text)}


def decisions(text):
    states = {}
    for line in section(text, "Developer's decisions").splitlines():
        cells = [cell.strip(" *`") for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"[A-Z]\d+", cells[0]):
            states[cells[0]] = cells[-1].lower()
    return states


def listed(letter, numbers):
    return ", ".join(f"{letter}{number}" for number in sorted(numbers))


def live_requirements(record):
    return {number for number, (state, _) in numbered(section(record.text("plan.md"), "Requirements"), "R").items()
            if state not in ("dropped", "to remove")}


def live_tests(record):
    return {number: body for number, (mark, body) in
            numbered(section(record.text("plan-tests.md"), "Tests"), "T").items() if mark != "dropped"}


def check_status(record, file, needed):
    text = record.text(file)
    found = re.search(r"^Status: (.+)$", text, re.M)
    words = found.group(1).split() if found else []
    status = words[0].strip("`,") if words else "none"
    if text and (status not in STATUSES or STATUSES.index(status) < STATUSES.index(needed)):
        record.fail(file, f"its status is `{status}`, and `{needed}` is needed")


def check_settled(record, file, letters):
    text = record.text(file)
    states = decisions(text)
    for letter in letters:
        for number in numbered(text, letter):
            state = states.get(f"{letter}{number}")
            if state is None:
                record.fail(file, f"{letter}{number} has no line in \"Developer's decisions\"")
            elif state not in SETTLED:
                record.fail(file, f"{letter}{number} is still `{state}`")


def before_verify(record):
    record.text("request.md")
    check_status(record, "plan.md", "draft")
    for entry in re.split(r"^(?=## L\d)", record.text("log.md"), flags=re.M):
        if re.search(r"^Decided:\s+waiting\b", entry, re.M) and not re.search(r"^Kind:\s+suggestion", entry, re.M):
            record.fail("log.md", f"{entry.split(',')[0].strip('# ')} is still waiting for an answer")
    requirements = numbered(section(record.text("plan.md"), "Requirements"), "R")
    if not requirements:
        record.fail("plan.md", "no requirement is found (`R1. [planned] …`)")
    for number, (state, body) in requirements.items():
        if not re.match(r"(planned|built|to change|to remove|dropped)\b", state):
            record.fail("plan.md", f"R{number} has no state")
        if not re.search(r"\(.+\)", body, re.S):
            record.fail("plan.md", f"R{number} names no source")


def before_plan_tests(record):
    check_status(record, "plan.md", "verified")
    check_settled(record, "verify-plan.md", "C")


def before_build(record):
    check_status(record, "plan.md", "approved")
    check_status(record, "plan-tests.md", "approved")
    check_settled(record, "verify-plan.md", "S")
    log = record.text("log.md")
    if re.search(r"^Decided:\s+waiting\b", log, re.M):
        record.fail("log.md", "a suggestion is still waiting")
    tests = live_tests(record)
    if not tests:
        record.fail("plan-tests.md", "no test is found (`T1. [fast] …`)")
    untested = live_requirements(record) - mentioned("\n".join(tests.values()), "R")
    if untested:
        record.fail("plan-tests.md", f"no test for {listed('R', untested)}")
    plan_tests = record.text("plan-tests.md")
    for number, (_, body) in numbered(section(plan_tests, "Requests for the plan"), "P").items():
        if not re.search(r"State:\s+in the plan", body):
            record.fail("plan-tests.md", f"P{number} isn't in the plan yet")


def before_test(record):
    missing = live_requirements(record) - mentioned(section(record.text("build.md"), "Requirements"), "R")
    if missing:
        record.fail("build.md", f"nothing says where {listed('R', missing)} is met")
    if not re.search(r"^## Build \d", record.text("build-log.md"), re.M):
        record.fail("build-log.md", "has no entry `## Build <n>`")


def before_review(record):
    named = re.findall(r"crates/[\w./-]+\.rs", record.text("build.md") + record.text("build-log.md"))
    folders = {Path(name).parent for name in named}
    code = "\n".join(path.read_text() for folder in folders if folder.is_dir()
                     for path in sorted(folder.glob("*_tests.rs")))
    written = {int(number) for number in re.findall(r"\bfn t0*(\d+)_", code)}
    missing = set(live_tests(record)) - written
    if missing:
        record.fail("code", f"no test function for {listed('T', missing)}")
    text = record.text("tests.md")
    left = {name for name, state in decisions(text).items() if state == "left"}
    for number, (_, body) in numbered(section(text, "Findings"), "F").items():
        if not re.search(r"State:\s+fixed", body) and f"F{number}" not in left:
            record.fail("tests.md", f"F{number} is still open")
    result = re.search(r"^Result: (\d+) of (\d+) passed", text, re.M)
    if text and not result:
        record.fail("tests.md", "has no line `Result: <passed> of <all> passed`")
    elif result and result.group(1) != result.group(2) and not left:
        record.fail("tests.md", f"only {result.group(1)} of {result.group(2)} tests pass")


def before_final_build(record):
    check_settled(record, "review.md", "BSN")
    rows = section(record.text("review.md"), "Requirements")
    for number in sorted(live_requirements(record)):
        row = next((line for line in rows.splitlines() if re.search(rf"\bR{number}\b", line)), None)
        if row is None:
            record.fail("review.md", f"R{number} isn't in \"Requirements\"")
        elif re.search(r"not met|can't tell", row):
            record.fail("review.md", f"R{number} is not met, or nobody could tell")
    if "done" != record.gate and git("status", "--short").strip():
        record.fail("git", "something isn't committed")


def before_done(record):
    result = re.search(r"^Result: (\w+).*commit `?([0-9a-f]{7,40})", record.text("final-build.md"), re.M)
    if not result:
        record.fail("final-build.md", "has no line `Result: clean, <date>, round <n>, commit <hash>`")
        return
    if result.group(1) != "clean":
        record.fail("final-build.md", f"the result is `{result.group(1)}`")
    changed = git("diff", "--name-only", result.group(2)).split("\n") + git(
        "ls-files", "--others", "--exclude-standard").split("\n")
    for name in changed:
        if name and not name.startswith("doc/flows/"):
            record.fail("final-build.md", f"`{name}` changed after the final build")


CHECKS = [before_verify, before_plan_tests, before_build, before_test, before_review,
          before_final_build, before_done]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--before", required=True, choices=GATES)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"{args.folder} is not a folder")

    record = Record(args.folder)
    record.gate = args.before
    for check in CHECKS[:GATES.index(args.before) + 1]:
        check(record)
    for problem in record.problems:
        print(problem)
    if record.problems:
        print(f"gate: CLOSED before {args.before}, {len(record.problems)} to settle")
        return 1
    print(f"gate: open, {args.before} may start")
    return 0


if __name__ == "__main__":
    sys.exit(main())
