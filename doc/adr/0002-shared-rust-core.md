# ADR-0002: All business logic in a shared Rust core

- Status: Accepted. Partly superseded by ADR-0020: the UI reaches the core over a local
  channel (`esir-api` messages), not in-process. Amended 2026-12-29 (the crate list).
  Amended 2026-12-30 (all contact with a database in one `database` folder per project).
  Amended 2026-12-31 (a file in the `database` folder carries its table's name).
  Amended 2027-01-01 (one crate `esir` with `channel`, `core` and `database`).
- Date: 2026-11-29

## Context

The POS runs on Windows, Linux and Android and must behave identically on all of them:
the same cart totals, the same fiscal flow, the same sync. Duplicating this logic per
platform would let the platforms drift apart, and fiscal or money bugs are costly.

## Decision

All logic lives in one Rust workspace that every client links:

| Crate | Responsibility |
|---|---|
| `pos-domain` | Pure rules: cart, totals, receipt types, validation (no IO) |
| `pos-store` | SQLite + SQLCipher, migrations, repositories, transactions |
| `pfr-protocol` | Only the `/api/v3` request and response types: the contract with any PFR (ADR-0015) |
| `lpfr-mgmt-protocol` | Our `/mgmt/v1` types: version, update, pairing with our L-PFR (ADR-0015) |
| `pfr-client` | L-PFR / V-PFR API, RequestId recovery |
| `sync-protocol` | Push/pull types, shared with the backend |
| `sync-client` | Outbox push, delta pull, scheduling, backoff |
| `escpos` | Receipt bytes, QR code |
| `pos-core` | The public API: commands, queries, events |
| `pos-ffi` | UniFFI bindings for Kotlin |

The UIs only render view models returned by `pos-core` and send commands. They contain
no SQL and no business rules. The same crates are compiled per target (Windows, Linux,
Android `arm64-v8a` / `armeabi-v7a`).

## Consequences

- A fix in the core fixes every platform at once.
- All important logic is tested with `cargo test`, without a device.
- `pos-domain` and `sync-protocol` are shared with the backend, so the protocol cannot drift.
- Low memory use and no GC pauses on weak devices.
- Costs: slower compiles, a Rust learning curve, and a one-time cross-compilation setup
  (`cargo-ndk`, UniFFI in Gradle).

## Alternatives considered

- **Kotlin Multiplatform**: one language for core and UI, but no reuse of the Rust backend crates.
- **TypeScript everywhere**: fastest to develop, but a WebView on mobile and the highest memory use.
- **.NET + Avalonia**: mature and easy to hire for, but a new stack for the team.

## Amendment 2026-12-29: the crate list after ADR-0020

- **`pos-ffi` is dropped.** The UI doesn't link the core, so the core has no UniFFI bindings.
  UniFFI stays only where ADR-0020 puts it: the ESIR Plus library inside the Android app.
- **Three crates are added** for the local channel (ADR-0020):

  | Crate | Responsibility |
  |---|---|
  | `esir-api` | The messages between the UI and the core: commands, queries, events |
  | `esir-client` | The UI's side of the connection |
  | `local-ipc` | The channel itself: named pipe on Windows, Unix socket on Linux, Binder on Android |

- `lpfr-mgmt-protocol` has no pairing since ADR-0015's amendment of 2026-12-17.
- The libraries are listed in ADR-0040.

## Amendment 2026-12-30: one `database` folder per project

All contact with a database is in one folder named `database`, in every project that has a
database (user, 2026-12-30). In ESIR that is `pos-store/src/database/`; the L-PFR has its
own for `fiscal.db`.

- Nothing outside the folder holds SQL, opens a connection, or knows a column's name or
  scale.
- Inside, one folder per table, named as the table, each with the same files (`row.rs`,
  `queries.rs`). A child table lives in its parent's folder; a statement over several
  tables belongs to the table it starts from; migrations are in `database/migrations/`.
- The backend keeps the layout Loco makes (models, migrations); the rule "only there" holds
  for it too.
- Why: a review can see every statement by reading one folder, and the turning of money,
  quantity and time into what a column stores happens in one place.
- The rules in full: the `ecrs-database` skill, "Where the code lives".

## Amendment 2026-12-31: a file in the `database` folder carries its table's name

Replaces the file names of the amendment of 2026-12-30 (`row.rs`, `queries.rs`); the rest of
that amendment stands (user, 2026-12-31).

- **Every table has its own pair of files, named as the table**: `<table>_row.rs` and
  `<table>_queries.rs`. A child table has its own pair too, in its parent's folder:
  `items/items_row.rs`, `items/items_queries.rs`, `items/item_categories_row.rs`,
  `items/item_categories_queries.rs`.
- **No `mod.rs`.** What a table's folder shows to the rest of the crate is in the file named
  as the folder, beside it: `database/items.rs` for `database/items/`. The folder itself is
  opened by `pos-store/src/database.rs`.
- **The rest of the code doesn't see the file names**: `items.rs` re-exports, so a call reads
  `database::items::find_by_plu(…)`.
- What isn't a table is named by what it does: `connection.rs`, `transaction.rs`, `error.rs`,
  `migrations.rs` with the folder `migrations/`.
- Why: the name of a file alone says which table it talks to. With the same two names in
  every folder, the open files can't be told apart, and a child table couldn't be seen in
  its parent's folder at all.
- The rules in full: the `ecrs-database` skill, "Where the code lives", and the `ecrs-rust`
  skill.

## Amendment 2027-01-01: one crate `esir`, with `channel`, `core` and `database`

`pos-store` and `pos-core` are not separate crates. They are folders of one crate, the ESIR
core itself (user, 2026-12-31 and 2027-01-01):

```
crates/esir/src/
  channel/    the local channel: reads a message, calls core, answers, sends events
  core/       the functions, one folder per prefix of `esir-api` (`core/cashier/`)
  database/   all contact with the database, one folder per table (`database/cashiers/`)
```

- **Calls go only downwards**: `channel` → `core` → `database`. `core` knows no JSON and no
  connection to the UI; `database` knows no command and no user.
- Where an older text says `pos-store`, read `crates/esir/src/database/`; where it says
  `pos-core`, read `crates/esir/src/core/`.
- **A folder's module file is inside the folder**, named as the folder:
  `database/cashiers/cashiers.rs`, `core/cashier/cashier.rs`. The parent declares it with
  `#[path = "cashiers/cashiers.rs"] mod cashiers;`. This replaces "beside it" in the amendment
  of 2026-12-31; there is still no `mod.rs`.
- The crates that others share stay crates: `pos-domain`, `sync-protocol`, `esir-api`,
  `pfr-protocol` and the rest of the list.
- "The ESIR core" in the ADRs is still the whole certified service, not the folder `core/`.
