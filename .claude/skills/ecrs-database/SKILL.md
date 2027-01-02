---
name: ecrs-database
description: Use when designing, changing or reviewing anything in an ECRS SQLite database (esir.db, also plus.db and fiscal.db) - a table, a column, a type, an index, a migration, or how a row is marked as synced - and when writing or generating code that reads or writes such a database (a query, a bound value, a row struct). Holds what ECRS decided on top of the general database-design rules - ADRs as the place of every decision, money and quantity as whole numbers, time in seconds, the id scheme, what never changes, the sync flag, the database folder - and must be read together with database-design.
---

# ECRS database rules

Every table is small, says what it holds, defends its own rules and knows whether the server
has it. What the tables contain is decided in the ADRs and in `doc/DATABASE.md`; this skill is
only how they are written.

**Read the general `database-design` skill with this one, including the parts in its
`references/`** (`columns.md`, `rules.md`, `indexes.md`, `statements.md`): the section
names cited below are in those files. Its rules apply here in full:
every column and limit from a decision, names, constraints, indexes with their price,
statements, migrations. This file holds only what ECRS decided on top of them, section by
section, and where the two differ this file wins. What SQLite itself can and can't do is in
`database-architecture` (`references/sqlite.md`).

## 1. Before writing a table

1. Read `doc/DATABASE.md` and the ADR that decides the data (ADR-0005, 0006, 0011, 0012, 0020
   always apply).
2. List the queries the table must answer (screen, report, sync, cleanup). Columns and indexes
   come from this list, nothing else.
3. Name the owner: **server** (comes by pull), **till** (goes by push), or **local only**
   (never leaves the device), and write the table into the sync register (section 8).
4. A table that grows with receipts says how it is emptied: by the yearly cleanup
   (`doc/DATABASE.md`) and on which condition, or why it never needs to be.

## 2. Every column comes from an ADR

The procedure is `database-design`, "Every column comes from a decision" and "The limits of
every column are known": cite, stop when not defined, ask with a proposal, never invent. In
ECRS:

1. **The decision is an ADR.** Next to the column: `-- ADR-0034: the article's name, at most
   48 characters`, with the amendment when it is one.
2. **Columns every table has by these rules** (`id`, `created_at`, `updated_at`,
   `deleted_at`, `synced_at`) cite ADR-0006 or the section of this skill, once per table.
3. **The developer's answer is written as a dated amendment** to the ADR that owns the table
   (an accepted ADR is never edited in place), or as a new ADR, **before** the column is
   written or changed. First the amendment, then the migration.
4. **Already decided here, so not asked:**

   | Don't ask | Because |
   |---|---|
   | how `id`, `created_at`, `updated_at`, `deleted_at`, `synced_at` look | sections 4, 5 and 8, ADR-0006 |
   | that money is a whole number × 100, never a `REAL` | section 4 |
   | that a quantity is a whole number × 1000 | section 4 |

5. **A new kind of value with decimals** that section 4 has no row for is asked with a
   proposal (a tax rate can be 2,20: "percent × 100 as a whole number, 0 to 10 000.
   Confirm?").
6. **A missing limit is asked with its bytes**: "`items.price`: no ADR gives the largest
   price. I'd propose 99 999 999,99, which is 5 bytes at most. What is the limit?"
7. The limits also go into the Rust type.

## 3. Names

As `database-design`. The domain abbreviations ECRS allows: `pfr`, `pib`, `plu`, `gtin`,
`jid`, `id`.

## 4. Types: the smallest that holds the value

ECRS's decisions for the "Types" table of `database-design`:

| Value | In SQLite | In Rust | Rule |
|---|---|---|---|
| Yes/no | `INTEGER` + `CHECK (x IN (0,1))` | `bool` | |
| A choice from a list | `INTEGER` + `CHECK` on the allowed numbers | an enum, `u8` | Never text. Fiscal lists keep the PFR's own numbers |
| Small number (position, count, percent) | `INTEGER` + `CHECK` on the range | `u8` / `i16` / `i32`, the smallest that fits | |
| Money: every price and amount | `INTEGER`, the value × 100 (12,99 = 1299), **signed** | `i64`, to `rust_decimal` in the `database` folder only | Never `REAL`. May be negative (an advance taken off, a refund) |
| Quantity | `INTEGER`, the value × 1000 (1,250 = 1250; 1 piece = 1000), signed | `i64` | Never `REAL`. One rule for pieces and for weighed goods, no second column or flag |
| Time | `INTEGER`, Unix seconds, UTC | `i64` | Never text, never milliseconds, no time zone stored. Shown and printed in Serbian time (`Europe/Belgrade`). Order within one second comes from the running id |
| Our id | `INTEGER PRIMARY KEY` | `u32` for till-only tables, `i64` for shared ones | Never text, never a UUID. See "Ids" below |
| Text | `TEXT` + `CHECK (length(x) <= N)` | `String` | Only for real text |
| Never searched or summed (raw PFR response, a settings value) | `TEXT` (JSON) or `BLOB` | | Anything searched or summed is a column |

- **SQLite sizes an integer by its value**: 0 and 1 take no bytes, up to 127 one byte, up to
  32 767 two, up to 8 388 607 three, up to 2 147 483 647 four, then 6 and 8. The saving comes
  from storing a number instead of text; the `CHECK` plus the Rust type keep the range.
- **Ids are numbers** (decided 2026-12-29, ADR-0006 amendment). They are never shown or
  printed.
  - **Till-only tables** (receipts, lines, payments, cashier sessions, daily reports): a plain
    running number, 1, 2, 3… No PIB and no till number in the row. On the server the key is
    the pair (till, number).
  - **Shared tables** (articles, categories, units, customers, cashiers), made on the web and
    on tills: `id = origin × 2^32 + running number at that origin`. Origin 0 is the web, so
    its ids stay small; origin N is the till number the server gave at activation. The same
    id is used on the till and on the server.
  - A replacement installation takes over the old till's number and continues every id from
    the last one the server holds (ADR-0006, amendment 2026-12-29), so a larger id is still a
    newer row.
  - A child row that is never referenced on its own has no id: its key is the parent's id
    plus its place (`receipt_id, payment_type`).
- **No column holds a number that is not whole.** `REAL` is not used anywhere: sums would
  drift from what the PFR signed.
- On the server (PostgreSQL) the same column takes the smallest of `smallint`, `integer`,
  `bigint` that holds the same range.
- **Large columns kept apart** here are the PFR's journal text, a raw response, an image.
- **Secrets**: the card PIN, a certificate's password, the license key and the database key
  live in the OS key store (ADR-0005, ADR-0037). A cashier's PIN is
  not one of them: it is an ordinary column, a whole number 0 to 9999, not hashed
  (ADR-0023, amendments 2027-01-01 and 2027-01-02).

## 5. The table defends its rules

As `database-design`, "The table defends its rules": real foreign keys, a named `CHECK` for
every sure limit, no check on the clock, no `DEFAULT`, no foreign-key action, no `DELETE`
without proof, a refused write recorded and reported. In ECRS:

- **Check names** look like `items_price_range`, `items_name_length`, `items_plu_or_barcode`.
- **A time's range** is 0 to 99 999 999 999, which refuses milliseconds. The clocks that
  differ here are the till's, which may be corrected backwards, and the server's on a
  pulled row.
- **A refused write** is recorded by the `database` folder and reported to our server; the
  cashier sees a plain message. Where it is recorded is decided in an ADR, like any table.
- "Only one such row" rules: one line per article, one payment per type (ADR-0027).
- **Signed receipts and saved daily reports never change**: `BEFORE UPDATE` and
  `BEFORE DELETE` triggers abort, except for the columns and the cleanup path
  `doc/DATABASE.md` names.
- Master data is never physically deleted: `deleted_at`. A receipt carries its own copy of
  every name and price it printed.
- A receipt's lines, payments, taxes and buyer read the time from the receipt. A document
  that never changes has one time (for a receipt, the PFR's), no `created_at` beside it and
  no `updated_at`.
- A running id grows with time, so "newest first" is `ORDER BY id DESC`; no time column or
  index is added for the order alone.
- **A list by name is ordered by `name_key`** (the ADR-0035 key), never by `name`: SQLite
  puts Č, Ć, Š, Ž and Đ after Z. A table shown by name that has no such key yet gets one by
  section 2, like any helper column.
- **The delete paths decided so far**: the yearly cleanup (`doc/DATABASE.md`), an article's
  rows in `item_categories`, the state of local-only work. The proof of any `DELETE` is an
  ADR or `doc/DATABASE.md` sentence, and nothing is deleted from the till unless
  `synced_at` is set (section 8).

## 6. Prefer insert, so the history can be read back

As `database-design`, with the ceiling of `doc/DATABASE.md` (keep the update when the
inserts would add more than about 20 % to the table or more than 10 MB at the ceiling).
The aim here: from the database alone we can tell what was done on the till and in which
order; a sync never meets a half-changed row. (That a signed receipt never changes is a
different rule, in section 5.)

- **New rows in ECRS**: a receipt, a refund (a new receipt, never a changed one), a payment,
  a cashier logging in and out, a day closed, a PFR request and its answer, a rate the PFR
  sent.
- **Values whose history matters**: a price, a tax rate, a licence state.
- The question to the developer:
  "`UPDATE <table> SET <column>` could be an insert into `<new or existing table>`: it keeps
  the history and costs `<bytes>` per change, `<total>` at the ceiling of `doc/DATABASE.md`.
  The update costs nothing more. I'd take `<insert | update>` because `<reason>`."
  Nobody is asked twice about the same update.
- **Updates that stay, by rule:** a receipt completed with the PFR's answer (its number,
  time and signature); `synced_at` and `outbox.acked_at` (the server's confirmation);
  `deleted_at`; the fields of master data a person edits (an article's name, a client's
  address) when no rule asks for their history; the state of local-only work (an open cart,
  the print queue); a running counter in a one-row table.

## 7. Indexes: one per listed query

As `database-design`, "Indexes". In ECRS:

- How often a query runs is hot, rare or not known, as the `ecrs-database-review` skill
  defines them.
- The price of an index is its bytes per row, the total at the ceiling of `doc/DATABASE.md`,
  and the writes added per receipt or per saved row.
- A synced table that can hold more than 1000 rows has the partial index on its unsynced
  rows: `CREATE INDEX … ON t(id) WHERE synced_at IS NULL`. A small one (units, categories,
  tax labels) has none: it is read whole (ADR-0006, amendment 2026-12-30).
- The questions: "`<index>` for `<query>`: `<bytes>` per row. Confirm?" when sure; "I'd add /
  leave out `<index>` because `<reason>`; it costs `<price>`. Is `<query>` often enough?"
  when not.

The same holds for every other choice the rules leave open (a column's range, a table split
off, what stays on the till): a proposal with its reason, then the question.

## 8. Sync: a row is synced when the server confirmed it

**Synced** means: the row was sent and our server answered that it stored it. Sent alone is
not synced.

- Every table that goes to the server has `synced_at` (`INTEGER`, time, nullable).
  `NULL` = the server doesn't have this version of the row.
- **A change:** in one transaction, write the row, set `synced_at = NULL`, write the `outbox`
  row.
- **The server's confirmation:** in one transaction, set `outbox.acked_at`, and set the
  record's `synced_at` **only if no later unconfirmed `outbox` row exists for that record**.
  → A row changed again while the first send was on its way stays unsynced.
- **The till pulls first, then pushes** (ADR-0006, amendment 2026-12-30). A row that arrives
  by pull always overwrites the till's row and is stored with `synced_at` set; an unsent
  change of that row is dropped with its `outbox` row. No version column and no comparing
  of clocks: a table changed in place has `updated_at` and `synced_at`, nothing more.
- Lines, payments and taxes travel with their receipt: the flag is on the receipt only.
- **The sync register** (`doc/DATABASE.md`, "Sync register") lists every table: its owner,
  its direction, and the columns that stay on the till. A table or column missing from the
  register is not done.
- **A column may stay on the till** when the server has no use for it (the PFR's journal text
  and raw response). It is named in the register, and it is not in the message.
- **Every table that travels has its message**: one type in `sync-protocol`, which is what
  the `outbox` row carries. The message is the only truth about what travels.
- **The server's table** (PostgreSQL) is written from the message when the backend work
  starts, not before. From then on the till's table, the message and the server's table
  change together.
- Local-only tables (open carts, PFR requests, the print queue, sync state) have no flag.
- Nothing is deleted from the till unless `synced_at` is set.

## 9. Where the code lives: one `database` folder per project

The "one place talks to the database" of `database-design` is, in ECRS, one folder named
`database` in every project that has a database (ADR-0002, amendment 2026-12-30). In ESIR it
is `crates/esir/src/database/`; the L-PFR has its own for `fiscal.db`. How the Rust inside the
files is written: the `ecrs-rust` skill.

- **Nothing outside it holds SQL**, opens a connection, or knows a column's name or scale.
  The rest of the code calls named functions and gets Rust types.
- **One folder per table, named as the table**: `database/items/`, `database/receipts/`.
- **Every table has its own pair of files, named as the table** (ADR-0002, amendment
  2026-12-31): `<table>_row.rs` (the struct of one row, the only place its columns are
  turned into Rust types and back) and `<table>_queries.rs` (every statement on the table,
  each a named function).
- **A child table lives in its parent's folder, with its own pair**: lines, payments, taxes
  and the buyer of a receipt are in `receipts/` (`receipt_buyers_row.rs`,
  `receipt_buyers_queries.rs`); `item_categories` is in `items/`. They are written with the
  parent in one transaction and travel with it.
- **No `mod.rs`**: what a folder shows to the rest of the crate is in the file named as the
  folder, inside it (`database/items/items.rs`), which re-exports, so a call reads
  `database::items::find_by_plu(…)`.
- **What isn't a table is named by what it does**: `connection.rs`, `transaction.rs`,
  `error.rs`, `migrations.rs`.
- **A statement over several tables belongs to the table it starts from** (its `FROM`): the
  list of receipts with the buyer's name is in `receipts/`.
- **Migrations** are in `database/migrations/`, not per table: one migration may touch
  several.
- **The backend is the exception in name only**: Loco keeps its models and migrations where
  its own tools put them. All contact with its database is still only there.

The statement rules are `database-design`, "Statements in the code" (columns always named,
bound parameters, no list without a limit, no statement per row). In ECRS:

- **One action, one transaction** covers the row, its child rows, `synced_at` and the
  `outbox` row. With `synchronous = FULL` every transaction waits for the disk, so two
  transactions for one action are twice the wait and can leave half an action behind.
- **One action, one database file.** An action never writes `esir.db` and `plus.db` (or
  any second file) together: in WAL mode a transaction over two files is not atomic when
  the power goes, and foreign keys and triggers don't cross files. What must be written
  together lives in one file.
- **A list** from a table that grows with receipts reads by pages; the screen asks for the
  next page.
- **A hot query has a plan test**: a test that runs its `EXPLAIN QUERY PLAN` and fails when
  it is no longer a `SEARCH` on an index. (Tests are written only when the developer asks.)
- **After every migration**, `PRAGMA integrity_check` and `PRAGMA foreign_key_check` must
  both come back clean, or the migration is rolled back.

## 10. Migrations

As `database-design`, "Migrations". In ECRS:

- **Two files per migration**, side by side in `database/migrations/`:
  `0001_catalog.up.sql` and `0001_catalog.down.sql`, both given to `rusqlite_migration` in
  `migrations.rs`. The number is the version, the name is what it adds.
- **Starting rows are in a migration too** (the cashier "Menadžer" of ADR-0023).
- **The down file is not how a till goes back a version.** There the previous version opens
  the newer database as it is, because migrations only add (ADR-0015, "The data stays
  readable by the previous version").
- Version in `PRAGMA user_version`.
- `connection.rs` sets `auto_vacuum = INCREMENTAL` and `journal_mode = WAL` on a new file,
  before the first migration, and `synchronous = FULL` and `foreign_keys = ON` at every
  opening. They can't be in a migration: a migration runs in a transaction, where SQLite
  doesn't change them.

## 11. Done when

For each table, show:

1. the `CREATE TABLE`, with one line per column saying what it means and the ADR that decided it;
2. the list of queries and the index that serves each (or "primary key");
3. the owner, its row in the sync register, and its message in `sync-protocol`;
4. the estimated bytes per row, and for tables that grow with receipts, per 1000 receipts;
5. for an alter: the dated ADR amendment that decides it, written before the migration.

Check:

1. `scripts/check_migrations.py` is clean (also run by `scripts/check.sh`; ADR-0040, amendment
   2027-01-01); show its output. It runs the migrations on an empty database and refuses: a
   missing or wrong rollback, a migration that drops or renames, a clock or random value, a
   table that isn't `STRICT`, a type other than `INTEGER` / `TEXT` / `BLOB`, a `DEFAULT`, a
   foreign-key action, a `CHECK` without its table's name, a column without a check, a time
   without its range, and a failed integrity check. A schema proposal in `doc/` is checked
   the same way: `scripts/check_migrations.py doc/schema/<file>.sql`.
2. By reading, what it can't tell: everything else under "Done when" in `database-design`,
   with "decision" read as "ADR" (the ADR next to each column, the index of each query, the
   sync register, the sizes).

If a check fails, fix the table, don't note it, and don't change the script to make it pass.

## Why numbers instead of text?

A UUID is 36 bytes as text and 16 as a blob, and it sits in every index and foreign key; a
running number is 1 to 4 bytes and is the row's own place in the table, with no extra index. A time
as ISO text is 24 bytes, as a number of seconds 4 (6 after 2038, by itself). A till holds up to 600 000 receipts and 3 million
lines on a weak device (`doc/DATABASE.md`), so these bytes decide the size.

## Why "confirmed", not "sent"?

A request can reach the server and its answer be lost, or never arrive at all. Only the
server's confirmation proves the row is stored. Because ids come from the till and the server
inserts each (till, id) once, sending the same row twice is harmless, so the till simply sends again
until it is confirmed.
