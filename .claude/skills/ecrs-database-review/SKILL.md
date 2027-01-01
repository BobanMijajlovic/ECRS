---
name: ecrs-database-review
description: Use when a change touches an ECRS SQLite database - a migration, a CREATE TABLE or CREATE INDEX, a new or changed column, SQL in a database folder, or a schema proposal in doc/ - and before such a change is reported as done. Also when code is added or generated that reads or writes such a database (a query, a bind, a row struct). Warns the developer wherever the code does not fit the database or the database does not fit its ADRs, and reviews it for the smallest storage and for query speed, by the database-review procedure with ECRS's settings. Pass the files or the diff to review, or `full` (also `all`) to review every query and index of the database. Runs in its own clean context and changes nothing.
context: fork
agent: ecrs-database-review
---

# ECRS database review

What to review: $ARGUMENTS

Follow the general `database-review` skill (`.claude/skills/database-review/SKILL.md`) step
by step, reading the parts in its `references/` that the change touches, and
`references/sqlite.md`. This file gives only ECRS's settings for it and
ECRS's own checks; it restates nothing. If `database-review` is not in your context, read it
first.

## Settings

| Setting of `database-review` | In ECRS |
|---|---|
| Rules | `database-design`, then `ecrs-database` on top (`.claude/skills/ecrs-database/SKILL.md`); where they differ, `ecrs-database` wins |
| Decisions | the ADRs in `doc/adr/` and `doc/DATABASE.md`. A decision is a sentence of an ADR or of its dated amendment; an answer of the developer is written as a dated amendment, and the review names the ADR it goes into |
| Schema source | the migrations in `database/migrations/`; until they exist, the files of `doc/schema/` |
| Unit of growth | 1000 receipts: a receipt has 5 lines, 1–2 payments, 1–3 taxes, 1 PFR request. The ceiling and the row figures are in `doc/DATABASE.md`; the size figure for "too large" is 10 MB at the ceiling |
| Fill | `doc/schema/fill.sql` until the code exists, then `database/fill.sql`. Counts when it doesn't cover a table: 20 000 articles, or 10 000 receipts with 5 lines each |
| The one place for the database | the project's `database` folder (`ecrs-database`, section 9) |

A change of the database is also schema text in `doc/`; a change of code is also a
`sync-protocol` message of a table. For code alone, the sync checks below still apply: the
flag and the transaction are kept by code.

**Hot**, when the code shows it with no doubt: a scan or a keypad entry of an article; a
key press or a pause in a search field; adding or changing a receipt line; issuing a receipt
(every row and lookup on that path); opening the sale screen; a timer or a background loop
(sync, status polling, the print queue). A hot query without its index is MUST also on a
small table that may grow (articles, clients), and a missing `deleted_at IS NULL` that keeps
a partial index from being used counts as not served.

**Rare**: once per opening of a settings, report or import screen, once per start, or in a
migration.

**Writes per action** are counted for one receipt with 5 lines and for one saved article;
the cashier waits for them, and with `synchronous = FULL` each transaction is a disk sync.

**Bytes**: Serbian letters with marks are 2 bytes. A shared id made on a till
(origin × 2^32 + n) is 5 bytes as the row's key and 6 as a foreign key.

## What the code must send

| Column | The code must send | Finding if it sends |
|---|---|---|
| Money (× 100) | `i64`, already multiplied, rounded once in `pos-domain` | `f64`, a `Decimal` or a string; the amount in dinars; a value multiplied twice |
| Quantity (× 1000) | `i64`, already multiplied | `f64`; pieces as 1 instead of 1000 |
| Time | `i64`, Unix seconds, UTC | milliseconds, local time, a formatted string |
| Yes/no | `bool` | text (`"true"`), a number other than 0 or 1 |
| A choice from a list | the enum, as its number | the enum's name as text; a number with no enum behind it |
| Id | `u32` or `i64`, as the table's rule says | a string, a UUID, an id from another table's range |
| Text | `String` within the column's length | a longer string the `CHECK` will refuse at run time |
| Nullable column | `Option<T>` | an empty string or 0 standing for "none" |

## ECRS's own findings

Decided by the `ecrs-database` rules, so not asked and not "Column without a decision":
`id`, the `_at` columns, money × 100, quantity × 1000, a column that repeats a decided one.
A receipt's own copy of names and prices is not a "Repeated value". The updates that stay
are the list in `ecrs-database`, section 6. The review doesn't propose two forms of
quantity, a width limit on ids, or `REAL`.

**Two files in one action**: one action whose statements write tables of two database files
(`esir.db` and an attached `plus.db`), in one transaction or in two. → MUST: in WAL mode
the two files are not committed together when the power goes. Name the tables and the file
each is in; where they should live is the developer's decision.

**Sorted by the raw name**: `ORDER BY` on a text column that holds Serbian text (`name`),
in SQL or by a plain sort of the rows in code. → `ORDER BY name_key`; show the order of
Č, Š, Ž, Đ before and after. A table with no key column: a question, by "Column without a
decision".

**Statement in the wrong folder**: a statement in `database/<a>/` whose `FROM` table is
another one; a child table with a folder of its own; a table without its
`<table>_row.rs` or `<table>_queries.rs`; a `mod.rs`; a row turned into Rust types outside
its `<table>_row.rs`. → Move it; name the folder.

**Delete of an unsynced row**: a `DELETE` on a table that goes to the server which does not
require `synced_at` to be set. → MUST, beside "Delete without proof".

## Sync and safety

Beside step 7 of `database-review` (`references/migration.md`); any of these missing is a **Broken rule** finding.

- A table that goes to the server has `synced_at`, and when it can hold more than 1000
  rows also a partial index on the unsynced rows (a small table read whole has none); a
  local-only table has neither.
- A change writes the row, `synced_at = NULL` and the `outbox` row in one transaction.
- `synced_at` is set only on the server's confirmation, and only when no later unconfirmed
  `outbox` row exists for the record.
- Signed receipts and saved daily reports keep their no-change triggers; the change opens no
  new way to update or delete them.
- A table that grows with receipts says how the yearly cleanup handles it.
- A rewrite of a whole growing table is a finding: on a till with two years of receipts it
  takes minutes and needs twice the disk.
- The migration uses nothing newer than the SQLite inside the shipped build.
- **The sync register is in step**: every touched table and column is in the register of
  `doc/DATABASE.md` and, when it travels, in its `sync-protocol` message with the same meaning
  and range. Once the backend exists, also in the server's table.

## Constraints

Those of `database-review`, and: `sqlite3` only on an in-memory or scratch database, never
on a real `esir.db`.

## Answer

The answer of `database-review`, with the Size table per 1000 receipts and "ADR" for
"record". ECRS's own findings above are MUST where marked; "Sorted by the raw name" and
"Statement in the wrong folder" are SHOULD.

## Why its own settings?

The procedure is the same for any database; what "hot", "large" and "decided" mean is not.
A till's cashier waits for every write, a receipt is a signed document, and every limit
lives in an ADR. Those are stated here once, so the general procedure can stay general.
