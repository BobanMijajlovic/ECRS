#!/usr/bin/env bash
# Is the checking itself set up? The tools are installed, and every rule catches the sample
# in lint/self-test/ that breaks it. Run after installing, and after adding or changing a rule.
set -u
cd "$(dirname "$0")/.."

failed=0
ok() { printf '  ok      %s\n' "$1"; }
bad() { printf '  FAILED  %s\n' "$1"; failed=1; }

echo "tools"
for tool in cargo cargo-fmt cargo-clippy cargo-deny ast-grep python3; do
    if command -v "$tool" >/dev/null 2>&1; then ok "$tool"; else bad "$tool is not installed"; fi
done

echo "our Rust rules (lint/rust/): each must catch its sample"
found=$(ast-grep scan -c lint/self-test/sgconfig.yml --json=stream 2>/dev/null \
    | python3 -c 'import json, sys; print(" ".join(sorted({json.loads(line)["ruleId"] for line in sys.stdin if line.strip()})))')
for rule in lint/rust/*.yml; do
    id=$(basename "$rule" .yml)
    case " $found " in
        *" $id "*) ok "$id" ;;
        *) bad "$id caught nothing: add a sample that breaks it to lint/self-test/crates/" ;;
    esac
done

echo "migrations (scripts/check_migrations.py)"
if python3 scripts/check_migrations.py lint/self-test/migrations-good >/dev/null; then
    ok "a correct migration passes"
else
    bad "a correct migration is refused"
fi
refused=$(python3 scripts/check_migrations.py lint/self-test/migrations-bad)
for expected in "snake_case" "STRICT" "a CHECK has no name" "only refuses" "never REAL" "no DEFAULT" \
                "no CHECK on its limits" "without a CHECK on length" "a time is INTEGER" "after the rollback"; do
    case "$refused" in
        *"$expected"*) ok "refuses: $expected" ;;
        *) bad "does not refuse: $expected" ;;
    esac
done

echo "the hook before a commit"
if [ "$(git config core.hooksPath)" = ".githooks" ]; then
    ok "switched on"
else
    printf '  off     switch it on once per clone: git config core.hooksPath .githooks\n'
fi

printf '\n'
if [ "$failed" -ne 0 ]; then
    echo "self-test: FAILED"
    exit 1
fi
echo "self-test: the checks are set up"
