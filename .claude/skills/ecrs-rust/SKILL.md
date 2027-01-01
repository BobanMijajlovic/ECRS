---
name: ecrs-rust
description: Use when writing, changing or reviewing any Rust in ECRS (a .rs file, a Cargo.toml, a new crate, module or dependency) - the ESIR core, the L-PFR, the shared crates, the backend - and first of all the code in a `database` folder (a row struct, a query function, a transaction, a migration runner). Holds what ECRS decided on top of the general `rust` skill - which crate a piece of code belongs to, the fixed list of libraries, errors without `anyhow`, files named by what they hold, how a row and a query are written, the types that cross to the UI and to the server - and must be read together with `rust`.
---

# ECRS Rust rules

Every piece of Rust sits in the crate an ADR names for it, uses only the libraries of
ADR-0040, and is in a file whose name says what it holds. What the code does is decided in
the ADRs; this skill is only how it is written.

**Read the general `rust` skill with this one**, and the topic guide of the area you work in.
Its rules apply here in full. This file holds only what ECRS decided on top of them, and
where the two differ this file wins (section 2).

**The backend is outside sections 2 to 6**: it keeps the layout and the libraries Loco
brings (ADR-0009); ADR-0040 lists only the ESIR core and the L-PFR. Of this skill, the
shared crates it links (`pos-domain`, `sync-protocol`) and section 7 hold for it.

Code that reads or writes a database also
needs `ecrs-database`, which decides the tables and the `database` folder; this skill decides
the Rust inside its files.

## 1. Before writing

1. **Find the crate.** Read the crate tables of ADR-0002 (with its amendments) and put the
   code where its responsibility is named. No crate fits → stop and ask with a proposal; a
   new crate is an amendment to ADR-0002, written before the crate.
2. **Check the libraries.** Every `use` of an outside crate is in ADR-0040. Not there → stop
   and ask with a proposal: "`<crate>` for `<need>`; it builds for Windows, Linux and both
   Android targets without a system library: `<yes/no>`. Without it: `<what we write
   ourselves>`. Add?" The answer is an amendment to ADR-0040, written before the dependency.
3. **Database code:** load `ecrs-database`, then section 6 here.
4. **A type the UI or the server will see:** section 7.
5. Write the code by the `rust` skill.
6. Run `scripts/check.sh` and finish section 8 before reporting it as done.

Tests are written only when the developer asks (`CLAUDE.md`).

## 2. Where `rust` and ECRS differ

| `rust` says | In ECRS | Decided in |
|---|---|---|
| Applications use `anyhow` and `.context()` | No `anyhow` in the ESIR core, the L-PFR or a shared crate. Every crate, also a binary, has `thiserror` enums; what the `rust` skill says of a library's errors holds for all our code | ADR-0040 |
| Stay single-crate until you can name the boundary | The boundaries are named. Don't merge crates, don't split one without section 1, step 1 | ADR-0002 |
| A Cargo feature for an optional capability | `bundled-sqlcipher` on `rusqlite` is on in the ESIR core and off in the L-PFR. Any other feature of ours is asked first | ADR-0040 |
| Tests with every change | Only when the developer asks | `CLAUDE.md` |

## 3. What a crate may hold

**Pure rules**: `pos-domain` has no IO: no file, no socket, no database, no clock read, no
`tokio`. Detected by a `use` of `rusqlite`, `reqwest`, `tokio`, `std::fs`, `std::net` or
`SystemTime::now` in it. → Pass the value in as an argument, or move the code to the crate
that owns the IO.

**One place rounds**: money is rounded half-up to 2 decimals in one function in `pos-domain`
(ADR-0012). Detected by `round`, `round_dp` or a division of money anywhere else. → Call
that function.

**One place talks to the database**: only `crates/esir/src/database/` (in the L-PFR, its own
`database` folder) may `use rusqlite`. Detected by `rusqlite` or a string of SQL outside it.
→ Add a named function in the table's `_queries.rs` and call it.

**The contract only grows**: a type in `esir-api` gets new fields and variants, never a
removed or renamed one (ADR-0020). Detected by a diff that deletes or renames a `pub` field,
a variant or a message there. → Add the new one beside the old.

## 4. A file says what it holds

- **No `mod.rs`.** A folder's module is the file named as the folder, inside it:
  `items/items.rs`, declared by the parent with `#[path = "items/items.rs"] mod items;`
  (ADR-0002, amendment 2027-01-01). That file only declares the modules inside and re-exports what the rest of
  the crate may call; it holds no logic.
- **In a `database` folder** every file carries its table's name: `<table>_row.rs`,
  `<table>_queries.rs` (ADR-0002, amendment 2026-12-31; the folder in full:
  `ecrs-database`, "Where the code lives").
- **Elsewhere**, a file is named by the one thing it holds, in the words of the ADR that
  decided it. Two files with the same name in one crate, or `utils.rs`, `helpers.rs`,
  `common.rs`, `types.rs`: → name each by what it holds, or move its parts to the files that
  use them.
- **Callers don't see file names.** The re-export makes the path `database::items::insert`,
  never `database::items::items_queries::insert`. Inside `items/`, the modules are private
  (`mod items_queries;`), their functions `pub(crate)`.

## 5. Fixed strings are constants

Decided by the user, 2027-01-01; the same rule as for the UI (`ecrs-ui-code`, section 1).

**Fixed string**: a string the program sends, receives, compares or looks something up by,
which a person never reads: a command or event name, an error code, a value of a fixed
list, the name of a file, a pipe, a service, a key-store entry, a setting's key. Detected by
a quoted string with such a value in the middle of the code. → Give it a name in one place,
use the name; "find usages" on the name then shows everywhere it is used.

| The string is | Its one place | Used as |
|---|---|---|
| A name on the wire to the UI (command, event, error code) | `esir-api`: the `serde` name on the enum's variant | the variant (`Command::CashierCreate`), never the string |
| A name on the wire to the server or the PFR | `sync-protocol`, `pfr-protocol`, the same way | the variant or the field |
| One of a fixed list (a role, a payment type, a receipt type) | an enum, by the `rust` skill, rule 7 | the variant; compared with `match`, never with `==` on text |
| Anything else (`esir.db`, the pipe's name, the service's name, a setting's key) | a `const` in the crate's `src/constants/` folder | the constant |

- **`src/constants/`** holds one file per area, named as the area in the singular
  (`database.rs`, `service.rs`, `license.rs`), and nothing but `pub(crate) const`. No
  `common.rs` of leftovers: a single string still goes to its area's file.
- **A string is never matched on**: `match name { "cashier.create" => … }` is a missing enum.
  → Parse it into the enum at the edge (section 7), match on the enum.

**Not a fixed string** (these stay where they are):

| What | Where it is |
|---|---|
| SQL, with its table and column names | the table's `_queries.rs` and `_row.rs`, and only there (section 6) |
| An error's text in `#[error("…")]`, a log message | beside the variant or the log call |
| A text the cashier reads | not in Rust at all: the UI has the message for each error code (ADR-0026) |

## 6. Code in the `database` folder

```
crates/esir/src/
  database/
    database.rs               opens the folder; the only way in for the rest of the crate
    connection.rs             opens the file, the key, the PRAGMAs
    transaction.rs            one action, one transaction
    error.rs                  the folder's error enum
    migrations.rs             runs migrations/
    items/
      items.rs                what items/ shows
      items_row.rs
      items_queries.rs
      item_categories_row.rs
      item_categories_queries.rs
```

### `<table>_row.rs`

1. **One struct, one row**: the fields are the table's columns, in the table's order, with
   the Rust types of `ecrs-database`, section 4 (`bool`, an enum, the smallest integer, `i64`
   for money, quantity and time, `String`).
2. **The only place a column becomes a Rust type and back**: one function reads the struct
   from a `rusqlite::Row`, one gives its values to bind. A column's name or its scale
   (× 100, × 1000, seconds) appears in no other file but the table's `_queries.rs`.
3. **A choice from a list is an enum** with the numbers the column's `CHECK` allows; a
   number outside it is an error when read, never a default variant.
4. **A column's limit is in the type** (`ecrs-database`, section 2, point 7): a value that
   the `CHECK` would refuse can't be built, so the refusal comes as our error with the
   field's name, before the statement runs.
5. **`rust_decimal` appears here and nowhere else in the folder**: the row holds the whole
   number the column holds; the turning to and from `Decimal` is a pair of functions beside
   the struct.

### `<table>_queries.rs`

1. **One statement, one named function**, named by what it answers (`find_by_plu`,
   `list_page_by_name`, `insert`, `mark_synced`), not by its SQL.
2. **The connection comes in as the first argument**; a function never opens one and never
   begins or commits. A function that writes takes the transaction, so it can't be called
   outside one.
3. **The SQL is a constant string with named columns and bound parameters**
   (`database-design`, "Statements in the code"): no `SELECT *`, no `format!` into SQL.
4. **It returns the row struct**, `Option` of it for "one or none", a `Vec` for a page; a
   list takes its limit, except of a small table read whole (cashiers, units).
5. **No `rusqlite` type leaves the folder**: not `Row`, not `Connection`, not
   `rusqlite::Error`. The error becomes a variant of the folder's enum that names the table
   and the action; a refused constraint is its own variant, carrying the check's name.

### An action over several tables

One function per action, in the file of the table the action starts from (a receipt with
its lines, payments, taxes, `synced_at` and the `outbox` row: `receipts.rs`). It takes the
transaction once and calls the `_queries.rs` functions of every table it writes
(`ecrs-database`, "One action, one transaction").

## 7. Types that cross a boundary

| Boundary | The type lives in | Rule |
|---|---|---|
| Core ↔ UI | `esir-api`, with `#[typeshare]` | Written once in Rust; the TypeScript and Kotlin types are generated, never written by hand (ADR-0040) |
| Till ↔ server | `sync-protocol` | One message per table that travels; it carries exactly the travelling columns (`doc/DATABASE.md`, sync register) |
| Core ↔ PFR | `pfr-protocol` | Only the `/api/v3` types, with the PFR's own field names |
| Code ↔ table | `<table>_row.rs` | Section 6 |

**A boundary type is not the model**: a row struct, a message and an `esir-api` type are
three types even when their fields match today. Detected by a row struct with `Serialize` or
`#[typeshare]`, or an `esir-api` type passed to a `_queries.rs` function. → Convert at the
edge with `From` / `TryFrom`, in the crate that owns the edge.

## 8. Done when

1. **`scripts/check.sh` is clean**; show its last lines with the report. It runs every rule
   of this skill that has one right answer (ADR-0040, amendment 2027-01-01): `cargo fmt
   --check`, `cargo clippy --workspace --all-targets -- -D warnings`, `cargo-deny`, the
   libraries against ADR-0040, our rules in `lint/rust/`, the file names of section 4, and
   last, only when all of that is clean, `cargo build --workspace --all-targets`. It changes
   no source file.
2. **By reading**, because no tool can tell:
   - the code is in the crate ADR-0002 names for it;
   - no fixed string outside its place (section 5): `grep -rnE '=> *"|== *"|"[a-z]+\.[a-z_.]+"'
     crates --include=*.rs`, without `constants/`, `esir-api` and the `_queries.rs` files:
     nothing, or each hit is a row of the "Not a fixed string" table;
   - no column name or scale outside the table's two files;
   - a file's name says the one thing it holds.

A check that fails is fixed, not noted, and never silenced: no `#[allow(...)]`, no
`// ast-grep-ignore`, no rule or lint removed to make the code pass. A rule that is wrong →
stop and ask with a proposal. A check that can't run (no workspace yet, a tool missing) is
reported as not run, with the reason.

**The lints are the workspace's.** The root `Cargo.toml` holds the block below, and every
crate's `Cargo.toml` has `[lints]` with `workspace = true`; `scripts/check.sh` refuses a
crate without it.

```toml
[workspace.lints.rust]
unsafe_op_in_unsafe_fn = "deny"

[workspace.lints.clippy]
mod_module_files = "deny"            # section 4: no mod.rs
unwrap_used = "deny"                 # `rust`: expect() with the reason, or an error
float_arithmetic = "deny"            # ADR-0012: money and quantity are whole numbers
dbg_macro = "deny"
todo = "deny"
unimplemented = "deny"
print_stdout = "deny"                # ADR-0040: the log is `tracing`
print_stderr = "deny"
undocumented_unsafe_blocks = "deny"  # `rust`, unsafe.md
missing_safety_doc = "deny"
```

**A new rule with one right answer gets its check** with the rule: a file in `lint/rust/`
(one rule per file, the skill's section in its `note`), or a lint in the block above. A rule
in `lint/rust/` comes with a sample that breaks it, in `lint/self-test/crates/`;
`scripts/check_selftest.sh` must then say that the rule caught it.

## Why no `anyhow`?

The ESIR core and the L-PFR are certified and change rarely, so every dependency is one
more thing to defend. And an error here always has a reader who must tell one from another:
the UI shows the cashier a plain message per error code (ADR-0026), which a string can't
give.

## Why the table's name in every file?

A review of what the till does to `items` is then the reading of the files that start with
`items`. With `row.rs` and `queries.rs` in every folder the open files can't be told apart,
and a child table in its parent's folder can't be seen at all.

## Why three types for the same fields?

A column changes with a migration, a message with the server, an `esir-api` type never
(it only grows). One shared type would tie the three clocks together, and a renamed column
would break the UI.

## Why a tool instead of a reviewer?

A reviewer reads some of the files and is sure of most of what it read; a tool reads all of
them and gives the same answer every time. So every rule that can be a check is one, and the
reviewers' reading is kept for what needs judgement.

## Why a name instead of the string?

A string typed where it is used can't be found: the compiler doesn't know that two equal
strings mean the same thing, and a typing mistake in one of them compiles. A variant or a
constant has one definition, every use of it is listed by the editor, and a rename is one
change.
