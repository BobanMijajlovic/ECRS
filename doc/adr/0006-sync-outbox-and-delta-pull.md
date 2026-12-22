# ADR-0006: Sync with transactional outbox and versioned delta pull

- Status: Accepted. Amended 2026-12-04 (a sync flag on every record; sync timing set per till)
- Date: 2026-11-29

## Context

POS data has clear owners. The server owns master data (items, prices, users, settings).
The device owns transactions (receipts, payments, shifts), which are immutable once the PFR
signs them. Real conflicts are therefore rare.

## Decision

Two well-known patterns, implemented in Rust (`sync-protocol`, `sync-client`, `backend/sync`):

- **Push (device → server): transactional outbox.**
  - Each business change writes an `outbox` row in the same SQLite transaction.
  - The client sends batches in `seq` order to `POST /api/v1/sync/push`.
  - The server inserts idempotently (`ON CONFLICT (id) DO NOTHING`) and returns the acked IDs.
  - IDs are UUIDv7, generated on the device.
- **Pull (server → device): delta sync with a version cursor.**
  - Every master-data change is written to a Postgres `change_log` with an increasing version.
  - The client calls `GET /api/v1/sync/pull?since=<version>` and applies each page in one transaction.
  - `change_log` writes are serialized with `pg_advisory_xact_lock`, so versions commit in
    order and no change is skipped.
- **Bootstrap:** a new device downloads a snapshot, then pulls from the snapshot version.
- **Triggers:**
  - app start
  - every 30–60 s
  - right after each receipt (push)
  - when the connection comes back
  - an SSE "poke" from the server when master data changes
- **Rules:**
  - Server wins for master data.
  - The server never rejects a fiscalized receipt; it flags anomalies for the back office.
  - Stock is computed on the server from receipts, never synced as a number.

### Amendment 2026-12-04: every record knows whether it was sent

- The device must send everything it hasn't sent yet, and be able to show it. So every
  table that goes to the server has a `synced_at` column: empty means not sent yet.
  - The device's own data: `receipts` (its lines, payments and taxes go with it),
    `cashier_sessions`, `audit_log`.
  - Server-owned data that can also be changed on the device: items, barcodes, categories,
    units, cashiers, customers, settings, devices, PFR endpoints.
- `synced_at` is set in the same transaction as `outbox.acked_at`, when the server confirms.
  A record changed again is cleared to empty, and a new outbox row is written.
- The `outbox` stays the queue: it keeps the order, deletes, and several changes to one
  record. `synced_at` is what the UI, reports and cleanup read: "N receipts not sent",
  and the journal deletes only receipts with `synced_at` set.
- Everything else is set up on the server (back office) and comes to the device by pull;
  records that arrive by pull are stored with `synced_at` set.
- Tables that never leave the device have no flag: open carts, PFR requests, the print
  queue, the local change log, sync state.
- The schema: https://claude.ai/artifact/UdfBovNXgRNvBCQSzWtXVA

### Amendment 2026-12-04: when a till syncs, set per till

The server holds the central database. Each till sends everything it has as soon as it can,
so the manager sees every till live, and asks the server for news on a schedule set in the
till's settings. This replaces the fixed "every 30–60 s" above.

- **Push, right after each event:** a receipt, a cashier's login, logout or takeover, an item or customer entered on the till.
- **Pull, "anything new for me?":** `GET /api/v1/sync/pull?since=<version>` on a timer. The
  setting **Provera novih podataka** is per till: 1, 2, 5 or 15 minutes, default 2. The SSE
  poke still brings a change at once while the connection is open.
- **Metered connection (GSM):** the setting **Mobilni internet** switches the till to saving
  data. It then pushes and pulls only a few times a day (setting, default 4); no SSE. The back office shows that till's last sync time instead of live data.
- **Always, in both modes:** at app start and with the **Sinhronizuj sada**
  button.
- The back office shows, per till, the last push, the last pull and how many records are
  not sent yet.

## Consequences

- Simple, testable, and under our control (about 1,000–1,500 lines of Rust).
- The server and the client share the protocol types.
- Data that many devices edit (e.g. shared customers) would need an extra rule
  (last-write-wins by `updated_at`) or a new ADR. For Klijenti, edited on the tills and on the
  web, it is last-write-wins by the record's `updated_at` (user's decision, 2026-12-12,
  ADR-0021 "Klijenti").
- This sync is separate from fiscal reporting: the L-PFR sends audit data to SUF itself.

## Alternatives considered

- **PowerSync**: closest match (Postgres ↔ SQLite), but adds a service, and Rust SDK support needs checking.
- **CouchDB replication or CRDTs**: built for multi-master editing, which we don't need.
- **ElectricSQL**: covers the read path only.
- **Realm / Atlas Device Sync**: discontinued.
