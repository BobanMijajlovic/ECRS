# ADR-0020: Five parts: L-PFR, L-PFR Monitor, ESIR core, UI, ESIR Plus

- Status: Accepted 2026-12-24. Amended 2026-12-21 (the ESIR is sold alone too, decision 31; activation
  with a key, ADR-0018), 2026-12-22 (price change for every cashier, A5;
  the printer is checked before signing, and a receipt that can't be printed isn't issued),
  2026-12-23 (after paper-out the same print may be continued),
  2026-12-29 (Android: two APKs; the UI technology is decided),
  2027-01-01 (`cashier.*` instead of `users.*`)
- Date: 2026-11-30
- Refines: ADR-0015 (ESIR and L-PFR as separate products), ADR-0019 (ESIR Plus)
- Partly supersedes: ADR-0002 (how the UI reaches the core), ADR-0003 (UIs as separate apps)

## Context

- Two parts must be certified by PURS: the **L-PFR** and the **ESIR**. Every change to them
  means a new certification (guide §7.9), so they must change rarely. A certification takes
  weeks (application, documentation, sample receipts, technical review, then a decision
  within 15 days), so it should happen rarely, with several changes at once.
- Everything around them must be able to change at any time: the screens, the support app
  for the L-PFR, and extra functions we sell.
- We must be able to sell parts on their own:
  - only the L-PFR, to customers with a third-party ESIR
  - only the ESIR, with the V-PFR or a third-party L-PFR
  - everything together
- **The ESIR has no UI.** It runs in the background, the same way the L-PFR does. In our
  documents it is called the **ESIR core**.
- **The UIs are different on desktop and on mobile, but they offer the same (or similar)
  functionality.** They only tell the ESIR core what to do.

## Decision

- **Five parts, each with its own version:**

  | # | Part | Certified | License | Changes | Runs as |
  |---|---|---|---|---|---|
  | 1 | **L-PFR** | yes | its own (ADR-0018) | only after certification | background service: its own APK, MSI or `.deb` |
  | 2 | **L-PFR Monitor** | no | **free**, works only with our L-PFR | any time | its own app (Windows, Linux). On Android, inside the L-PFR app |
  | 3 | **ESIR core** (Rust, no UI) | yes | its own, or one package license with the L-PFR (ADR-0018) | only after certification | background service: its own APK, MSI or `.deb` |
  | 4 | **UI** (desktop: Tauri + React, mobile: Kotlin + Compose) | part of the approved ESIR; re-approved only when a release changes a fiscal function or the receipt | **included in the ESIR license** | any time; each release judged (below) | the **ESIR app** |
  | 5 | **ESIR Plus** (Rust library): every extra function | no | its own, one plan that gives its sub-name, e.g. ESIR Plus - Biznis (ADR-0018) | any time | **inside the ESIR app**, next to the UI (ADR-0019) |

- **So there are two apps for the ESIR,** plus the L-PFR, which is separate anyway:
  - the **ESIR** (certified, background service): the ESIR core
  - the **ESIR app** (a separate app, re-approved only when needed): the UI with the ESIR Plus
    library inside

  ```
   ┌───────────── ESIR app (separate app) ──────────────┐   ┌─────────────────────┐
   │ 4. UI: Kotlin (Android) or React/Tauri (desktop)   │   │ 2. L-PFR Monitor    │
   │       │ UniFFI (Android) / Tauri commands (desktop)│   └──────────┬──────────┘
   │ 5. ESIR Plus (Rust library)                        │              │
   │ esir-client (Rust): the connection to the ESIR     │              │
   └───────────────────────┬────────────────────────────┘              │
                           │ local channel: esir-api                   │
                           ▼                                           ▼
   ┌────────────────────────────────────────────────────┐   ┌─────────────────────┐
   │ 3. ESIR core (background, certified)               ├──►│ 1. L-PFR            │
   │ owns esir.db and plus.db                           │   │ (background,        │
   └───────────────────────┬────────────────────────────┘   │ certified)          │
                           │ /api/v3 (official)             └─────────────────────┘
                           └──► our L-PFR, the V-PFR, or a third-party L-PFR

   Between apps on one device: the OS local channel (named pipe, Unix socket, Binder).
  ```

- **What can be sold:**
  - L-PFR + Monitor
  - ESIR core + UI
  - ESIR core + UI + ESIR Plus
  - all of it
- **The ESIR core works with any PFR:** our L-PFR, the V-PFR, or a third-party L-PFR. It
  follows the PURS requirements through the official `/api/v3` only (ADR-0011, ADR-0015).
- **L-PFR Monitor** is free and changes freely.
  - It works only with our L-PFR: it shows status and errors, does the first communication
    (activation and pairing), and handles update acceptance (ADR-0015).
  - It decides nothing fiscal. The L-PFR enforces every rule itself.

### The UI decides nothing

- **All required behavior is in the certified ESIR core:**
  - checks, receipt types and payments
  - the journal and tax rates
  - roles, permissions, and its own license state
- **The UI only shows things and sends commands.**
- **The ESIR core holds all the state:** the cart, the session, the cashier, the payments.
  The ESIR app can crash, restart or be replaced, and nothing is lost.
- **The "ESIR number" on every receipt shows the certified ESIR core's version,** never the
  UI's.
- **The UI stays a separate app, whatever PURS answers.** Every release has its own version.
- **For PURS, the UI is part of the approved ESIR.** The guide defines the ESIR as the
  element the taxpayer enters sales data into and the receipt comes from (§1.1), and the user
  manual we send shows the UI.
- **Re-approval is needed only for a change to functionality or to the receipt** (§7.9), not
  for every release. So each UI release is judged:

  | The release changes | Re-approval |
  |---|---|
  | Layout, design, texts, speed, UI bug fixes, ESIR Plus screens | no |
  | How a required function works (the table below), a role rule, a receipt type or payment type | **yes**, labeled `fiscal-impact` |
  | Anything on the receipt | **yes**, and that is always the ESIR core anyway |

  - The label is set on the issue, and a release with a `fiscal-impact` change waits for the
    approval. The required-functions tests in CI are our proof that the rest changed nothing
    fiscal.
  - When unsure, we ask PURS before releasing (PURS-QUESTIONS.md, question 1).
- **The ESIR number on the receipt stays the ESIR core's version.** An ESIR app update never
  touches the ESIR core's files, so its approved build and sha256 stay the same.
- **The UI has its own version,** separate from the ESIR core's (e.g. ESIR core 1.3.0, UI
  4.2.0).
  - About shows both, and every support bundle carries both.
  - Our application to PURS names the ESIR core version and the UI version it was tested
    with. A `fiscal-impact` UI release is submitted with its new UI version and the same
    ESIR core version. Whether PURS then wants the ESIR number to change too is part of
    PURS-QUESTIONS.md, question 1.
- **Desktop and mobile UIs are different apps with the same functionality.**
  - Both use the same `esir-api` contract and cover the same list of functions.
  - The same scenario tests run through both.
  - Layout and controls may differ per screen size.
- **ESIR Plus's logic is written once, in Rust,** and both UIs use the same library: on
  Android through UniFFI, on desktop as a crate linked into the Tauri app.
  - ESIR Plus catches every error at its boundary and returns error codes, so it never
    crashes the app. If the app crashes anyway, the ESIR core keeps running, and the cart
    is still there after the restart.

### The UI also has everything the ESIR needs

- **The ESIR core has no screen, so the UI is the only way to use it.** Every function the
  law requires of an ESIR (FLOW.md §9), and every setup step, has a screen in the UI, on
  desktop and on mobile.
- **The ESIR core runs on its own,** as a background service, but it can't be activated,
  connected to a PFR or used without the UI.
- **The ESIR section of the UI**, always there, whatever the ESIR Plus plan:

  | Screen | What it does | `esir-api` |
  |---|---|---|
  | First start | Firma (PIB, name, address, till name) → PFR connection → Licenca: the partner's key, or the till asks for one (ADR-0018) | `license.activate`, `license.request`, `license.status` |
  | Settings → License | State, activated on, due date, last day to pay, refresh | `license.status`, `license.refresh` |
  | Settings → PFR connection | An L-PFR (ours or a third-party one), the V-PFR, or both with one as the default (ADR-0011): address, PIN, certificate and PAC | `pfr.configure`, `pfr.select`, `pfr.pin`, `pfr.status` |
  | Status and problems | The problems list of the ESIR core and the PFR, with what to do | `problems.list`, event `problems.changed` |
  | Tax rates | Shown on request, only from the PFR | `taxes.current` |
  | Sale and payment | Items by name or GTIN scan, quantity, every payment type, every receipt type, a reference number for refunds and copies | `cart.*`, `payment.*`, `receipt.issue` |
  | Journal | Receipts of the last 30 days, search, copy | `journal.search`, `receipt.copy` |
  | Settings → Products | Add, edit, price change, import and export | `data.upsert`, `catalog.import`, `catalog.export` |
  | Settings → Cashiers and roles | Login, PIN, permissions | `auth.login`, `users.*` |
  | Settings → Devices | Printer, scanner, scale, customer display | `devices.*` |
  | Settings → Devices → Print test page | One fixed test page: ruler, every letter, QR code (ADR-0008) | `devices.printer.test` |
  | Settings → ESIR updates | New ESIR core version, Install, Roll back to the previous version (no tonight/later, ADR-0015 amendment 2026-12-21) | `update.status`, `update.apply`, `update.rollback` |
  | Settings → About | Manufacturer, serial number, ESIR core version and hash, UI version | `about` |

- **By role.** The guide defines no roles, so these are ours. The ESIR core checks the role on
  every command, and the UI only hides what the user can't do:

  | Screen / function | Cashier | Manager | Support |
  |---|---|---|---|
  | Login (PIN or password) | ✓ | ✓ | ✓ (logged) |
  | Sale: items by name or GTIN scan, quantity | ✓ | ✓ | |
  | Price change during a sale (tap the line, ADR-0012) | ✓ (every cashier, user 2026-12-22) | ✓ | |
  | Payment, every payment type | ✓ | ✓ | |
  | Receipt types: sale, copy, proforma, training, advance | ✓ | ✓ | |
  | Refund (with the reference number) | ✓ (always, user 2026-12-14) | ✓ | |
  | Journal: last 30 days, search, copy | ✓ | ✓ | read only |
  | Tax rates on request | ✓ | ✓ | ✓ |
  | L-PFR card PIN after a restart | ✓ | ✓ | |
  | Status and problems | read | ✓ | ✓ |
  | About | ✓ | ✓ | ✓ |
  | Products: add, edit, prices, import, export | | ✓ | |
  | Cashiers, roles, and what each cashier may do | | ✓ | |
  | Payment restriction mode (no card, cheque or instant) | | ✓ | |
  | PFR connection and the default PFR | | ✓ | |
  | License: activate, refresh | | ✓ | |
  | Updates: accept and roll back the ESIR core and the L-PFR | | ✓ | |
  | Devices: printer, scanner, scale, display | | ✓ | |
  | Print test page | | ✓ | ✓ |
  | Support bundle, diagnostics | | ✓ | ✓ |

  - **The first user is a manager,** created on First start right after activation. There is
    never an ESIR without a manager.
  - **Price change is allowed to every cashier** (user, 2026-12-22, audit decision A5; until
    then it was off by default and per cashier): a tap on the receipt line, the price for that
    receipt only, the catalog unchanged (ADR-0012). **Refunds are always allowed** to every cashier, no permission and no manager PIN (user,
    2026-12-14; it was off by default).
  - **Support never sells and never changes data.** It works only after a manager allows it
    on the device, for a set time, and every support login goes to the audit log.
  - **The cashier on the receipt** is the logged-in cashier's name on the receipt (ADR-0023).
    Guide 16 П3 allows a name or an employee number and requires neither.
  - A command outside the user's role answers `NOT_MANAGER` or `NOT_ALLOWED`.

- **Two areas in the UI:** the cashier's work (Sale and payment, Journal, Tax rates, Status
  and problems) and **Settings**, with everything set up once or by a manager: license, PFR
  connection, products, cashiers, devices with the printer test, updates, About. What a
  user sees in Settings follows their role (below).
- **Before activation, the ESIR core accepts only setup commands:** `license.*`, `pfr.*`,
  `problems.list`, `about`, `update.*`. Everything else answers `LICENSE_MISSING`, and the
  UI opens the First start screen.
- **No separate support app for the ESIR,** unlike L-PFR Monitor. The ESIR section of the UI
  does that job. A third-party L-PFR has its own tools; ours has Monitor.
- **The ESIR section never depends on ESIR Plus.** It works with ESIR Plus unlicensed,
  stopped or failing.
- **A UI release must keep every screen in the table.** The required-functions scenario
  tests (Risks) run through both UIs, and CI blocks a release that fails them.
- **The UI version shown in our application to PURS** is written down, with screenshots, in
  the user manual we attach. A later UI release changes screens, not what the ESIR does,
  unless it is a `fiscal-impact` release (above).

### Two apps, talking over a local channel

- **The ESIR core runs in the background as a service:**
  - Windows: a Windows service
  - Linux: a systemd service
  - Android: its own APK with a foreground service, started on boot and exempt from battery
    optimization
- **The ESIR app connects to it.** The UI and ESIR Plus share one connection, through the
  `esir-client` crate.
- **The channel is the operating system's, never the network.** The ESIR core opens no port,
  and the OS decides who may connect:

  | Platform | Channel | Who may connect |
  |---|---|---|
  | Windows | named pipe `\\.\pipe\ecrs-esir` | users in the local group `ECRS Operators` |
  | Linux | Unix socket `/run/ecrs-esir/esir.sock` | the `ecrs` group (file permissions) |
  | Android | bound service (Binder / AIDL) | only apps signed with our key (`signature` permission) |

- **The same channel crate serves both products:** `local-ipc`, also used between L-PFR
  Monitor and the L-PFR. It is built and tested first there, in stage A of the L-PFR.

### Messages

- **Three kinds:**

  | Kind | Direction | Examples |
  |---|---|---|
  | Command | ESIR app → ESIR core | `cart.add_item`, `payment.add`, `receipt.issue`, `data.upsert`, `sql.execute` |
  | Query | ESIR app → ESIR core | `cart.get`, `taxes.current`, `data.query`, `sql.query`, `license.status`, `session.snapshot` |
  | Event | ESIR core → ESIR app | `cart.changed`, `receipt.issued`, `catalog.changed`, `taxes.changed`, `pfr.status_changed`, `problems.changed` |

- **One format:**

  ```json
  { "id": "c-1042", "type": "cart.add_item", "v": 1,
    "payload": { "barcode": "8600123456789", "quantity": 2 } }

  { "id": "c-1042", "ok": true, "result": { "cart": { … } } }
  { "id": "c-1042", "ok": false,
    "error": { "code": "ITEM_NOT_FOUND", "message": "…", "details": { … } } }

  { "seq": 118, "type": "cart.changed", "payload": { "cart": { … } } }
  ```

  - `id` links an answer to its request. For `receipt.issue`, the same `id` sent again
    returns the same receipt, so a receipt is never issued twice.
  - `seq` numbers events in order. An app that missed some asks again from that number.
  - Errors use the same format as everywhere else, plus the problems list (ADR-0015).
- **In code it is a normal call:** `esir-client` sends the request, waits for the answer
  with the same `id`, and hands events to subscribers. The UI keeps answers such as the tax
  rates in memory and updates them on events.
- **Framing:**
  - Windows and Linux: 4 bytes of length, then the UTF-8 JSON, in both directions over one
    connection. Events arrive on the same connection.
  - Android: the AIDL interface has two functions, `send(json): json` and
    `subscribe(callback)`.
- **The contract is defined once,** in the `esir-api` crate. The TypeScript types (desktop
  UI) and Kotlin types (mobile UI) are generated from it, and contract tests run in CI.
- **It is a fixed contract, because it belongs to the certified core:**
  - versioned (`esir-api/v1`), only growing: fields are added, never removed or renamed
  - with a capabilities list. The app uses only what the ESIR core supports, and hides the
    rest.
  - Anything new in it is a change to the certified core, so the contract is designed
    **broad from the start**. It gets the most design time in the ESIR.
- **Connections have roles:**
  - `register`: exactly one UI controls the register
  - `display`: other screens (for example a customer display) only read and receive events
  - roles of the logged-in user (cashier, manager, support) decide what each command may do
- **The ESIR app checks that the ESIR core is running, and starts it if not:**
  1. At start, and whenever the connection drops, it tries to connect.
  2. Not running: it starts it.
     - Windows: through the service manager. The ESIR core's service lets the
       `ECRS Operators` group start it.
     - Linux: through systemd. A polkit rule lets the `ecrs` group start it.
     - Android: binding to the service starts it (`BIND_AUTO_CREATE`).
  3. It retries 3 times (after about 1, 3 and 10 seconds), showing "ESIR is starting…".
  4. Still not running: `ESIR_NOT_RUNNING`, **blocking**, with a "Try again" button and a
     support bundle. Nothing fiscal works without the ESIR core.
  - After connecting, the app asks `session.snapshot`, then follows the events.
- **Large answers are paged**, and messages carry no images.

### All data goes through the ESIR core

- **The ESIR core owns every database file of the ESIR, and it is the only process that
  opens them:**

  | File | Holds | Who may change what |
  |---|---|---|
  | `esir.db` (SQLite + SQLCipher, ADR-0005) | fiscal and business data: catalog, tax rates, receipts and journal, payments, customers, cashiers, settings, sync state | only the ESIR core's own logic. Others through `data.upsert` / `data.delete`, which it checks. Receipts, the journal, payments and tax rates never |
  | `plus.db` | ESIR Plus's tables: stock, recipes, loyalty points, calculations, custom fields | ESIR Plus, through the SQL gateway (below) |

  The L-PFR has its own files (`fiscal.db` and its error log files, ADR-0015). The UI has none.
- **Enforced by the OS:**
  - Windows: the ESIR core runs under its own service account (`NT SERVICE\ecrs-esir`), and
    its files are readable only by that account.
  - Linux: the same, with its own user (`ecrs-esir`).
  - Android: the ESIR core is its own APK, so its files are in its own app sandbox.
  - So the ESIR app can't open either file, and the only way in is the local channel.
- **The ESIR core never depends on ESIR Plus.**
  - It works the same with ESIR Plus stopped, unlicensed or not installed.
  - If `plus.db` is damaged, the ESIR core detaches it and keeps working. ESIR Plus restores
    its data from our backend.
- **Every ESIR record has a stable ID (UUID)** that never changes, so ESIR Plus's tables can
  point to it.

#### General data access

| Operation | Does |
|---|---|
| `data.schema` | lists every entity, its fields and types, and which fields can be written |
| `data.get` | one record by UUID |
| `data.query` | records with a filter, sort, fields and paging, e.g. items of a category, receipts of a day |
| `data.export` | everything, or chosen entities, in pages or as one file in a folder the caller may read |
| `data.upsert` | create or change records, in batches (e.g. 5,000 items in one command) |
| `data.delete` | remove records |
| `changes.since` | every change after a `seq`, in order and paged |

- **Every ESIR table is available as an entity,** with all its fields. No filter and no
  `fields` means everything. But it is always an entity with a stable, versioned name, never
  the real table, so the certified core can still change its tables inside.
- **Writable:** item, barcode, category, unit, customer, cashier, setting, device, and the
  `metadata` field on items, customers, carts and receipts. **Read-only for everyone:**
  tax_rate, receipt, receipt_item, payment, the journal, because the law doesn't allow
  changing an issued receipt.
- **Never returned:** the V-PFR certificate and PAC, keys, license key data, pairing tokens.
- **A filter is a small language** (`eq`, `in`, `gte`/`lte`, `contains`), only on indexed
  fields. At most 500 records per page, and a query is stopped after 2 seconds.
- **What happens on `data.upsert`,** in this order:
  1. the role is checked (e.g. only a manager changes prices): `PERMISSION_DENIED`
  2. the data is checked as for manual entry: a price above 0 with 2 decimals, the unit in
     the name, a tax label the PFR reports, a barcode not used by another item
  3. it is written in one transaction, together with the change log (`seq`), the outbox for
     our backend, and the audit log (who, when, from what to what)
  4. the answer comes back with the new `version`, and `catalog.changed` goes to every app
- **Conflicts:** a change based on an old `version` is refused (`VERSION_CONFLICT`), and the
  app reloads the record.
- **An item already in an open cart keeps its price.** Only new additions use a new price.
- **Processes stay separate commands,** because they have steps the ESIR core enforces in
  order: `cart.add_item`, `payment.add`, `receipt.issue`.

#### The SQL gateway, for ESIR Plus

- **`plus.db` is a separate file,** attached by the ESIR core next to `esir.db` (SQLite
  `ATTACH`). Because it is a different file, writes to ESIR Plus's tables never lock
  `esir.db`, so a receipt never waits for ESIR Plus.
- **Three commands:**

  | Command | Allowed |
  |---|---|
  | `sql.query` | `SELECT` on ESIR Plus's tables, and on ESIR data through read-only views (`esir_v1.items`, `esir_v1.receipts`, …), with joins between them |
  | `sql.execute` | `INSERT`, `UPDATE`, `DELETE`, only on ESIR Plus's tables |
  | `sql.migrate` | `CREATE TABLE`, `ALTER TABLE`, `CREATE INDEX`, only in `plus.db`, with a version number |

- **SQLite's authorizer** (`sqlite3_set_authorizer`) checks every statement before it runs,
  and refuses:
  - any write to `esir.db`, and any `ALTER` or `DROP` outside `plus.db`
  - `ATTACH`, `DETACH`, `PRAGMA`, and loading extensions
  - reading the secrets
- **Limits:** a statement is stopped after 2 seconds (`sqlite3_progress_handler`), and results
  come in pages.
- **A separate connection and thread** for the gateway. Fiscal work has its own, and always
  goes first.
- **The views are a versioned contract** (`esir_v1`), the same as the entities. A new view or
  column comes with a certified release.
- **Every `sql.execute` and `sql.migrate` is logged:** who, when, what.
- **Changes to ESIR records still go through `data.upsert`,** never through SQL, because a
  raw `UPDATE` would skip the checks, the change log, the outbox, the events and the audit
  log, and could change a receipt.
- **The gateway and the authorizer are part of the certified ESIR core.** They are designed
  and tested very carefully once (including fuzzing of the authorizer). After that, every
  new ESIR Plus table and query works without certification.

#### How we change data

| Need | How |
|---|---|
| Business data (items, prices, customers, cashiers) | **The back office (web)** → our backend → sync → the ESIR core. The main way, for one store or all stores |
| The same, from the device | the UI or ESIR Plus → `data.upsert` / `data.delete` |
| Bulk changes | the required import file, or batch commands |
| Extra information on an ESIR record | `metadata`, through `data.upsert` |
| ESIR Plus's own rows | `sql.execute` on `plus.db` |
| A new or changed ESIR Plus table | `sql.migrate`, run by ESIR Plus at start after an update |
| A new or changed ESIR table | a **migration** inside a certified ESIR core release, run by the ESIR core at start |
| Support and repairs | **`admin.*` commands**, only for a support or manager role: integrity check, backup and restore, encrypted export, rebuilding indexes, resetting sync |
| Remote support | a support session from our back office, only after the customer agrees on the device, running the same `admin.*` commands. Every step is logged |
| Development and tests | test builds use a known test key or no encryption, so any SQLite tool can open the files. Release builds never do |
| Issued receipts and the journal | **never.** A mistake is corrected the legal way, with a refund or cancellation receipt |

- **How a migration works** (the ESIR core's, ESIR Plus's and the backend's):
  1. A migration file (e.g. `0012_add_stock_moves.sql`) ships with the new version.
  2. At start, the part sees the database is at an older version, takes a backup, and runs
     the migration in one transaction. If it fails, nothing changes.
  3. The database remembers its version.
  4. Only adding, never removing or renaming, so a previous version after a rollback can
     still read the database.
  5. A part refuses to start on a database newer than it knows.
  6. CI tests the upgrade from every version still in the field.

### Synchronization

- **Two paths to our backend, and every piece of data has one owner:**
  - **`esir.db` ↔ our backend:** the ESIR core's sync (ADR-0006: outbox push, versioned delta
    pull). It runs in the background service, always. Changes from other devices (e.g. a
    price entered in the back office) arrive this way and produce the same events.
  - **`plus.db` ↔ our backend:** ESIR Plus syncs its own tables itself, with the same sync
    crate and protocol, reading and writing through the SQL gateway. It runs while the ESIR
    app runs. Stock and points from other devices and stores reach every device this way.
- **Live events and catching up:**
  - ESIR Plus reacts to events (`receipt.issued`, `catalog.changed`, …).
  - It saves the last `seq` it processed in `plus.db`. After the app was closed or crashed,
    it catches up with `changes.since(seq)`. The ESIR core keeps the change log for 30 days.
  - Every change to an ESIR record is written to the change log in the same transaction as
    the change, so nothing changes without appearing there.
- **Offline,** everything keeps working locally, and both paths catch up later.
- **Conflicts** follow ADR-0006, for ESIR Plus's data too (a version per record).

### What ESIR Plus gets from the ESIR core

| Data | Example use | How |
|---|---|---|
| Tax rates (labels, rates, history, future `validFrom`) | prices with and without VAT, margins, reports per rate | `sql.query` on `esir_v1.tax_rates`, `taxes.changed`. The ESIR core gets them only from the PFR |
| Every receipt (items, quantities, prices, discounts, tax labels, payments, type) | stock, reports, loyalty, recipes | `receipt.issued`, `changes.since`, `sql.query` |
| Catalog (items, prices, barcodes, categories, units) | stock per item, calculations, price lists | `sql.query`, joins with its own tables |
| Customers, cashiers, store, device, company | loyalty, reports per cashier and store | `sql.query` |
| Selling state now (open cart, cashier on duty, session) | a loyalty screen, a customer display | `cart.get`, `session.snapshot`, `cart.changed` |
| PFR state (online, card, PIN, audit warnings) | warnings in ESIR Plus screens | `pfr.status_changed` |
| Fixed lists (receipt, transaction and payment types) | reading receipts correctly | part of `esir-api` |

- **ESIR Plus uses tax rates only for its own calculations.** It never calculates the tax on
  a receipt. The official tax comes only from the PFR, and ESIR Plus reads it from the
  receipt as issued (`taxItems`).
- It doesn't get the PFR's secrets, the PIN, the V-PFR certificate, the ESIR core's license,
  sync state or logs.

### What is sold

- **ESIR Plus gets every receipt the moment it is issued:**
  - the cashier issues it, the PFR signs it, and the ESIR core saves it and puts it into
    the change log in the same transaction
  - `receipt.issued` carries:
    - the receipt UUID, PFR number and time
    - the receipt type and transaction type
    - every item (item UUID, quantity, price, discount, tax label)
    - the payments, the cashier, the customer, and `metadata`
- **Our backend gets the same receipt** through the ESIR core's own sync, so the back office
  sees sales from every store.
- **Not every receipt is a sale.** ESIR Plus decides by the receipt type:

  | Receipt | Counts as | Stock |
  |---|---|---|
  | Normal sale (ПП) | sale | − |
  | Normal refund (ПР) | returned goods | + |
  | Cancellation (ПР with the seller's own PIB) | the sale didn't happen | + |
  | Advance (АП / АР) | money in advance, goods not yet delivered | no change until the final receipt |
  | Copy, proforma, training (КП, РП, ОП, …) | not a sale | no change |

- **Each receipt is counted once:** ESIR Plus processes it by its UUID, so the same event
  twice changes the stock once.

### `esir-api` is designed generic, not per feature

New ESIR Plus functions must fit without changing the certified ESIR core, so `esir-api`
offers general capabilities, not features:

- **Read everything:** `data.*`, `changes.since`, and `sql.query` with joins.
- **New data lives in ESIR Plus's tables:** stock, recipes, supplier prices, loyalty points,
  cost calculations, custom fields the customer defines.
- **Write through broad generic commands, certified once:**

  | Command group | Covers future functions like |
  |---|---|
  | `data.upsert` on the catalog: items, prices, barcodes, categories, units (required by law anyway) | price lists, happy hour, bulk price changes, supplier imports |
  | Cart: add, remove, quantity, discount per item and per receipt | loyalty discounts, promotions, bundles |
  | Customers: create, change, attach to a sale | loyalty, customer accounts |
  | **`metadata`:** a free JSON field on items, customers, carts and receipts. The ESIR core stores it and returns it, but never uses it for a fiscal decision | a loyalty card number on a sale, a table number, a delivery address, a supplier code |
  | `sql.execute`, `sql.migrate` on `plus.db` | every new ESIR Plus table and its data |
  | `print.non_fiscal`, and text below the end line of the receipt | kitchen slips, coupons, "you earned 120 points" |
  | `display.show` | messages on the register or the customer display |

- **Only new fiscal behavior changes the ESIR core:** a new receipt type, a new payment
  flow, a change PURS requires. That needs certification anyway, by law.

### How new tables are added

| What is needed | Where | Who changes it | Certification |
|---|---|---|---|
| A new table for a new function | `plus.db` | ESIR Plus, `sql.migrate` in an ESIR Plus release | no |
| A new field on an item, customer or receipt | `metadata` on the ESIR record | ESIR Plus, `data.upsert` | no |
| Fields the customer defines himself | ESIR Plus's custom-field tables | the customer, in an ESIR Plus screen | no, and no release |
| A new table that changes how receipts work | `esir.db` | a migration in an ESIR core release | yes |

- ESIR Plus's tables link to ESIR records by UUID, and `sql.query` joins them with the ESIR
  views.
- **`plus.db` tables are grouped by prefix:** `stock_*`, `loyalty_*`, `calc_*`, … per
  function, and `plus_*` for ESIR Plus's own state (last `seq`, plan, sync). A function
  outside the customer's plan keeps its tables and data, so a bigger plan brings everything
  back.

### Adding a new function

1. **Does it change a receipt, a payment, tax, the journal, or anything the law requires?**
   Then it is an ESIR core change, labelled `fiscal-impact`, and it goes through
   certification.
2. **Otherwise, can it be done with what `esir-api` already offers?** Then it is ESIR Plus
   plus UI screens, released at any time.
3. **Otherwise it needs a new generic, non-fiscal capability in `esir-api`** (a new event, a
   new generic command, a new view). It goes into the next certified ESIR core release,
   collected with other such needs. Until then, ESIR Plus works around it with what exists.

- **Steps:** an issue labelled `fiscal-impact` or `plus` (issue-first workflow), a check
  against `esir-api`, build and test (the ESIR app with the required-functions test, the
  ESIR core with `esir-tester` and the sandbox), release, then add the function to a plan in
  the back office.
- **Examples:**

  | New function | Where | Certification |
  |---|---|---|
  | Stock, recipes, cost calculations | ESIR Plus tables + UI | no |
  | Loyalty | ESIR Plus (cart discount + `metadata`) | no |
  | Kitchen slips, waiter tablet | ESIR Plus (`print.non_fiscal`, messages) | no |
  | New reports | ESIR Plus (`sql.query` with joins) | no |
  | A new screen layout | UI only | no |
  | A new receipt or payment type from PURS | ESIR core | yes |
  | A new generic command or view (e.g. split the cart) | ESIR core, next certified release | yes |

### Devices

- **The ESIR core drives the printers, the cash drawer and customer displays** (ADR-0008).
- **On Android, the ESIR's APK holds the Bluetooth and USB permissions**, and the thin
  Kotlin transport lives there.
  - It has one small screen, only for Android's device permissions (Bluetooth "Nearby
    devices"). With the MDM, permissions are granted in advance.
- **Printing: one print queue, owned by the ESIR core.** Every printer is driven only by the
  ESIR core, so two parts never write to a printer at the same time.
  - **The ESIR core prints fiscal receipts** exactly as the PFR returned them.
  - **ESIR Plus (and the UI) can put non-fiscal jobs into the same queue** with
    `print.non_fiscal`, printed separately from any receipt. Examples: a message to the
    customer, a coupon, a kitchen slip, a loyalty balance, a daily summary.
  - **Text below the end line of a receipt:** ESIR Plus can attach text to the next receipt
    (`receipt.footer`), and the ESIR core prints it after `КРАЈ ФИСКАЛНОГ РАЧУНА`, where the
    guide allows non-fiscal content.
  - **A job is a list of blocks, printed one after another,** never raw printer bytes. Jobs
    in the queue are printed one at a time, and a job is never interrupted by another.

    | Block | Prints | Options |
    |---|---|---|
    | `text` | a line or paragraph | `align`, `bold`, `size` (normal, double width, double height, both), `underline` |
    | `columns` | one row with columns (e.g. name left, amount right) | each column's text, width and alignment |
    | `separator` | a line across the paper | the character (`-`, `=`) |
    | `qr` | a QR code | content, size |
    | `barcode` | a barcode | type (EAN-13, Code128, …), content |
    | `image` | a picture from the device settings, e.g. the logo | image ID, alignment |
    | `feed` | empty lines | how many |
    | `cut` | cuts the paper, if the printer can | full or partial |

    ```json
    { "id": "c-880", "type": "print.non_fiscal", "v": 1,
      "payload": { "printer": "receipt",
        "blocks": [
          { "type": "image", "id": "logo", "align": "center" },
          { "type": "text", "text": "Hvala na kupovini!", "align": "center", "bold": true },
          { "type": "separator", "char": "-" },
          { "type": "columns", "cols": [ { "text": "Vaši poeni", "width": 70 },
                                         { "text": "120", "width": 30, "align": "right" } ] },
          { "type": "qr", "data": "https://primer.rs/loyalty/abc123", "size": 6 },
          { "type": "feed", "lines": 3 },
          { "type": "cut" } ] } }
    ```

  - **How the ESIR core prints a job:**
    1. It checks the whole job first (block types, sizes, no fiscal content). Only then does
       the job enter the queue.
    2. It turns each block into that printer's commands (`escpos`), for its paper width
       (58, 80 or 112 mm, or A4) and character set (Cyrillic and Latin).
    3. It prints the blocks in order.
  - `receipt.footer` uses the same blocks.
  - The same job prints correctly on any printer, and a printer can be replaced without
    changing ESIR Plus.
  - **Rules the ESIR core enforces:**
    - Fiscal receipts always go first, and a non-fiscal job is never printed in the middle of
      a receipt.
    - A non-fiscal job may not look like a receipt: the fiscal start and end lines, the
      word "ФИСКАЛНИ РАЧУН" and PFR verification URLs are refused (`PRINT_FISCAL_CONTENT`).
    - Limits on size (lines per job) and on how many jobs per minute.
    - `printer` chooses which printer: the receipt printer, a kitchen printer, or another one
      from the device settings.
  - **Job states** come back as events (`print.job_changed`): `queued`, `printing`, `done`,
    `failed` (e.g. out of paper, with the reason). A failed job can be retried or cancelled.
- **Scanners** (details in ADR-0008, "Scanners"):
  - Keyboard scanners and the camera are read by the UI. Scanners in COM mode, Bluetooth
    serial and built-in Android scanners are read by the ESIR core, which sends
    `scanner.scanned` to the UI with the `register` role.
  - The UI decides what a scan means on the current screen. The ESIR core finds the item
    (ADR-0013) and checks everything as usual.
  - `ITEM_NOT_FOUND` and `ITEM_AMBIGUOUS` are answers to the command, not problems in the
    list. A scanner that is chosen but not found is `SCANNER_NOT_FOUND` (warning) in the
    problems list, like a printer.
- **The ESIR core finds the printers, and the UI only shows what it found.** Everything below
  is the same on Windows and Linux; only how printers are found and reached differs (the two
  tables).
  - **The ESIR core reads every printer it can reach itself,** so every printer in the list
    really works for it:

    | Kind | How the ESIR core finds it | How it prints |
    |---|---|---|
    | Windows printer installed for all users | `EnumPrinters` (local), with its port and driver | the spooler in **RAW** mode (`OpenPrinter` → `WritePrinter`): the ESC/POS bytes pass through unchanged |
    | USB printer without a usable driver | SetupAPI, the USB printer devices | directly to the device (`usbprint`) |
    | Serial or Bluetooth printer | SetupAPI, the COM ports (Bluetooth pairing creates one) | the COM port |
    | Network printer | the port of a Windows printer (`IP_…`), or a search on the LAN on request | raw TCP, port 9100 |

  - **It answers `devices.printers.list`** with what it found, one entry per printer:

    ```json
    { "id": "c-310", "ok": true, "result": { "printers": [
      { "key": "spooler:EPSON TM-T20III", "name": "EPSON TM-T20III",
        "connection": { "type": "spooler", "name": "EPSON TM-T20III", "port": "USB001" },
        "status": "ready" },
      { "key": "tcp:192.168.1.50:9100", "name": "Network printer 192.168.1.50",
        "connection": { "type": "tcp", "host": "192.168.1.50", "port": 9100 },
        "status": "ready" } ] } }
    ```

  - **Choosing, in the Devices screen and on First start:**
    - **One printer found:** the ESIR core takes it, and the UI asks for a test print.
    - **More than one:** the UI shows the list, and the manager chooses one per role
      (`receipt`, `kitchen`, …) with `devices.printer.set { role, key }`.
    - **None:** the UI explains how to connect one and searches again. The ESIR starts, with
      `PRINTER_MISSING` in the problems list, but a receipt that must be printed isn't
      issued until a printer is set ("Check before signing" below).
    - Every choice ends with the test page (`devices.printer.test`, ADR-0008) and a status
      check, and the manager picks the paper width on it.
    - The ESIR core saves the choice, so it is made once, not on every start.
  - **The ESIR core checks the chosen printers on every start:**
    1. It opens each chosen printer and reads its status. Nothing is printed.
    2. Found and ready: nothing to show.
    3. Not found, or not ready: **the ESIR core only adds an error to its problems list**
       (table below). It doesn't stop and doesn't wait for anyone.
       - The UI gets the list like every other error (`problems.changed`) and shows it.
         What the UI offers with it ("Search again", "Choose another printer") is the UI's
         choice, and can change in any UI release.
    4. The ESIR keeps working, but a receipt that must be printed isn't issued until the
       printer is ready ("Check before signing" below).
  - **It keeps checking while it runs:**
    - before each receipt that must be printed is sent to the PFR ("Check before signing")
    - every minute while a printer has a problem, and the problem clears by itself when the
      printer is back (`problems.changed` again)
    - a printer that fails in the middle of a receipt: the job is `failed` with the reason,
      and the receipt is never printed again as the original.
  - **Check before signing** (user, 2026-12-22): when the receipt must be printed, the ESIR
    core asks the receipt printer for its status before it sends anything to the PFR.
    - **Not ready** (`PRINTER_MISSING`, `PRINTER_NOT_FOUND`, `PRINTER_NOT_READY`): the
      request is refused with that code. Nothing is signed and the cart stays. The UI shows
      the error, the cashier fixes the printer and tries again.
    - There is no "continue without printing".
    - A receipt that is only electronic (by e-mail, ADR-0021, or the `electronic` mode) skips
      the check.
    - A printer with no status (`none`) is checked only for its connection.
    - **Why:** a signed receipt can't be taken back, so a known printer problem is fixed
      first. The check can't catch a printer that fails later, during printing; that is the
      next point.
  - **When a signed receipt didn't print (no paper, jam, printer turned off or removed, power
    cut):** the sale is never entered again. What the UI offers depends on the fault (user,
    2026-12-23):

    | Fault | Offered at once |
    |---|---|
    | No paper | `NASTAVI ŠTAMPU` and `ŠTAMPAJ KOPIJU` |
    | Printer turned off, disconnected, power cut (its buffer is lost) | `ŠTAMPAJ KOPIJU` |

    - **NASTAVI ŠTAMPU** lets the printer finish the same job from its own buffer on the new
      roll. The ESIR core never sends lines, or the whole original, again: that would repeat
      lines or make a second original (Pravilnik 31/21 čl. 13 st. 3: one example). Some
      printers (Epson TM-T20) continue by themselves as soon as paper is loaded, before
      anyone taps.
    - Some printers lose lines at paper end. The cashier looks at the paper, and if lines are
      missing takes ŠTAMPAJ KOPIJU, at once or later in Dokumenti (ADR-0033).
    - **ŠTAMPAJ KOPIJU** first checks the printer, as in "Check before signing": not ready,
      the error stays and no copy is issued. Then the core cancels the old job and clears the
      printer's buffer, so the rest of the original isn't printed before the copy.
    - No rule found forbids or allows continuing a print
      (`answers/paper-out-during-print.md`, PURS question 48).
    - To test on real printers, cheap ones too: how many lines are lost at paper end, and
      whether clearing the buffer works, also through the Windows spooler and CUPS.
    - A predračun is not a receipt: ŠTAMPAJ PONOVO prints the same РП again (ADR-0032).
    - TaxCore's page *Issuing Copy Invoice in Case of Power Outage or Printer Spooler
      Failure* says giving the customer a copy is obligatory. It asks for a reprint option,
      manual or automatic, and says the copy must be processed by the E-SDC or V-SDC.
    - So "Print again" issues a **copy receipt (КП, or КР for a refund) through the PFR**,
      with the original's PFR number as the reference, and prints that.
      - **Manual, the default:** when the printer is ready again, the UI asks "Receipt 123
        wasn't printed. Print a copy?" and the cashier confirms. The customer has often left
        by then, and an unwanted copy would still be a receipt in the records.
      - Automatic (a setting, e.g. for a restaurant where the guest waits): the ESIR core
        issues and prints the copy as soon as the printer is ready again.
      - If the PFR isn't reachable either (a power cut), the copy waits until it is.
    - **Until then, the customer gets it electronically,** as the same page suggests: the QR
      code on the customer display (the verification URL with the exact receipt), e-mail, or
      a messaging app.
    - The journal marks the receipt `not printed` until the continued print finishes or its
      copy is printed.
  - **Printer errors in the problems list** (the same format as every error, ADR-0015):

    | Code | When | Details | Clears |
    |---|---|---|---|
    | `PRINTER_MISSING` | No printer is chosen for a role | `role` | when one is chosen |
    | `PRINTER_NOT_FOUND` | The chosen printer can't be opened (unplugged, off, new address) | `role`, `key` | by itself, when it is found again |
    | `PRINTER_NOT_READY` | Found, but no paper, cover open or offline | `role`, `key`, `reason` | by itself, when it is ready |
    | `PRINT_FAILED` | A job failed while printing | `role`, `jobId`, `reason` | when the job is printed again or cancelled |
    | `PRINTER_PAPER_LOW` | The paper-near-end sensor reports little paper left | `role`, `key` | by itself, when new paper is in |
    | `PRINTER_NO_STATUS` (info) | The printer can't report no paper, a jam or an open cover | `role`, `key` | when another printer is chosen |

    - Every printer error is a `warning` in the list, because the rest of the ESIR keeps
      working: the cart, the journal and receipts that are only electronic.
    - **What needs paper is refused** while the receipt printer doesn't work: issuing a
      receipt that must be printed ("Check before signing") and a print request
      (`receipt.print`, or "Print" on a receipt in the journal). The answer is
      `PRINTER_MISSING`, `PRINTER_NOT_FOUND` or `PRINTER_NOT_READY`, and nothing is queued.
  - **More printing rules:**
    - **A cash refund prints a refund copy for the buyer's signature** (guide §9.6:
      *"Копија Рефундације се издаје одмах после Промета Рефундације и остаје касиру као
      доказ да је повраћај новца извршен купцу"*).
      - After a refund (ПР or АР) **paid back in cash**, the ESIR core issues a refund copy
        (КР) through the PFR at once and prints it. Its text ends with the space for the
        buyer's signature and "ОВО НИЈЕ ФИСКАЛНИ РАЧУН".
      - The buyer signs, and the cashier keeps it.
      - Money returned to a card or an account: no refund copy.
    - **The print queue survives a restart.** Jobs are saved in `esir.db` before printing.
      After a restart of the ESIR core:

      | Job that didn't finish | After the restart |
      |---|---|
      | A fiscal receipt or copy | Never printed again by itself. Marked `not printed` in the journal, and "Print again" prints a copy (above) |
      | A kitchen or bar order | Printed again, marked "REPEATED" at the top, so the kitchen doesn't make it twice unknowingly |
      | A message to the customer, a coupon | Dropped, because the customer has left |
      | A label | Printed again |

    - **One drawing code for paper, screen and PDF:** `receipt.render { receiptId, format:
      "png" | "pdf", paper }`. The ESIR core draws the receipt the same way it prints it, for
      the receipt shown on screen (preview, journal) and for the PDF in an e-mail. The screen
      always matches the paper, and the UI never builds a receipt itself.
    - **The cash drawer:**
      - It opens by itself only for a cash payment or cash change, and for a cash refund.
      - Opening it without a sale ("Open drawer") is a permission, a manager's by default,
        and goes to the audit log.
      - A drawer that reports whether it is open: left open for more than a minute is a
        warning.
    - **The logo and the shop's own text:**
      - The guide allows them: *"Простор изнад и испод фискалног рачуна (изнад насловне
        линије ФИСКАЛНИ РАЧУН и испод насловне линије КРАЈ ФИСКАЛНОГ РАЧУНА) можете
        користити за додатно прилагођавање изгледа рачуна"* (§7.4.2, part 16). The space
        above the start line and below the end line may be used for our own layout.
      - The logo and a few header lines go **above** the start line. Advertising text, the
        loyalty balance and `receipt.footer` go **below** the end line. Nothing is ever put
        between the two lines.
      - The logo is uploaded once in Settings, scaled to each paper width, turned into black
        and white for thermal printers, and kept small for Bluetooth printers.
    - **A printer used by another program:** through the Windows spooler or CUPS, jobs wait
      their turn. A COM port or Bluetooth connection held by another program blocks ours,
      and the reason is "busy" in `PRINTER_NOT_FOUND`.
    - **A job that hangs** (the printer took the connection but never finishes) ends after
      30 seconds as `PRINT_FAILED`, so the queue never stops.
    - **One paper per receipt.** A customer who asks for another paper gets a copy (КП or
      КР) through the PFR, never a second print of the original. The only automatic second
      paper is the refund copy above.
  - **An ESIR without a printer is allowed, as a setting** (`devices.printing.set { mode }`):

    | Mode | Receipts | Printer errors |
    |---|---|---|
    | `printer` (default) | printed, and electronic on request | as above |
    | `electronic` | only electronic: e-mail, SMS, a link, or the QR code on the customer display | none, `PRINTER_MISSING` isn't shown |

    - Only a manager can choose `electronic`, and the UI warns first.
    - **The rule (verified 2026-12-05):** Uredba 32/21 čl. 5 says the ESIR's basic function
      is the printed receipt, and an electronic one is allowed "искључиво приликом промета
      на мало путем интернета". PURS's guide *Обавезе обвезника фискализације* (Jan 2025,
      p. 8) adds that a vending machine may also give it electronically. The 80/2026
      amendment changed only penalties. So `electronic` can be chosen only for premises of
      the type "даљинска трговина" (webshop) or "аутомат", and for testing; every other shop
      keeps `printer`. An electronic copy in a shop is extra, never instead of paper.
    - The ESIR always supports printing, whatever the mode, so the approval isn't affected.
  - **The UI never builds the list itself.**
    - A printer a user added only in their own account isn't visible to a service, so it isn't
      in the list.
    - The Devices screen says so: "Don't see your printer? Install it for all users."
  - **The chosen printer is found again after a change:**
    - USB: by vendor ID, product ID and serial number, not by the port
    - network: by hostname or MAC address as well as the IP
    - if it can't be found: `PRINTER_NOT_FOUND` in the problems list
  - **The ESIR core runs as its own service account** (`NT SERVICE\ecrs-esir`), so printing
    works the same before anyone logs in. We never replace the vendor's driver.
  - **The cash drawer** opens through the receipt printer with an ESC/POS command.
  - **Test page and lab test** (ADR-0008, "Test print"):
    - **Customers:** a manager has "Print test page" in Settings → Devices: one fixed page
      with the ruler, every letter and a QR code, and a switch "Print letters as image" if the
      letters look wrong. Nothing else to answer.
    - **Us:** a page to try different printers (A4, thermal 80, 56/58, 112 mm), and later the
      full lab test with scans and the report. Used when we test the software and the
      printer profiles. Customers never see it. Where it lives is decided in the UI design
      (`doc/PLANNING.md`).
    - Both use the same fixed ESIR core commands (`devices.printer.test`,
      `devices.scanner.capture`, `devices.drawer.open`, `devices.printer.set`).
  - **Printer types.** The receipt printer can be a thermal roll or A4:

    | Paper | Guide (13) | Text | QR code (40–50 mm, guide 16 П12) |
    |---|---|---|---|
    | Thermal 58 mm (rolls sold as 56, 57 or 58 mm; about 48 mm printed) | "up to 57 mm" | the smaller font, so a whole receipt line fits (about 42 characters) | 40 mm, the most the paper allows |
    | Thermal 80 mm | "57 to 80 mm" | normal font (about 48 characters) | 45 mm |
    | Thermal 112 mm | "other solution" | normal font, centered in a fixed width | 45 mm |
    | A4 | "A4" | a fixed-width font, centered on the page | 45 mm |

    - **The receipt's content and lines are always the same,** as the PFR returned them. Only
      the font, the margins and the QR size change with the paper.
    - Our application to PURS lists every width we support, with a sample receipt for each.
    - The paper width is part of the printer's settings, and the test print shows a whole
      receipt line and the QR code, so the manager sees that both fit.
  - **Finding the paper width.** A printer doesn't report its width, so the ESIR core
    suggests one, and the manager always confirms it:
    1. **The Windows driver's paper size,** when the maker's driver is installed (e.g. "Roll
       Paper 80 x 297 mm"). The most reliable source.
    2. **A table of known models,** found by the USB name or the IEEE 1284 Device ID
       (`MFG:EPSON;CMD:ESC/POS;MDL:TM-T20III;`), e.g. TM-T20 → 80 mm, XP-58 → 58 mm. The
       table is a signed data file that comes with updates, not code, so new models need no
       ESIR core release.
    3. **Otherwise, a ruler test print,** and the manager picks the last line that prints
       whole:

       ```
       |-- 56/58 mm --|
       |------- 80 mm -------|
       |------------ 112 mm ------------|
       ```

    - The manager confirms the width on the test print in every case, because some printers
      (e.g. TM-T88) can be switched between 58 and 80 mm. The confirmed width is what the
      ESIR core saves (`devices.printer.set { role, key, paper }`).
  - **What each printer can do** is stored after the test print, and the behavior follows
    from it:

    ```json
    { "role": "receipt", "key": "spooler:EPSON TM-T20III",
      "capabilities": { "paper": "80mm", "status": "two-way", "cut": true,
                        "drawer": true, "qr": true, "cyrillic": true } }
    ```

    - `status` is `two-way` (it reports no paper, jam, cover open), `job` (only whether the
      print job finished, through Windows) or `none`.
    - Printing the QR code is required for a receipt printer (guide 14). The ESIR core draws
      it as an image unless the profile, tested in our lab, says the printer's own QR is right.
  - **Printers that can't report status** (`none`), for example cheap Bluetooth printers:
    - The ESIR core still knows whether the printer is connected, so `PRINTER_NOT_FOUND`
      works. It can't know about no paper, a jam or an open cover, and it never guesses.
    - The sale screen keeps "Didn't print? Print a copy" for the last receipt until the next
      sale, and the journal has it on every receipt. It works as above: a copy through the
      PFR.
    - The problems list carries `PRINTER_NO_STATUS` (info), and the Devices screen says:
      "This printer can't report paper problems. Check the paper before each shift."
    - These printers aren't blocked for missing status. We publish a list of recommended printers that report
      status.
  - **A4 printers:**
    - The ESIR core creates the A4 page itself, so the content is always the core's.
    - **Office printers that understand a printer language** (PCL, PostScript, or PDF
      directly, most business laser printers): the ESIR core sends the page through the
      spooler in RAW mode or to port 9100, from the service. The status is `job` or
      `two-way`.
    - **Printers that only work through their Windows driver** (cheap "GDI" printers):
      Windows can't render pages from a service. The ESIR core makes a PDF, the UI prints that
      file in the user's session unchanged, and reports the result back. They need the UI
      running, and the Devices screen says so.
  - **Roles,** each with its own printer:

    | Role | Prints | When it fails |
    |---|---|---|
    | `receipt` | fiscal receipts, thermal or A4 | the electronic receipt, then a copy (КП/КР) through the PFR |
    | `invoice` | fiscal receipts on A4 when the buyer asks, e.g. a company with its PIB | the same as `receipt` |
    | `kitchen`, `bar` | orders, non-fiscal | the same job again, or on another printer. No PFR, no copy |
    | `label` | price labels, non-fiscal | the same job again |

    - Only a fiscal receipt ever becomes a copy through the PFR. A non-fiscal job is simply
      printed again. ESIR Plus jobs go to the printer of the role they name.
  - **On Linux:**

    | Kind | How the ESIR core finds it | How it prints |
    |---|---|---|
    | CUPS printer | the CUPS list of printers (system-wide, so the per-user problem of Windows doesn't exist) | a raw job to CUPS: the bytes pass through unchanged |
    | USB printer | `/dev/usb/lp*`, with its IEEE 1284 Device ID from `/sys/class/usbmisc/lp*/device/ieee1284_id` | directly to the device |
    | Serial or Bluetooth | `/dev/ttyUSB*`, `/dev/ttyACM*`, `/dev/rfcomm*` | the serial port |
    | Network printer | a CUPS printer's address, or a LAN search on request | raw TCP, port 9100 |

    - The ESIR core's service user is in the `lp` and `dialout` groups, and the `.deb` adds
      the udev rules for USB printers and scanners.
    - The paper width suggestion comes from the CUPS driver's page size, when the maker's
      driver is installed, then the profile table, then the ruler.
    - A4 is simpler than on Windows: CUPS renders a PDF from a service, so the ESIR core
      prints A4 itself and never needs the UI.
  - **On Android, three cases:**

    | Kind | How the ESIR core finds it | How it prints | Status | Paper width |
    |---|---|---|---|---|
    | **Built-in printer** (Sunmi, iMin, Telpo POS devices) | by the device model | the maker's SDK (ADR-0008) | yes, from the SDK | known per model (e.g. Sunmi V2 58 mm, T2 80 mm), the manager only confirms |
    | **Bluetooth printer** | Android's list of paired devices | a Bluetooth serial connection (Classic SPP) | depends on the model | the profile, then the ruler, then the manager |
    | **Network printer** (Ethernet or Wi-Fi, e.g. the kitchen printer, or an A4 printer that understands PCL or PDF) | an address the manager enters, or a search on the local network (port 9100, mDNS) | raw TCP, port 9100, directly from Rust | yes, two-way | the profile, then the ruler, then the manager |

    - **A Bluetooth printer works the same as on the PC:** usually a thermal 58 or 80 mm
      printer, ESC/POS over a Bluetooth serial connection, with the same profiles, text modes,
      status and errors. Only the transport differs: a COM port on Windows, `/dev/rfcomm*` on
      Linux, an RFCOMM socket on Android (the Kotlin byte pipe, ADR-0008). So one Bluetooth
      printer profile serves every platform.
    - **Bluetooth: things to know** (every platform):

      | What happens | What we do |
      |---|---|
      | The connection drops in the middle of a receipt, and the paper is half printed | Never resend the job by itself (two papers for one receipt). The job is `PRINT_FAILED`, and "Print again" prints a copy through the PFR |
      | The printer is Bluetooth LE only (many cheap mobile printers) | Not supported. The recommended list says "Bluetooth Classic (SPP)", and the error says why |
      | The printer goes to sleep after a few minutes | The core reconnects by itself, showing "Connecting to printer…" first. It asks for status only while a sale is open, to spare the printer's battery |
      | The printer's battery is low | Shown as a warning, if the printer reports it |
      | A receipt drawn as an image takes several seconds | Bluetooth printers get a profile with code pages, and a small logo. The test page shows the print time |
      | The printer takes only one connection | One Bluetooth printer per register. "Busy" is the reason in `PRINTER_NOT_FOUND` |
      | Several printers with the same name | The core uses the Bluetooth address, never the name. The list shows its end, and a sticker on the printer helps |
      | Range about 10 m, less through metal; Wi-Fi interference | The installation guide: the printer next to the register |
      | Android: Bluetooth turned off, the permission taken away, the battery saver | Its own reason in the problems list, with what to do. The UI can open Android's "turn on Bluetooth" dialog. The MDM prevents most of it |
      | Windows: an "outgoing" and an "incoming" COM port after pairing, and cheap dongles | The core finds the outgoing port by the Bluetooth address. The recommended list names the PC's built-in Bluetooth or a known dongle |
      | Connecting takes 1–3 seconds | The core keeps the connection open while it runs, and reconnects after a drop |
      | Cheap printers overflow their buffer | The core sends in small pieces with short pauses |

    - **Pairing** is done once in Android's Bluetooth settings. The UI guides the user there,
      and then the ESIR core sees the printer in the paired list.
    - **Permissions need a window:** from Android 12, "Nearby devices" must be allowed on a
      screen, not by a background service. The ESIR core's APK has one small permission
      screen, and the UI opens it when needed, because Android doesn't let a background app
      open windows. With the MDM, the permission is granted in advance.
    - **The ESIR core runs as a foreground service of type "connected device",** so Android
      doesn't stop it while it prints.
    - **A network printer works the same as on the PC** (TCP 9100, the same code). It needs
      no Bluetooth permission. Newer Android versions may ask for a local network permission;
      spike 1 checks it.
    - **A4 on Android only through a network printer** that understands PCL or PDF. Printers
      that work only through Android's print dialog aren't supported.
    - **Not supported on Android for now:** USB printers and Bluetooth LE printers. They can be added later without changing anything above the connection
      layer.
    - Spike 1 tests all three: a Sunmi device, and a common Bluetooth printer and a network
      printer on a normal tablet.

### Access to extra functions: the UI asks ESIR Plus

1. The UI asks ESIR Plus: `access.check("calculations")`.
2. The answer is `Allowed`, or `Denied { code: "PLUS_NO_LICENSE", message }`.
3. Allowed: the UI opens that part. Denied: it shows the message and nothing else.
4. Every action inside ESIR Plus checks again.
5. The ESIR core answers the same way about its own license: `LICENSE_EXPIRED`, with the
   message.

- ESIR Plus decides from its own license file, with its plan (ADR-0018, ADR-0019).
- **The certified ESIR core knows nothing about ESIR Plus's functions or plans.** The SQL
  gateway is generic, so a new function or plan never changes the ESIR core.

### One installation: L-PFR + ESIR + our UI

- **The ESIR is sold alone too** (with the V-PFR or a third-party L-PFR; decision 31,
  2026-12-21, ADR-0018), but the usual sale is the package, so one installation puts on
  everything at once:
  - the **L-PFR** (service), with **L-PFR Monitor** (its own screen, which the guide
    requires, 5 П14)
  - the **ESIR core** (service)
  - the **ESIR app**: our UI with ESIR Plus inside
- **They stay separate programs inside it,** each with its own package, version and hash, so
  each certified part can be checked and updated on its own.
- **One installer, three choices:**

  | Choice | Installs | For |
  |---|---|---|
  | **Register with L-PFR** (default) | L-PFR + Monitor + ESIR core + ESIR app | A shop with one register, or the first register of a shop |
  | **Register only** | ESIR core + ESIR app | Another register in a shop that already has our L-PFR |
  | **L-PFR only** | L-PFR + Monitor | A customer who buys only our L-PFR |

- **How it is packed:**
  - **Windows:** one `ECRS-Setup.exe` (a WiX Burn bundle) that runs the separate MSIs of the
    L-PFR, Monitor, the ESIR core and the ESIR app in one go.
  - **Linux:** one package `ecrs` that pulls in `ecrs-lpfr`, `ecrs-lpfr-monitor`,
    `ecrs-esir` and `ecrs-esir-app` from our apt repository. For a PC without internet, one
    archive with all the `.deb` files and an install script.
  - **Android:** the ESIR app APK carries the L-PFR APK and the ESIR core APK. On first
    start it installs them, with Android's install dialog once per APK. With the MDM, all
    three install silently in one step.
    - One APK for all would be the simplest install, but every UI update would then replace
      the package that holds both certified parts.
- **What the installation does, in order:**
  1. Checks the system: OS version, free space (packages + backup + 10 days of data), and
     a card reader (only a warning if missing; it can be added later).
  2. Installs the parts for the chosen option, and sets up the services, groups and
     permissions (ADR-0015 for the L-PFR, "Two apps, talking over a local channel" above).
  3. **Connects the ESIR core to the L-PFR on its own:** pairs them, pins the L-PFR's
     certificate and sets it as the default PFR. The customer never types an address.
     - "Register only" finds the shop's L-PFR on the LAN, and a manager confirms it with
       its pairing code.
  4. Starts the services, then opens the ESIR app on the **First start** screen.
  5. **First start: the PIB and one code activate both** the L-PFR and the ESIR (ADR-0018).
     The next steps are the card and its PIN, then the first receipt.
- **After installation, each part updates on its own** (ADR-0015 for the L-PFR, the sections
  below for the ESIR core and the ESIR app). The same installer is also the repair tool: it
  reinstalls a broken part without touching the others.
- **Uninstalling never deletes fiscal data.** It refuses while the L-PFR has audit packages
  not yet sent (`RELEASE_AUDIT_PENDING`), and it keeps `fiscal.db` and `esir.db` unless a
  manager removes them after the license is released.
- **ESIR Plus keeps its own version number,** and ships inside the ESIR app's releases.
- **ESIR Plus always contains all its functions,** for example all six. The license alone
  decides which of them work.
- **The builds can differ per platform:** a function that exists only on desktop is only in
  the desktop build.

### ESIR app updates, without touching the ESIR core

- **An ESIR app update (UI and ESIR Plus) never touches the ESIR core.** Most updates are this
  kind, as often as needed.
- **Only when there is a new certified ESIR core version, the two ship together:** the ESIR
  core with the app version made for it, as one update.
  - Example: ESIR core 1.3.0 with ESIR app 4.0.0.
  - It is installed together, after the manager accepts. The ESIR core installs first, when
    no receipt is open, then the app.
- **Each app version declares the ESIR core it needs:** `minEsirCore: 1.3.0`.
  - The update service (ADR-0016) offers each device only an app that fits its installed
    ESIR core. A store that hasn't accepted ESIR core 1.3.0 yet keeps getting app updates for
    1.2.x.
- **The app checks the ESIR core's version when it connects.** If it doesn't fit, it shows
  "Waiting for the ESIR update" and doesn't work half-way.
- CI tests each app with the ESIR core versions it declares, usually one or two.

### Versions in the field

- Every new Monitor version must work with every L-PFR version still in the field, and
  every ESIR app with the ESIR core versions it declares. CI tests exactly those
  combinations.
- An old certified version is retired from support once no customer runs it any more. The
  back office shows who does, with every part's version per device.
- Start with one or two ESIR Plus functions. The license rules are ready for more, but every
  function adds support and testing work.

### Spikes first, before building on this

1. **Android:** the ESIR core as a foreground service in its own APK, with the ESIR app
   binding to it.
   - Test on the target devices (a normal tablet, plus POS terminals such as Sunmi and
     Telpo), with the MDM.
   - Check: it survives a day of use, starts after boot, and comes back after a crash or an
     update. Measure memory, battery and start time.
2. **Windows:** the ESIR core as a Windows service, finding and printing to ESC/POS printers.
   - Common printers in Serbia, for example Epson TM-T20, Xprinter XP-80 and a Bixolon.
   - Check: `EnumPrinters` and spooler RAW from the service account, direct `usbprint`,
     Bluetooth through a COM port, TCP 9100, the cash drawer and paper-out status.
3. **UI technology:** the same sale screen built two ways, measured on the weakest target
   tablet and on a desktop:
   - one Kotlin UI for everything (Compose Multiplatform on Android, Windows and Linux)
   - one web UI for everything (React: Tauri on desktop, a thin WebView app on Android),
     whose files can be updated over the air as a signed bundle

   The result decides whether ADR-0003 (two native UIs) stays or is superseded. The ESIR
   core is the same in every case.

- **Fallback, only for Android, if spike 1 fails:**
  - The ESIR app and the ESIR core in one APK, but in two processes. The ESIR core runs in
    `android:process=":esir"` and talks over Binder with the same messages.
  - It keeps a separate ESIR process, its own version, and an unchanged native library with
    its hash. But the ESIR core's files are then in the same sandbox as the UI, so it is used
    only if the spike forces it.
  - Windows and Linux stay as they are.

### Risks

| Risk | Handling |
|---|---|
| **PURS counts the UI as part of the ESIR.** PURS approves the ESIR as the user sees it, and the user manual shows the UI. If a UI change counts as a functional change (§7.9), every UI release needs re-approval | Ask PURS before building, with a short description of the split ([PURS-QUESTIONS.md](../fiscalization-serbia/PURS-QUESTIONS.md)). Until they answer, a UI release never removes or changes a required function, and CI checks it |
| **Nothing to sell until both certified parts are approved.** The package needs our L-PFR, and the L-PFR's approval is the longer one | The ESIR is also sold alone, with the V-PFR or a third-party L-PFR (ADR-0011, ADR-0018), so it can be sold as soon as it is approved. Those customers may move to the package once the L-PFR is approved |
| **Anyone on the LAN can reach the L-PFR's `/api/v3`.** The guide requires plain HTTP, and only the PIN protects it | "Register with L-PFR" with no other registers: the L-PFR listens only on localhost. Several registers: it accepts only paired addresses, with a firewall rule from the installer. "Strict mode" stays an open question (ADR-0015) |
| **One PC carries the card, the unsent audit packages and the ESIR.** If it dies, the shop's every register stops | The V-PFR as the fallback (ADR-0011). While SUF is unreachable, every unsent audit package is copied to our backend and to a USB drive or folder (ADR-0015, Backup), and the PURS question about importing them on a new PC |
| **Android: three APKs and a card reader on the tablet.** Three install dialogs without the MDM, and a USB-C reader | The MDM recommended for customers. Spike 1. A tested list of readers and tablets |
| **Many combinations of L-PFR, ESIR and UI versions in the field** | The capabilities list, `minEsirCore`, CI against the supported combinations, and one support bundle with all three versions |
| **Two acceptances for the two certified parts' updates** | Shown as one "fiscal update" when both are waiting. Still installed one after the other, each with its own rollback |
| **Installation needs admin rights** (Windows services, Linux system packages) | Stated in the requirements. Our support or the MDM does the first install |
| **L-PFR state on two screens** (Monitor and the UI) could seem to disagree | Both read the same `/mgmt/v1/problems`, so they show the same codes |
| Android or the manufacturer kills the background service | Foreground service with a declared type, battery-optimization exemption, MDM. Spike 1. Fallback above |
| A new app meets an older ESIR core without the new command | The capabilities list, `minEsirCore`, and CI against the declared versions |
| Two screens change the same cart | Connection roles: only one `register` |
| The ESIR core crashes or restarts mid-sale | Automatic restart (service recovery, `Restart=always`, `START_STICKY`), `session.snapshot`, and the message `id` against double receipts |
| A bug in the SQL gateway lets ESIR Plus write fiscal data | The authorizer refuses every write outside `plus.db`. It is part of the certified core, with its own tests and fuzzing |
| A heavy ESIR Plus query slows the ESIR core | A separate connection and thread, a 2-second limit, paging. Fiscal work goes first |
| `plus.db` is damaged | The ESIR core detaches it and keeps working. ESIR Plus restores from our backend |
| Windows printers and Bluetooth from a service | The ESIR core finds the printers itself and lists only what it can reach; spooler RAW, direct USB, COM, TCP 9100. Spike 2 |
| Malware as an allowed user (Windows, Linux) | Accepted, like for the L-PFR: dedicated POS devices, kiosk mode. On Android only our signed apps can connect |
| Debugging two processes | Every message `id` is logged on both sides. One support bundle with both logs |
| Updates of different parts at different times | The app handles "ESIR restarting". An ESIR core update installs only when no receipt is open, after acceptance |
| The Rust, TypeScript and Kotlin types drifting apart | Generated from `esir-api`, plus contract tests |
| **An app release leaves out a required function** (e.g. the 30-day journal). The system would no longer meet the law, even with a certified ESIR core | A list of required functions (FLOW.md §9). Every app release, desktop and mobile, must pass it as automatic scenario tests, or CI blocks it |
| Desktop and mobile UIs drift apart | The same function list for both, a parity check in CI, one release plan |
| An inspection sees screens that differ from the certification | "About" shows the certified ESIR core version and its hash. Our documentation to PURS describes the split |
| Permissions decided in the UI | Cashier login, roles and permissions are in the ESIR core. The UI only forwards the PIN or login |
| Error texts in two UIs and languages | The UI translates by `code`, from one shared translation file. An unknown code shows its `message` |
| Testing needs both parts | `esir-tester` plays the app and tests the ESIR core alone. Apps are tested against an ESIR core in test mode |
| Linux differences (USB serial, udev, BlueZ) | Selected distributions only (Ubuntu LTS, Debian). The `.deb` sets up groups and udev rules |
| Sync in the background on Android (Doze) | The ESIR core's sync and license checks run in its foreground service, which Doze doesn't limit |

## Consequences

- The certified parts change rarely, and an app update never touches their files.
- Each part can be sold on its own, or together with others.
- An app crash never stops the ESIR core. Several screens can use one ESIR core.
- Every ESIR file has one owner, so no database is shared between processes.
- ESIR Plus gets full access to ESIR data (reading everything, joins, its own tables)
  without changing the certified core, at the price of a larger certified core: the general
  data access, the SQL gateway and the authorizer.
- The `esir-api` contract is decided early, and it is the hardest part to get right.
- On Android, up to three apps per device (L-PFR, ESIR core, ESIR app). The back office shows
  each one's version.

## Alternatives considered

- **The ESIR app and the ESIR core in one app:** one install and the fastest calls, but every
  app release would be a new build containing the certified core, and an app crash would
  stop the ESIR. Kept only as the Android fallback, and even then as two processes.
- **ESIR Plus as its own process:** a third process, a second local channel, and "is ESIR
  Plus running" checks, for little gain. It runs inside the ESIR app instead.
- **ESIR Plus with its own database and a copy of ESIR data:** no SQL gateway in the certified
  core, but a copy to keep correct, no direct joins, and a change stream just for ESIR Plus.
- **One shared database with a lock:** a lease would stop a crashed ESIR Plus from blocking
  forever, but receipts would wait for the lock, ESIR Plus could bypass the certified checks
  and change receipts, the certified core could no longer change its tables, and on Android
  two apps can't open one file.
- **ESIR Plus reading `esir.db` directly, read-only:** impossible across two APKs on Android,
  it needs the database key, and long reads make the WAL file grow.
- **Raw SQL writes to ESIR tables:** they would skip the checks, the change log, the outbox,
  the events and the audit log, and could change a receipt.
- **The UI as part of the certified ESIR:** every screen change would need certification.
  Rejected: all required behavior is in the ESIR core.
- **Localhost HTTP or WebSocket between the app and the ESIR core:** it opens a network port,
  and our code would have to decide who may connect. The OS channels do that instead.
- **License checks in the UI:** a changed or buggy UI could open what isn't paid for. The
  ESIR core and ESIR Plus decide instead.

## Amendment 2026-12-27: ЕСИР број and the product file (decided 2026-12-23, audit D-25)

- **`ЕСИР број` = `<ИБ from the product file>/<version of the core>`**, on every receipt kind.
- **The version is in the binary. The ИБ is not:** the ИБ of the ESIR, the first two parts of
  the L-PFR's MRC and the registration code of the SDC Analyzer are given when the application
  is opened on the portal, and a new version that changes a function or the look is a new
  application with a new ИБ (`fiscalization-serbia/answers/ib-mrc-codes-when-assigned.md`).
  They live in a **signed product file tied to that version**, shipped with the installation
  and through the update server (ADR-0016).
- **Without a valid product file the till does not issue** and the L-PFR does not sign.
- Open: PURS question 49, whether the technical team accepts a signed file in place of a
  built-in value.

## Amendment 2026-12-27: pointers to ADR-0039

- **First start** is the flow of ADR-0039: Firma → PFR veza → Licenca → training → test print
  → `ZAVRŠI`. Steps 3 and 5 of "One installation" (pairing, a pinned certificate, a pairing
  code) no longer hold; the ESIR is given the L-PFR's local address (ADR-0015).
- **The text below the receipt** (`receipt.footer`) is a setting of the ESIR core, not of ESIR
  Plus; what may be printed below `КРАЈ ФИСКАЛНОГ РАЧУНА` is listed in ADR-0039.
- **The payment restriction mode** is the switch `Ograničeni načini plaćanja` in Podešavanja →
  Račun (ADR-0039).

## Amendment 2026-12-29: Android packaging and the UI technology

- **Android has two APKs, not three:**
  - **The L-PFR is its own APK** with its own update (ADR-0015). This is final: it must be
    updated, and rolled back, on its own.
  - **The ESIR is one APK: the ESIR app and the ESIR core, in two processes.** The core runs
    in `android:process=":esir"` as a foreground service and talks over Binder with the same
    `esir-api` messages. This was the fallback of spike 1; it is now the first choice.
    - Why: phone makers (Xiaomi, Huawei and others) block one app from starting another
      app's service; inside one APK that can't happen. It is also one install dialog less.
    - The core keeps its own version and its native library with its hash (`ЕСИР број`
      doesn't change with a UI update).
    - Costs: the core's files are in the same sandbox as the UI, and a UI update replaces
      the package that carries the certified core. Approval is given per element, not per
      package (`fiscalization-serbia/answers/one-apk-esir-lpfr.md`), but PURS hasn't
      confirmed this case in writing.
  - "One installation" on Android: the ESIR APK carries the L-PFR APK and installs it on
    first start.
- **Windows and Linux stay as they are:** separate services and packages.
- **Spike 1 changes:** the ESIR core as a foreground service in the `:esir` process, on the
  weakest target device and on a Xiaomi tablet: SQLCipher, printing, the card reader through
  the L-PFR's APK, the screen off for an hour.
- **Spike 3 is not needed for the decision.** ADR-0003 stays: Tauri + React on Windows,
  Kotlin + Compose on Android (ADR-0040). What is left of it is a measurement: Tauri's memory
  and start time on a PC with 2–4 GB.
- **The diagram's "UniFFI (Android)"** holds only for the ESIR Plus library. The UI reaches
  the core over Binder (ADR-0002, amendment 2026-12-29).

## Amendment 2027-01-01: `cashier.*` instead of `users.*`

The commands, queries and events about cashiers start with `cashier.` (user, 2027-01-01), not
with `users.` as in the table of "The UI also has everything the ESIR needs". `auth.login`
stays.

- Why: the screen, the table and ADR-0023 all say cashier; one word is used everywhere.
  Nothing is built on `esir-api` yet, so no contract is broken.
