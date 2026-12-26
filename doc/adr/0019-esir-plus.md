# ADR-0019: ESIR Plus: one part for every extra function

- Status: Accepted 2026-12-24
- Date: 2026-11-30
- Related: ADR-0002 (shared Rust core), ADR-0006 (sync), ADR-0018 (licenses), ADR-0020 (five
  parts)

## Context

- **PURS approves the ESIR as a product with a version.**
  - The "ESIR number" on every receipt holds the approval ID and the software version.
  - A change to functionality or to the receipt needs to be reported and re-approved
    (guide §7.9). PURS checks that the model in use matches the approved one (§7.10).
- So the certified ESIR core has to stay unchanged for as long as possible.
- The business still needs extra functions, released whenever they are ready: calculations,
  easier article entry, reports, loyalty, a webshop link, a kitchen screen.
- What the law requires of an ESIR (FLOW.md §9) must always be in the certified ESIR core:
  receipts only through the PFR, every receipt type of the approval class, all payment
  types, the 30-day journal, a catalog the user can edit, import and export of products,
  barcode scanning, tax rates only from the PFR.

## Decision

- **Every extra function is in one part: ESIR Plus.**
  - **A Rust library with one version and one release,** e.g. ESIR Plus `2.4.1`. The same code
    on every platform, like the ESIR core.
  - **No re-approval for its releases:** it adds no fiscal function, and anything it does to a
    sale goes through the ESIR core's checks (ADR-0020).
  - **Its own license, with one plan** that gives it its sub-name, e.g. ESIR Plus - Biznis
    (below).
- **It runs inside the ESIR app, next to the UI** (ADR-0020):
  - Android: a native library (`libesir_plus.so`) in the ESIR app's APK, called from Kotlin
    through UniFFI
  - desktop: a crate linked into the Tauri app, called from React through Tauri commands
  - So the customer always sees one app, and there is no extra process to start or check.
- **Who talks to whom:**

  ```
   ┌──────── ESIR app ────────┐
   │ UI ──► ESIR Plus (Rust)  │
   │    esir-client           │
   └────────────┬─────────────┘
                │ local channel: esir-api
                ▼
   ESIR core (certified) ── owns esir.db and plus.db
                │
                └──► our backend (sync)
  ```

  - The UI talks to the ESIR core for everything fiscal, and to ESIR Plus for every extra
    function.
  - ESIR Plus talks to the ESIR core like any client, through `esir-api`, over the same
    connection as the UI (`esir-client`).
- **The certified ESIR core knows nothing about ESIR Plus's functions or plans.** Its data
  access and SQL gateway are generic, so a new function or plan never changes it.
- **ESIR Plus never touches fiscal data.**
  - It can't change the PFR's response, a receipt or the journal.
  - Anything it adds to a sale (for example a loyalty discount) goes through the ESIR core's
    commands, before the receipt is issued, and the core checks it as for manual entry.
  - It may print non-fiscal jobs and text below a receipt's end line, through the ESIR
    core's print queue (ADR-0020, "Devices").

### Its data, through the ESIR core

- **ESIR Plus has no database file of its own.** Its tables are in `plus.db`, which the ESIR
  core owns and opens (ADR-0020, "All data goes through the ESIR core").
- **What ESIR Plus does with data:**

  | Need | Command |
  |---|---|
  | Read ESIR data and its own, with joins | `sql.query` (ESIR data through the `esir_v1` views) |
  | Write its own rows (stock moves, points, …) | `sql.execute` on `plus.db` |
  | Create or change its own tables | `sql.migrate`, at start after an update |
  | Change an ESIR record (item, price, customer) | `data.upsert` / `data.delete`, checked by the ESIR core |
  | Attach its own information to an ESIR record | `metadata`, through `data.upsert` |
  | React to sales and changes | events (`receipt.issued`, …), and `changes.since` to catch up |

- **The ESIR core never depends on ESIR Plus.** It works the same with ESIR Plus stopped,
  unlicensed or not installed. If `plus.db` is damaged, the ESIR core detaches it, and ESIR
  Plus restores its data from our backend.
- **ESIR Plus syncs its own tables with our backend,** with the same sync crate and protocol
  as the ESIR core, while the ESIR app runs.

### Access: the UI asks ESIR Plus

1. The UI asks ESIR Plus: `access.check("calculations")`.
2. The answer is `Allowed`, or
   `Denied { code: "PLUS_NO_LICENSE", message: "Calculations aren't in your plan" }`.
3. Allowed: the UI opens that part. Denied: it shows the message and nothing else.
4. **Every action inside ESIR Plus checks again,** so a UI that skipped the question still gets
   `PLUS_NO_LICENSE`. The decision is never in the UI.

- ESIR Plus decides from its own license file (ADR-0018), which holds the plan and what
  each contains.
- ESIR Plus is a local process, so a modified copy could skip the check. The apps are signed
  (APK, Authenticode), and functions that use our backend are checked there as well.

### Plans, and the sub-name

- **ESIR Plus is always the same install,** with every function inside. The customer's
  **plan** decides which functions work, and it gives ESIR Plus its sub-name:

  | Plan | Shown in the app | Functions (example) |
  |---|---|---|
  | Start | **ESIR Plus - Start** | calculations, reports |
  | Pro | **ESIR Plus - Pro** | + loyalty |
  | Biznis | **ESIR Plus - Biznis** | + several stores, every function |

- **One plan at a time** per license, so the name is always clear.
- The license file holds the plan:

  ```json
  "plan": { "id": "biznis", "name": "Biznis",
            "functions": ["calculations", "reports", "loyalty", "multi_store"],
            "limits": { "stores": 3 },
            "state": "valid", "dueOn": "…", "payBy": "…" }
  ```

- **The plan's name and functions come from the license file**, signed by our server, and we
  set them in the back office. A new or changed plan needs no new ESIR Plus release, only a
  new license file.
- A function that isn't released in the installed ESIR Plus version yet stays closed, even if
  the plan lists it.
- **Changing the plan:**
  - Up (Start → Pro): it works at once, and the difference is charged by days until the due
    date.
  - Down (Pro → Start): from the next due date, so nothing paid is lost.

### Functions that live on our backend

- Some functions are online by nature: the article editor in the back office (web), central
  reports, several stores, a webshop link.
- They belong to the same ESIR Plus plans, and our backend checks the same license.
- They reach the ESIR core only through its **two fixed doors**, built once and certified
  with it. Both only grow (fields are added, never removed or renamed), and the core lists
  their versions in its capabilities:
  1. **Data** (`esir-data/v1`): the catalog, prices, customers and promotions, through sync
     (ADR-0006). Offline, the same data comes as a file through the ESIR's required product
     import.
     - Example: the article editor, with bulk entry, copying from a supplier's list,
       photos, categories, prices for many stores, barcode lookup and Excel import.
     - The ESIR core checks every item as for a manual entry: the unit of measure in the
       name, a price and a quantity, a tax label the PFR reports, valid barcodes (ADR-0013).
     - The basic article entry stays in the ESIR, because the law requires it.
  2. **Messages** (`esir-msg/v1`), based on the guide's optional П17 (transaction data
     entered through a file with item ID, price, quantity and the other data):

     | Message | The ESIR core |
     |---|---|
     | `cart.add_items` | Adds items **from its own catalog** (item ID or barcode) to a cart |
     | `order.prepare_receipt` | Prepares a receipt for an order. The cashier confirms, and only then does the ESIR fiscalize |
     | `display.show` | Shows a message on the register or the customer display |
     | `print.non_fiscal` | Prints a non-fiscal slip, e.g. for the kitchen |
     | result: `receipt.issued` | PFR number and verification URL |
     | result: `refused` | The reason, as an error code |

     - The message comes from our backend, and the ESIR core picks it up over its own
       outgoing connection. **It still opens no port.**
     - The ESIR core builds the receipt itself, from its own catalog, prices and the PFR's
       tax rates. It never passes a ready-made request from outside to the PFR.
     - The cashier confirms every receipt. Issuing without a cashier (a webshop) is an open
       question for PURS.
     - Every message has an ID, so it is never acted on twice, and a source the ESIR shows
       ("from: webshop").
     - Only licensed functions of the same company can send, each with its own API key in
       our backend.

### Version and updates

- **ESIR Plus has one version.** Its functions have no versions of their own.
- **Updated at any time, with no PURS involvement:**
  - inside the ESIR app's releases, which never touch the ESIR core
  - automatic, without a manager's acceptance, because it is not fiscal
  - the previous version is kept for rollback
- **Compatibility:**
  - ESIR Plus reads the ESIR core's capabilities and uses only what the core supports.
  - It declares the ESIR core it needs (`minEsirCore`). The update service (ADR-0016) offers
    a device only an ESIR app whose ESIR Plus fits its ESIR core.
  - A function that needs something new from the ESIR core waits for an ESIR core release
    that adds it. That is a `fiscal-impact` change, and it goes through PURS.
- The back-office functions are released with our backend.

### When the plan stops

- Its functions close. The UI gets `PLUS_NO_LICENSE` or `PLUS_EXPIRED`, and the backend
  refuses its messages.
- Its data stays. Items already put in the catalog stay in the ESIR and keep working.
- The ESIR core is never affected.

## Consequences

- The certified ESIR core changes rarely and knows nothing about ESIR Plus.
- One extra part to build, version and support, instead of many small ones.
- What a plan contains can change without a release.
- The two doors are the most important design work in the ESIR core, because they are
  certified once and can only grow.
- Backend functions and messages need internet.
- Costs:
  - the general data access and the SQL gateway in the certified ESIR core, designed once
  - the message channel in the backend and in the ESIR core
  - the plans in the license system

## Alternatives considered

- **Every function as its own module, with its own version and license:** the most
  flexible, but many parts to version, test and support. One ESIR Plus with a few plans is
  enough.
- **ESIR Plus as its own process:** a crash in it wouldn't stop the UI, but it needs a
  third process, a second local channel and "is it running" checks. It runs inside the ESIR
  app instead, and catches its errors at its boundary.
- **ESIR Plus with its own database and a copy of ESIR data:** no SQL gateway in the
  certified core, but a copy to keep correct and no direct joins (ADR-0020).
- **The ESIR core checking ESIR Plus licenses:** it would put ESIR Plus knowledge into the
  certified core. ESIR Plus checks its own license instead.
- **WebAssembly plug-ins downloaded into the ESIR core:** it loads new code into the
  certified core. Rejected.
