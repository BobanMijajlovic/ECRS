#!/usr/bin/env python3
"""Checks the migrations against the rules of `database-design` and `ecrs-database`.

Runs the migrations on an empty database in memory and asks SQLite what came out, so the
result is checked, not the text. Only rules with one right answer are here; what needs
judgement (is the ADR the right one, is the index worth its price) stays with the review.

    check_migrations.py                 every `database/migrations` folder under crates/ and apps/
    check_migrations.py <folder>        one migrations folder
    check_migrations.py <file.sql>      a schema proposal, checked as one migration without a rollback
"""
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIGRATION_NAME = re.compile(r"^(\d{4})_([a-z][a-z0-9_]*)\.(up|down)\.sql$")
SNAKE_CASE = re.compile(r"^[a-z][a-z0-9_]*$")
TIME_RANGE = "BETWEEN 0 AND 99999999999"

# What an up migration may not hold, with the rule it breaks.
FORBIDDEN_IN_UP = [
    (r"\bDROP\s+TABLE\b", "a migration only adds: no DROP TABLE"),
    (r"\bDROP\s+COLUMN\b", "a migration only adds: no DROP COLUMN"),
    (r"\bRENAME\b", "a migration only adds: no RENAME"),
]
FORBIDDEN_IN_BOTH = [
    (r"\bPRAGMA\b", "no PRAGMA in a migration: connection.rs sets them, a transaction ignores them"),
    (r"\bBEGIN\s+(TRANSACTION|DEFERRED|IMMEDIATE|EXCLUSIVE)\b|\bCOMMIT\b",
     "the runner owns the transaction: no BEGIN or COMMIT"),
    (r"\bCURRENT_(TIME|DATE|TIMESTAMP)\b|\b(random|randomblob|unixepoch|julianday)\s*\(|'now'",
     "the same database every time: no clock and no random value"),
]


def strip_sql(sql, keep_strings=False):
    """Removes comments, and the content of string literals unless asked to keep it."""
    out, i, n = [], 0, len(sql)
    while i < n:
        two = sql[i:i + 2]
        if two == "--":
            end = sql.find("\n", i)
            i = n if end == -1 else end
        elif two == "/*":
            end = sql.find("*/", i + 2)
            i = n if end == -1 else end + 2
            out.append(" ")
        elif sql[i] == "'":
            j = i + 1
            while j < n:
                if sql[j] == "'":
                    if sql[j + 1:j + 2] == "'":
                        j += 2
                        continue
                    break
                j += 1
            out.append(sql[i:j + 1] if keep_strings else "''")
            i = j + 1
        else:
            out.append(sql[i])
            i += 1
    return "".join(out)


class Report:
    def __init__(self):
        self.failures = []

    def fail(self, where, message):
        self.failures.append(f"{where}: {message}")


def snapshot(connection):
    return list(connection.iterdump())


def user_tables(connection):
    rows = connection.execute(
        "SELECT name, strict FROM pragma_table_list "
        "WHERE schema = 'main' AND type = 'table' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()
    return {name: bool(strict) for name, strict in rows}


def columns_of(connection, table):
    rows = connection.execute(
        "SELECT name, type, dflt_value, pk FROM pragma_table_xinfo(?) WHERE hidden = 0", (table,)
    ).fetchall()
    return {name: {"type": type_, "default": default, "pk": pk} for name, type_, default, pk in rows}


def check_schema(connection, where, report, columns_with_allowed_default=frozenset()):
    check_names = {}
    tables = user_tables(connection)

    for name, kind in connection.execute(
        "SELECT name, type FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%'"
    ):
        if not SNAKE_CASE.match(name):
            report.fail(where, f"{kind} `{name}`: names are snake_case")

    for table, strict in tables.items():
        if not strict:
            report.fail(where, f"`{table}`: every table is STRICT")

        sql = strip_sql(connection.execute(
            "SELECT sql FROM sqlite_schema WHERE type = 'table' AND name = ?", (table,)
        ).fetchone()[0])
        named = re.findall(r"\bCONSTRAINT\s+(\w+)\s+CHECK\s*\(", sql, re.I)
        if len(re.findall(r"\bCHECK\s*\(", sql, re.I)) != len(named):
            report.fail(where, f"`{table}`: a CHECK has no name (CONSTRAINT {table}_<column>_<what it guards>)")
        for check in named:
            if not check.startswith(table + "_"):
                report.fail(where, f"`{table}`: check `{check}` doesn't start with `{table}_`")
            if check in check_names:
                report.fail(where, f"check name `{check}` is used in `{check_names[check]}` and `{table}`")
            check_names[check] = table

        foreign_key_columns = set()
        for row in connection.execute("SELECT * FROM pragma_foreign_key_list(?)", (table,)):
            _, _, parent, column, _, on_update, on_delete, _ = row
            foreign_key_columns.add(column)
            if (on_update, on_delete) != ("NO ACTION", "NO ACTION"):
                report.fail(where, f"`{table}.{column}` → `{parent}`: a foreign key only refuses, "
                                   f"no ON UPDATE / ON DELETE action")

        columns = columns_of(connection, table)
        single_primary_key = sum(1 for c in columns.values() if c["pk"]) == 1
        for column, info in columns.items():
            full = f"`{table}.{column}`"
            if info["type"] not in ("INTEGER", "TEXT", "BLOB"):
                report.fail(where, f"{full}: type {info['type'] or 'none'}; only INTEGER, TEXT and BLOB (never REAL)")
            if info["default"] is not None and (table, column) not in columns_with_allowed_default:
                report.fail(where, f"{full}: no DEFAULT (only for a column a migration adds to an existing table)")

            is_plain_id = info["pk"] and single_primary_key and info["type"] == "INTEGER"
            if is_plain_id or column in foreign_key_columns:
                continue
            if not any(check.startswith(f"{table}_{column}_") for check in named):
                report.fail(where, f"{full}: no CHECK on its limits (`{table}_{column}_<what it guards>`)")
            if info["type"] in ("TEXT", "BLOB") and not re.search(
                rf"\blength\s*\(\s*{re.escape(column)}\s*\)", sql, re.I
            ):
                report.fail(where, f"{full}: {info['type']} without a CHECK on length({column})")
            if column.endswith("_at"):
                time_check = rf"\bCONSTRAINT\s+{table}_{column}_range\s+CHECK\s*\(\s*{column}\s+{TIME_RANGE}\s*\)"
                if info["type"] != "INTEGER" or not re.search(time_check, sql, re.I):
                    report.fail(where, f"{full}: a time is INTEGER with "
                                       f"`{table}_{column}_range CHECK ({column} {TIME_RANGE})`")


def check_integrity(connection, where, report):
    result = connection.execute("PRAGMA integrity_check").fetchall()
    if result != [("ok",)]:
        report.fail(where, f"PRAGMA integrity_check: {result}")
    broken = connection.execute("PRAGMA foreign_key_check").fetchall()
    if broken:
        report.fail(where, f"PRAGMA foreign_key_check: {broken}")


def check_text(path, text, patterns, report):
    without_comments = strip_sql(text, keep_strings=True)
    for pattern, message in patterns:
        if re.search(pattern, without_comments, re.I):
            report.fail(path.name, message)


def run(connection, path, report):
    try:
        connection.executescript(path.read_text(encoding="utf-8"))
        return True
    except sqlite3.Error as error:
        report.fail(path.name, f"doesn't run: {error}")
        return False


def new_connection():
    connection = sqlite3.connect(":memory:")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def check_folder(folder, report):
    migrations = {}
    for path in sorted(folder.iterdir()):
        if path.suffix != ".sql":
            continue
        match = MIGRATION_NAME.match(path.name)
        if not match:
            report.fail(path.name, "a migration is named NNNN_<what_it_adds>.up.sql or .down.sql")
            continue
        number, name, direction = match.groups()
        entry = migrations.setdefault(int(number), {})
        if direction in entry or entry.get("name", name) != name:
            report.fail(path.name, f"migration {number} has more than one name or file per direction")
        entry["name"] = name
        entry[direction] = path

    if sorted(migrations) != list(range(1, len(migrations) + 1)):
        report.fail(str(folder), f"versions must be 0001, 0002, … without a gap; found {sorted(migrations)}")

    connection = new_connection()
    for number in sorted(migrations):
        up, down = migrations[number].get("up"), migrations[number].get("down")
        if not up or not down:
            report.fail(f"{number:04d}", "every migration has both an .up.sql and a .down.sql")
            if not up:
                return
        check_text(up, up.read_text(encoding="utf-8"), FORBIDDEN_IN_UP + FORBIDDEN_IN_BOTH, report)
        if down:
            check_text(down, down.read_text(encoding="utf-8"), FORBIDDEN_IN_BOTH, report)

        before = snapshot(connection)
        columns_before = {t: set(columns_of(connection, t)) for t in user_tables(connection)}
        if not run(connection, up, report):
            return
        after = snapshot(connection)
        added_to_existing = frozenset(
            (table, column)
            for table, old in columns_before.items()
            for column in set(columns_of(connection, table)) - old
        )
        check_schema(connection, up.name, report, added_to_existing)
        check_integrity(connection, up.name, report)

        if down:
            if not run(connection, down, report):
                return
            if snapshot(connection) != before:
                report.fail(down.name, "after the rollback the database is not what it was before the migration")
            if not run(connection, up, report):
                return
            if snapshot(connection) != after:
                report.fail(up.name, "forward, back and forward again doesn't give the same database")


def check_proposal(path, report):
    connection = new_connection()
    check_text(path, path.read_text(encoding="utf-8"), FORBIDDEN_IN_UP + FORBIDDEN_IN_BOTH, report)
    if run(connection, path, report):
        check_schema(connection, path.name, report)
        check_integrity(connection, path.name, report)


def main(arguments):
    if arguments:
        targets = [Path(argument) for argument in arguments]
    else:
        targets = sorted(
            folder
            for top in ("crates", "apps")
            for folder in (ROOT / top).glob("**/database/migrations")
            if "target" not in folder.parts
        )

    report = Report()
    checked = 0
    for target in targets:
        if target.is_dir():
            if any(target.glob("*.sql")):
                check_folder(target, report)
                checked += 1
        elif target.is_file():
            check_proposal(target, report)
            checked += 1
        else:
            report.fail(str(target), "not found")

    for failure in report.failures:
        print(failure)
    if report.failures:
        print(f"migrations: {len(report.failures)} failed")
        return 1
    print(f"migrations: clean ({checked} checked)" if checked else "migrations: none yet")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
