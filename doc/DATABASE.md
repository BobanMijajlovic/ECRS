# The till's database: what it is, what we want, where we are

A living note on `esir.db`, the SQLite database of the ESIR core on every till. It gathers
what the ADRs decide, what we measured or estimated, and what is still open, so the size and
the retention of the data are planned in one place. Decisions are marked **Decided**, with
their date; the rest is a proposal or an estimate.

- Status: living document. Started 2026-12-22 from the chat of 2026-12-21/22 (database size).
- Builds on: ADR-0005 (SQLite + SQLCipher, local first), ADR-0006 (outbox push, delta pull,
  `synced_at`), ADR-0011 (PFR requests and the stored response), ADR-0012 (money and
  quantities), ADR-0020 (who may touch which file), ADR-0024 (which reports are on the till).
- The schema itself: https://claude.ai/artifact/UdfBovNXgRNvBCQSzWtXVA (proposal of
  2026-12-04, 31 tables in five groups: catalog, sale, journal, cashiers and devices, system).

## 1. What the database is

- **One SQLite file per till**, encrypted with SQLCipher, opened only by the ESIR core, one
  writer connection in WAL mode (ADR-0005, ADR-0020). The UI has no database. ESIR Plus has
  its own `plus.db`, attached by the core. The L-PFR has its own `fiscal.db`.
- **Every receipt and every line is kept.** A signed receipt is written once and never
  changed: `receipts` (header, PFR number, totals, which PFR signed it), `receipt_lines` (each
  article exactly as sent to the PFR, with its name at the time of sale), `receipt_payments`,
  `receipt_taxes` (as the PFR returned them). Triggers refuse `UPDATE` and `DELETE` on these
  tables except for `print_state` and `synced_at`.
- **The PFR exchange is kept with the receipt** (ADR-0011): a `pfr_requests` row written
  before the call, with the exact body sent, and the PFR's raw response stored unchanged on
  the receipt, because a copy is always printed from the stored response.
- **The server is the archive.** Each receipt goes to the backend through the outbox right
  after it is signed; `synced_at` on the record says the server confirmed it (ADR-0006).
  Stock is computed on the server from receipts, never kept as a number on the till.
- **Money and quantities are integers** in SQLite (para, thousandths), converted to
  `rust_decimal` in one place (ADR-0012; still to be written into that ADR, see §5).

## 2. What the fiscal rules require

- **30 days.** The ESIR must list and search all receipts issued on the device for the last
  30 days (guide v1.17, ESIR item П16). No longer ESIR retention exists in the law, the
  pravilnik, the uredba, the obaveze or the guide, and no rule asks for per-item sales data.
  The E-SDC puts the receipt text into every audit package, so PURS holds the receipts.
  Source: `fiscalization-serbia/answers/esir-journal-retention.md` (2026-12-21).
- **Therefore:** archiving receipts older than 30 days to the server and deleting them from
  the till does not conflict with the PURS documents. Everything we keep beyond 30 days is
  for our own reasons: copies, refunds of older receipts, reports, working offline.
- **Open:** how long sales records must be kept for accounting and tax purposes is outside
  the PURS documents (same gap as R35 in `fiscalization-serbia/pfr-requirements-audit.md`).
  It decides the server's retention (5 or 10 years), not the till's.

## 3. How big it gets

### Planning load

**Decided (user, 2026-12-21): 1000 receipts a day is the ceiling we size for,** not the
expected load. A shop open 10 hours cannot issue more than about 2 receipts a minute, so
1000 a day means the till works without a pause. Our small users will realistically issue
100 to 300 a day. Average receipt assumed at 5 lines; 300 working days a year.

### One receipt, with today's schema

| Part | Size |
|---|---|
| `receipts` row (numbers, times, cashier, totals, PFR uid, state) | 0.5 KB |
| 5 × `receipt_lines` (article, name at sale, qty, price, tax label), payments, taxes | 1 KB |
| `pfr_requests.body`, the exact request | 1 KB |
| raw PFR response (journal text ~2 KB, verification URL ~0.6 KB, signature and `encryptedInternalData` ~1 KB) | 4 KB |
| indexes, page overhead, outbox payload (~40 %) | 2.5 KB |
| **Total** | **~9–10 KB** |

About 60 % of a receipt is the PFR request body and raw response. SQLCipher adds nothing
worth counting. These are estimates, not measurements; §5 says how to confirm them.

### Over time, at the ceiling of 1000 receipts a day

| Period | Receipts | Lines | Database |
|---|---|---|---|
| day | 1,000 | 5,000 | 10 MB |
| 30 days (the fiscal minimum) | 30,000 | 150,000 | 300 MB |
| year (300 working days) | 300,000 | 1.5 M | 3 GB |
| 3 years | 900,000 | 4.5 M | 9 GB |

Rows are not the problem: SQLite is comfortable with tens of millions of rows, and 1.5 M
lines a year with an index on (article, time) is small. The size and the speed of reports
on a weak till PC are what we plan for.

## 4. What we want: retention on the till

**Decided (user, 2026-12-22): the till keeps the current and the previous calendar year.**
Anything older is on the server and is fetched from there when needed (a copy, a refund of
an old receipt, a report over several years). This replaces the 13-month proposal in
PLANNING item 9. Three full years locally (9 GB at the ceiling) was judged too much for
what it brings.

Rules that follow:

- **Cleanup runs once a year,** on the first start in a new year: delete receipts (with their
  lines, payments, taxes, PFR request and outbox rows) whose `sdc_time` is before 1 January
  of the previous year, **but only those with `synced_at` set**. A receipt the server has not
  confirmed stays until it is confirmed, however old. The 30-day minimum is always covered.
- **Never a receipt an open chain still needs:** an advance (ADR-0029) or a refund in
  progress that references a receipt keeps it, whatever its age.
- **The immutability triggers** on the journal tables must allow this one delete path (a
  cleanup running under its own flag), and nothing else.
- **SQLite does not shrink the file on delete.** Set `auto_vacuum = INCREMENTAL` in the first
  migration, or run `VACUUM` after the yearly cleanup while the till is idle.

### Size with this rule

Worst moment is 31 December, with two full years in the database:

| Receipts a day | Receipts in the database | Lines | Today's schema (~10 KB) | Trimmed schema (~6 KB, see below) |
|---|---|---|---|---|
| 1000 (ceiling) | 600,000 | 3 M | 6 GB | 3.6 GB |
| 500 | 300,000 | 1.5 M | 3 GB | 1.8 GB |
| 300 (realistic) | 180,000 | 0.9 M | 1.8 GB | 1.1 GB |

Right after the cleanup on 1 January the database holds one year, half of these figures.
6 GB at the ceiling is acceptable on any till with a 64 GB disk, so none of the trimming
below is required for v1.

### Trimming the schema (proposals, not decided)

- **Drop `pfr_requests.body` once the receipt is signed.** The body is needed only while the
  request is `pending`, to recover by `RequestId` (ADR-0011); after signing everything in it
  is already in the receipt's lines. Saves ~1 KB per receipt and simplifies the table. Take
  this one.
- **Do not store the journal twice.** The schema has `receipts.journal`, `verification_url`
  and `raw_response`, and the raw response already contains the journal and the URL. Keep the
  raw response as the source of truth and read the two fields out of it, or keep the two
  fields and store the raw response without them. Saves ~2.5 KB.
- **Compress the journal text** (zlib, 3–4× on plain receipt text). The signature, URL and
  `encryptedInternalData` are base64 and do not compress. Only if the measured size asks for
  it.

## 5. Reports and the size

- **Per-article reports are on the web**, computed on the server from all tills' receipts
  (ADR-0024, user's decisions 2026-12-10/11): Artikli, Rad kasira, stock. The till does not
  aggregate per article, so no per-article summary table is needed in `esir.db`. If the
  server's per-article queries over years of lines turn out slow, the aggregate (date,
  article, qty, amount, tax) belongs in PostgreSQL, not on the till.
- **The till's reports** (Finansijski, Presek stanja, ADR-0024) read `receipt_taxes` and
  `receipt_payments` for a day or a period. With the index on `receipts.sdc_time` a day is a
  few thousand rows; a whole year is 1.5 M lines at the ceiling and may take seconds on a
  weak PC. If the user asks for yearly totals on the till and it is slow, a small per-day
  summary (date, tax label, payment type, amount; ~300 rows a year) solves it. Not planned
  for v1.
- **The journal screen (Računi, ADR-0033)** lists and searches receipts by period, number and
  buyer; indexes on `sdc_time`, `invoice_number` and `buyer_id` keep it instant at 600,000
  rows.

## 6. Where we are

| Item | State |
|---|---|
| Schema, 31 tables | proposal of 2026-12-04 on the artifact; not yet migrations in `pos-store` |
| Every receipt and line kept, journal immutable | decided (ADR-0011, ADR-0020, schema) |
| Load to size for: 1000 receipts/day ceiling, 100–300 realistic | decided 2026-12-21 |
| Local retention: current + previous calendar year, delete only confirmed | decided 2026-12-22 (this note; replaces PLANNING 9's 13 months) |
| Fiscal minimum 30 days, no longer rule | confirmed 2026-12-21, `answers/esir-journal-retention.md` |
| Drop request body after signing; journal stored once | proposed, open |
| Compression of the journal text | only if measured size asks for it |
| `auto_vacuum = INCREMENTAL` from the first migration | proposed, open |
| Money and quantities as integers in SQLite | in the schema; to be written into ADR-0012 |
| Cart row deleted once its receipt is issued | proposed in the schema, open (PLANNING 9) |
| Server retention for accounting (5 or 10 years) | open, outside PURS documents (R35) |
| Measured size per receipt | **not done.** Measure on the sandbox: 1000 receipts with 5 lines each through the real `pos-store`, `PRAGMA page_count × page_size`, before any trimming is decided |
