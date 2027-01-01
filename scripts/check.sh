#!/usr/bin/env bash
# Every check that has one right answer, then the build, in one command. Changes no source file.
# Clean here is the condition for "done" (ecrs-rust section 8, ecrs-database section 11)
# and for a commit (.githooks/pre-commit). Tests are not run here: `cargo test --workspace`.
set -u
cd "$(dirname "$0")/.."

failed=0
step() { printf '\n== %s\n' "$1"; }
fail() { printf '%s\n' "$1"; failed=1; }
need() { command -v "$1" >/dev/null 2>&1 || { fail "$1 is not installed: $2"; return 1; }; }

step "file names (ecrs-rust, section 4)"
layout=$(
    find crates -name mod.rs -not -path '*/tests/common/mod.rs' -not -path '*/target/*' \
        | sed 's/$/: no mod.rs, the module file is named as its folder/'
    find crates -path '*/src/*' \( -name utils.rs -o -name helpers.rs -o -name common.rs -o -name types.rs \) \
        -not -path '*/target/*' | sed 's/$/: name the file by the one thing it holds/'
    find crates -path '*/database/*' -name '*_row.rs' -not -path '*/target/*' | while read -r row; do
        [ -f "${row%_row.rs}_queries.rs" ] || echo "$row: the table has no _queries.rs"
    done
    find crates -path '*/database/*' -name '*_queries.rs' -not -path '*/target/*' | while read -r queries; do
        [ -f "${queries%_queries.rs}_row.rs" ] || echo "$queries: the table has no _row.rs"
    done
)
[ -z "$layout" ] && echo "clean" || fail "$layout"

step "our Rust rules (ast-grep, lint/rust/)"
if need ast-grep "brew install ast-grep"; then
    ast-grep scan || failed=1
fi

step "migrations (scripts/check_migrations.py)"
python3 scripts/check_migrations.py || failed=1

if [ ! -f Cargo.toml ]; then
    step "cargo: not run, there is no workspace yet"
else
    step "lints are the workspace's"
    lints=$(
        grep -q '^\[workspace\.lints\.clippy\]' Cargo.toml \
            || echo "Cargo.toml: [workspace.lints] is missing (ecrs-rust, section 8)"
        for manifest in crates/*/Cargo.toml; do
            [ -f "$manifest" ] || continue
            grep -A1 '^\[lints\]' "$manifest" | grep -q '^workspace *= *true' \
                || echo "$manifest: needs [lints] workspace = true"
        done
    )
    [ -z "$lints" ] && echo "clean" || fail "$lints"

    step "libraries are the ones of ADR-0040 (lint/allowed-crates.txt)"
    cargo metadata --no-deps --format-version 1 | python3 scripts/check_allowed_crates.py || failed=1

    step "cargo fmt --check"
    cargo fmt --all --check || failed=1

    step "cargo clippy"
    cargo clippy --workspace --all-targets -- -D warnings || failed=1

    step "cargo deny (deny.toml)"
    if need cargo-deny "brew install cargo-deny"; then
        cargo deny check bans sources || failed=1
    fi

    # Last, and only on code that passed: clippy proves the types, the build proves it links.
    if [ "$failed" -eq 0 ]; then
        step "cargo build"
        cargo build --workspace --all-targets || failed=1
    else
        step "cargo build: not run, a check above failed"
    fi
fi

printf '\n'
if [ "$failed" -ne 0 ]; then
    echo "check: FAILED. A check that fails is fixed, not noted."
    exit 1
fi
echo "check: clean"
