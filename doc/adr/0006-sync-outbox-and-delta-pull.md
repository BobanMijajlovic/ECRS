# ADR-0006: Sync with transactional outbox and versioned delta pull

- Status: Accepted. Amended 2026-12-04 (a sync flag on every record; sync timing set per till), 2026-12-29 (ids are numbers, not UUIDs; a replacement till takes over the number and pulls its data), 2026-12-30 (the till pulls before it pushes; the server's row always wins; the index on unsynced rows only on tables over 1000 rows; a pulled row that breaks a rule of the till's data is refused and reported)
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

## Amendment 2026-12-29: ids are numbers, not UUIDv7

"IDs are UUIDv7, generated on the device" no longer holds. Why: a UUID is 16 bytes in every
row, foreign key and index, and a till keeps up to 3 million receipt lines on a weak device
(`doc/DATABASE.md`).

- **What only the till makes** (receipts, their lines, payments and taxes, cashier sessions,
  daily reports, the audit log): a running number on the till. The server's key is the pair
  (till, number), and it inserts each pair once (`ON CONFLICT (till_id, id) DO NOTHING`).
- **What is made in more than one place** (articles, categories, units, customers, cashiers):
  `id = origin × 2^32 + running number at that origin`, one 64-bit number, the same on the
  till and on the server. Origin 0 is the web; origin N is a till.
- **The till number** is given by the server when the license is activated, with no step for
  the serviser. A replacement installation takes over the number of the till it replaces
  (next amendment).
- The ids are internal: never shown, never printed.
- The rules for tables: the `ecrs-database` skill.

## Amendment 2026-12-29: a replacement till

A till that is reset, or whose device died, is installed again and goes on as the same till
(user, 2026-12-29). Why: the user must still find, refund and copy the receipts issued before,
and a new till number would leave them behind on the server.

- **Same number.** At activation the server sees that the license already has a till and
  gives the new installation that till's number. No step and no choice for the serviser
  (only one till per license for now; with more tills the choice is made then).
- **The old installation stops.** The takeover changes the license token, so the old device,
  if it still runs, can't renew and can't sync (ADR-0018).
- **Counting goes on.** With the number the server sends the last id it holds for every
  table the till fills, also for the shared tables at this origin. The till continues from
  there, so a larger id is still a newer row.
- **What it pulls, in this order:**
  1. the basics, the usual full pull: settings, cashiers, units, categories, articles, clients;
  2. the last ids; from here the till can sell;
  3. the documents of the last 30 days (guide §7.4.2 П16);
  4. in the background, the rest of what a till keeps: the current and the previous year
     (`doc/DATABASE.md` §4).
- **Pulled documents are data.** The PFR's text never went to the server
  (`doc/DATABASE.md` §6), so a pulled receipt can be found, refunded and copied, but its
  original text and QR exist only at PURS. The rows arrive already marked as synced.
- **Asking for what is missing.** A search that finds nothing on the till asks the server
  when there is a connection: by the counter, the full ПФР number, or the client. This also
  covers a document older than the till keeps and one the background pull hasn't reached yet.
- **The gap.** A receipt the old till issued but never sent is not on the server and can't
  be pulled. Its id is used again by the new installation; nothing collides, because the
  server never saw it. The receipt itself stays valid at PURS, where the PFR sent it.

## Amendment 2026-12-30: the till pulls first, then pushes

How "server wins for master data" is decided, with no clock compared and no version kept on
the row (user, 2026-12-30). A row that is changed in place and travels has only `updated_at`
and `synced_at`.

1. **Every sync starts with the pull.** The till asks for everything since its version
   cursor before it sends anything.
2. **A row from the server always overwrites the till's row,** also when the till holds its
   own change of that row that it has not sent yet. That change is dropped: its `outbox` row
   is removed and the row is stored with `synced_at` set.
3. **Then the till pushes** what is still not sent.

- Why: a till that was offline gets the newer state first, so its older change of the same
  row never reaches the server. The till's clock, which may be wrong, decides nothing.
- **Accepted:** a change made on the server in the few seconds between the pull and the
  push loses to the till's change, which is then the later of the two anyway.
- This holds for every shared table: articles, categories, units, clients, cashiers,
  settings. It replaces "the later change wins by `updated_at`" for clients (ADR-0021, 2026-12-12).
- Receipts and the other rows only the till makes are not part of this: they only go up,
  and only "has it arrived" is tracked.
- Not decided here: what the cashier is told when their unsent change was dropped.

## Amendment 2026-12-30: the index on unsynced rows, only where it helps

- **A table that goes to the server and can hold more than 1000 rows** (articles, clients,
  receipts) **has an index on its rows with `synced_at` empty**, so "what is not sent yet"
  is found without reading the table (user, 2026-12-30).
- **A small table** (units, categories, tax labels: a few rows) **has no such index**: it is
  read whole faster than an index would be used, and the index would only take space and
  one more write per change.
- Whether a row is synced is still read from `synced_at` alone, in every table.

## Amendment 2026-12-30: a pulled row obeys the same rules as a typed one

- **The pull behaves like the entry form and the import** (user, 2026-12-30). On the till a
  new article can't be saved with a code or a barcode another article has; the form says so
  and the import refuses the row (ADR-0035). A row that comes from the server is held to
  the same rules.
- **A row from the server that would break such a rule is refused**, not stored: an article
  whose PLU or barcode a different article on the till already has. The till's own article
  stays as it is.
- **This holds for every rule the till's database keeps**, not only for the code and the
  barcode (user, 2026-12-30): every unique rule, every `CHECK` and every trigger. An article
  from the server that points to a deleted unit, or the delete of a unit an article on the
  till still uses, is refused and reported in the same way.
- **"The server's row always wins" (amendment above) still holds for the same row**: the
  server's version of an article overwrites the till's version of that same article. What
  is refused is a different row that collides with one the till has.
- **Every refused row is reported, on the web**: which article the till did not take and
  which article of the till it collides with, as the import reports its refused rows. The
  user changes one of the two, and the article then arrives.
- A refused row does not stop the rest of the pull.
- This replaces, for the till, the merge of ADR-0013 (amendment 2026-12-04): the till keeps
  no `merged_into` and merges nothing.
- Still to settle with the sync design: how the till remembers a refused row so that it is
  asked for again, and what the server does with the till's own colliding article when it
  is pushed.
