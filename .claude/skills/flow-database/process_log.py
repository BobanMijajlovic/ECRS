#!/usr/bin/env python3
"""Keeps `process-log.md` of a flow: the time and the tokens of every agent run.

The numbers come from the transcripts Claude Code saves, never from an agent's own guess.

    process_log.py start <part folder>
    process_log.py add <part folder> --phase plan --round 1 --agent <id> --result "15 questions"

`start` is run when a feature starts, and again in each new session that continues it.
`add` is run once for each agent that returned, also when a continued agent returns again:
what was already written for it is taken off.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
PHASES = ["plan", "verify", "fix plan", "plan tests", "build", "review", "test", "final build"]
COUNTS = ["calls", "new", "cached", "output"]
RUN_HEAD = ["Finished", "Phase", "Round", "Agent", "Model", "Time", "Model calls",
            "New input", "From cache", "Output", "Result", "Id"]
MAIN_HEAD = ["Session", "From", "Time", "Model calls", "New input", "From cache", "Output"]
TOTAL_HEAD = ["Phase", "Rounds", "Agent runs", "Time", "Model calls", "New input", "From cache", "Output",
              "Last result"]
UNMEASURED = "not measured"
NESTED = "↳ "


def moment(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def starts_work(entry):
    """A message that wakes the agent up: not the result of a tool it called itself."""
    if entry.get("type") != "user" or entry.get("isMeta"):
        return False
    content = (entry.get("message") or {}).get("content")
    return isinstance(content, str) or not any(
        isinstance(part, dict) and part.get("type") == "tool_result" for part in content or [])


def measure(transcript, since=None):
    """Seconds of work without the waiting between two turns, and the tokens of each model call."""
    usages, models, seconds, begun, last = {}, set(), 0.0, None, None
    for line in transcript.read_text().splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = entry.get("type")
        if kind not in ("user", "assistant") or not entry.get("timestamp"):
            continue
        at = moment(entry["timestamp"])
        if since and at < since:
            continue
        if starts_work(entry):
            if begun:
                seconds += (last - begun).total_seconds()
            begun = at
        begun, last = begun or at, at
        message = entry.get("message") or {}
        if kind == "assistant" and message.get("usage") and message.get("model") != "<synthetic>":
            usages[message["id"]] = message["usage"]
            models.add(message["model"].removeprefix("claude-"))
    if begun:
        seconds += (last - begun).total_seconds()

    def total(*names):
        return sum(usage.get(name) or 0 for usage in usages.values() for name in names)

    return {"seconds": round(seconds), "calls": len(usages),
            "new": total("input_tokens", "cache_creation_input_tokens"),
            "cached": total("cache_read_input_tokens"), "output": total("output_tokens"),
            "model": ", ".join(sorted(models)), "last": last}


def meta_of(transcript):
    path = transcript.with_suffix(".meta.json")
    return json.loads(path.read_text()) if path.exists() else {}


def with_children(transcript, depth=0):
    """The agent and every agent its skills started, each with how deep it is."""
    yield transcript, depth
    own_id = transcript.stem.removeprefix("agent-")
    for other in sorted(transcript.parent.glob("agent-*.jsonl"), key=lambda p: p.stat().st_mtime):
        if meta_of(other).get("parentAgentId") == own_id:
            yield from with_children(other, depth + 1)


def clock(seconds):
    hours, rest = divmod(int(seconds), 3600)
    return f"{hours}:{rest // 60:02}:{rest % 60:02}"


def seconds_of(text):
    if text == UNMEASURED:
        return 0
    hours, minutes, seconds = map(int, text.split(":"))
    return hours * 3600 + minutes * 60 + seconds


def number(text):
    return int(text.replace(",", "")) if text[:1].isdigit() else 0


def table(head, rows):
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(lines + ["| " + " | ".join(row) + " |" for row in rows])


def read_rows(text, title):
    _, _, section = text.partition(f"## {title}\n")
    lines = [line for line in section.partition("\n## ")[0].splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[2:]]


def summed(rows, first_count, time_at, timed_rows):
    return [clock(sum(seconds_of(row[time_at]) for row in timed_rows))] + [
        f"{sum(number(row[first_count + i]) for row in rows):,}" for i in range(len(COUNTS))]


def totals(runs, mains):
    result = []
    for phase in PHASES:
        rows = [row for row in runs if row[1] == phase]
        if rows:
            # A nested agent works while its parent waits, so its time is already in the parent's.
            own = [row for row in rows if not row[3].startswith(NESTED)]
            missing = sum(row[6] == UNMEASURED for row in rows)
            count = f"{len(rows)} ({missing} {UNMEASURED})" if missing else str(len(rows))
            result.append([phase, str(len({row[2] for row in rows})), count,
                           *summed(rows, 6, 5, own), own[-1][10]])
    result.append(["main conversation", "", "", *summed(mains, 3, 2, mains), ""])
    everything = [clock(sum(seconds_of(row[3]) for row in result))] + [
        f"{sum(number(row[4 + i]) for row in result):,}" for i in range(len(COUNTS))]
    result.append(["**all**", "", str(len(runs)), *everything, ""])
    return result


def write(path, part, runs, mains):
    path.write_text(f"""# {part}: database, process log

Written by `.claude/skills/flow-database/process_log.py`, never by hand. Time is hours:minutes:seconds
of work, without waiting for the developer. Agents that ran in parallel are added together. A line
with {NESTED.strip()} was started by the agent above it, and its time is already in that agent's.

## Totals
{table(TOTAL_HEAD, totals(runs, mains))}

## Runs
{table(RUN_HEAD, runs)}

## Main conversation
{table(MAIN_HEAD, mains)}
""")


def refresh_main(mains, session):
    transcript = next(PROJECTS.glob(f"*/{session}.jsonl"), None)
    row = next((row for row in mains if row[0] == session), None)
    if row is None:
        row = [session, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")]
        mains.append(row)
    if transcript is None:
        row[2:] = [UNMEASURED] * 5
        return
    found = measure(transcript, moment(row[1]))
    row[2:] = [clock(found["seconds"])] + [f"{found[name]:,}" for name in COUNTS]


def add(runs, args):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    result = args.result.replace("|", "/").replace("\n", " ")
    transcript = next(PROJECTS.glob(f"*/*/subagents/agent-{args.agent}.jsonl"), None)
    if transcript is None:
        runs.append([now, args.phase, str(args.round), args.name or "?", "?",
                     *[UNMEASURED] * 5, result, args.agent])
        print(f"no transcript of agent {args.agent}: written as {UNMEASURED}", file=sys.stderr)
        return
    for path, depth in with_children(transcript):
        agent_id = path.stem.removeprefix("agent-")
        found = measure(path)
        earlier = [row for row in runs if row[-1] == agent_id]
        seconds = found["seconds"] - sum(seconds_of(row[5]) for row in earlier)
        counts = [found[name] - sum(number(row[6 + i]) for row in earlier)
                  for i, name in enumerate(COUNTS)]
        if counts[0] <= 0:
            if depth == 0:
                sys.exit(f"agent {agent_id} did nothing since its last line: nothing written")
            continue
        finished = found["last"].astimezone().strftime("%Y-%m-%d %H:%M")
        runs.append([finished, args.phase, str(args.round),
                     NESTED * depth + meta_of(path).get("agentType", "?"), found["model"],
                     clock(max(seconds, 0)), *[f"{count:,}" for count in counts],
                     result if depth == 0 else "", agent_id])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["start", "add"])
    parser.add_argument("folder", type=Path, help="doc/flows/<part>/database")
    parser.add_argument("--phase", choices=PHASES)
    parser.add_argument("--round", type=int)
    parser.add_argument("--agent", help="the agent's id, as the Agent tool returned it")
    parser.add_argument("--name", help="the agent's name, used only when its transcript is gone")
    parser.add_argument("--result", help="what it gave, in a few words")
    parser.add_argument("--session", default=os.environ.get("CLAUDE_CODE_SESSION_ID"))
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"{args.folder} is not a folder")
    if not args.session:
        parser.error("CLAUDE_CODE_SESSION_ID is not set: pass --session")
    if args.command == "add" and None in (args.phase, args.round, args.agent, args.result):
        parser.error("add needs --phase, --round, --agent and --result")

    path = args.folder / "process-log.md"
    text = path.read_text() if path.exists() else ""
    runs, mains = read_rows(text, "Runs"), read_rows(text, "Main conversation")
    if args.command == "add":
        add(runs, args)
    refresh_main(mains, args.session)
    write(path, args.folder.resolve().parent.name, runs, mains)
    print(path)


if __name__ == "__main__":
    main()
