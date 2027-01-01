# ADR-0018: Licenses and payments (L-PFR and ESIR)

- Status: Accepted 2026-12-24. Amended 2026-12-20 (the licence lives on our server and is renewed
  every day for 14 days; a key per device, issued by the service partner and typed once;
  bound to the PIB only; no device key, no TPM requirement, no activation by file; ESIR +
  L-PFR as one licence; the ESIR is sold alone too). Amended 2026-12-21 (trial licence
  without upfront payment, periods of 1/3/6/12 months from the activation day, suspension,
  renewal every 12 hours with a rotating token, warning after 7 days and stop after 14 days
  without contact)
- Date: 2026-11-30
- Related: ADR-0015 (the L-PFR as a separate product), ADR-0016 (our update service),
  ADR-0006 (ESIR sync), ADR-0020 (five parts, "First start" screen)

## Context

We sell our L-PFR and our ESIR, so each must work only for customers who have paid.

**One license system serves both products**, with the same rules. Every license and key has
a `product`: `ecrs-lpfr`, `ecrs-esir`, or `ecrs-paket` (ESIR + L-PFR as one license, the
usual sale). The rules below are written for the L-PFR. What differs for the ESIR is in its
own section.

- One company (PIB) can have many tills, so the company alone can't identify a license.
- The PIB is public, so it can't unlock anything by itself.
- Anyone may download the installer. What makes it work must be something only a paying
  customer gets.
- Nobody should wait for us to check a payment before they can start.
- A short outage of our server must never stop a store, and the L-PFR must work offline
  (guide v1.17, 10 П1).
- A store that pays every month shouldn't be stopped on the first day it is late.
- **We sell through service partners** (PLANNING 48, 49). The partner installs the till at
  the customer's and activates it on the spot, so activation must be one short entry, and
  nothing is read from the device for it (user's decision, 2026-12-20).
- **A customer may start before paying** (user's decision, 2026-12-21): the partner installs
  with a trial license, and the customer pays within the trial. The license itself says how
  long it is valid.
- **We want every till online**, syncing its data to our backend, so we can offer more
  services on top. A till that is offline for long is a problem to show, not something to
  design for.
- **Other vendors keep the license on their server** and check it online: Teron per device
  serial number, LogiLL by a token checked every 5 minutes with 14 days offline, BokaLPFR per
  card, Master LPFR per premises. None uses a typed code or a signed file on the device
  (`doc/fiscalization-serbia/answers/licensing-other-vendors.md`, `teron-licensing.md`).
  PURS prescribes nothing about licenses between vendor and customer.

## Decision

### The license

- **A license is a record on our server:** company (PIB), `product`, the trial or the paid
  cycles, and the device or devices it runs on. **One license = one till:** one L-PFR, one ESIR, or both
  (`ecrs-paket`). A company with 3 tills has 3 licenses.
- **It is bound to the company's PIB, and to nothing on the device.** The device proves the
  PIB: the L-PFR with the PURS card, the ESIR with the PFR it uses. A license can't be used
  by another company without that company's card.
- **The key** is what the service partner types once on the device. Format
  `XXXX-XXXX-XXXX-XXXXX`, letters and digits, letters case-sensitive (user's decision,
  2026-12-20): 17 symbols from 62, about 100 random bits.
  - **Issued on the partner portal** for one license and one new device: the partner picks
    the customer (PIB), the product or package, and "new device". Nothing is e-mailed.
  - **Bound to the PIB** from the moment it is made: the server refuses it with any other PIB.
  - **Valid 24 hours from issue, and used once** (the 24 hours are our call; the user said
    "a day, or 2 hours for the first use"). A key that isn't used in time dies, and the
    partner issues another. A used key is marked taken, with the `licenseId` it activated,
    and no other device can activate with it.
  - **After the activation the key stays on the device** as its credential: every renewal
    (below) sends the PIB and the key. It is kept in the device's private storage (Android:
    app storage; Windows and Linux: the service's data folder, readable by that service
    only). Only a hash is stored on our server.
- **The license file** the device downloads and renews:

  ```json
  { "license": { "licenseId": "…", "product": "ecrs-paket",   // or "ecrs-lpfr", "ecrs-esir"
                 "pib": "123456789", "companyName": "…",
                 "state": "valid",            // trial | valid | expiring | overdue | expired | suspended | revoked | duplicate
                 "activatedOn": "2027-03-12", // the day the key was used: the start of every period
                 "dueOn": "2027-04-12",       // the last day the trial or the paid time covers
                 "payBy": "2027-04-22",       // the last day to pay
                 "graceUntil": null,          // only when revoked: 7 days
                 "issuedAt":  "2027-03-12T09:15:00Z",
                 "expiresAt": "2027-03-26T09:15:00Z" },   // 14 days after issuedAt
    "signature": "…",
    "renewToken": "…" }                       // for the next renewal only; stored with the key, not in the file
  ```

  - **It lasts 14 days and the device renews it every 12 hours** (user's decision,
    2026-12-20 and 2026-12-21),
    so it is always fresh and the server is the only source of truth: a payment, a change
    from monthly to six-monthly or yearly, a cancelled device, all of it happens on the
    server, and the device simply gets the next file. Nothing is entered on the device after
    the key.
  - **The state is written in the file by the server.** The device does no date arithmetic
    on cycles: it shows `activatedOn`, `dueOn`, `payBy` and the state, and it refuses
    receipts when the state is `expired`, `suspended`, `duplicate`, or `revoked` after
    `graceUntil`. The file always says when it was issued and until when the license is
    valid, so the device never has to guess.
  - **The renewal token** comes with every file and is used once, on the next renewal, which
    returns the next one. It is stored next to the key, in the private storage. It is what
    catches a copy (below).
  - **Signed by our server** (our call: a plain file would be edited to `valid` and
    `expiresAt` far ahead, and a signature costs nothing). Ed25519 key on our server, two
    public keys built into the L-PFR and the ESIR core (current and backup). No KMS is
    required.
  - The file holds no secret. The key is the secret, and it is stored separately.
- **The device checks the stored file** at every start and before every receipt, locally,
  so it works offline:
  1. our signature
  2. the PIB equals the card's (L-PFR) or the PFR's (ESIR)
  3. `now` is before `expiresAt`; otherwise the file is **stale** (`LICENSE_STALE`) and
     receipts stop until a renewal succeeds
  4. the `state`: `trial`, `valid` and `expiring` work; `overdue` works with a warning;
     `expired`, `suspended` and `duplicate` stop; `revoked` works until `graceUntil`, then
     stops
- **`now` never goes backwards:** `now = max(system clock, last server time seen, time of
  the last receipt)`.
  - The system clock is kept in sync through NTP and checked against SUF. More than 15
    minutes off, and the L-PFR stops fiscalizing anyway.
  - The last server time (from SUF or our server) and the time of the last receipt
    (guide 11 П3) are stored in `fiscal.db`.
  - So setting the clock back doesn't help. A system clock behind the last receipt is
    logged and shown as a warning.
- **Renewal:** `POST https://<OUR_WEB>/<path>/license/renew { pib, key, renewToken }`.
  - **When:** at every start, then every 12 hours, the same way as the version check. The
    time of the last successful renewal is kept in `fiscal.db`, and a failed renewal is
    retried every hour. "Refresh license" on Monitor or in our ESIR renews at once, for
    example right after a payment.
  - **Why so often:** the server is the only truth. A payment, a longer period bought
    mid-way (3 months paid, then "make it a year"), a suspension, a cancelled device: the
    device learns all of it at the next renewal and nothing is typed again.
  - From `dueOn` on (overdue or stopped), it renews every hour instead of once a day, so a
    payment is picked up quickly.
  - **The server answers every renewal with a file,** whatever the state, `expired` and
    `revoked` included, so the device can always say why it is stopped and can be unlocked
    by the next renewal after a payment.
  - **Before storing the new file, the device checks it:** our signature, the same PIB,
    `issuedAt` newer than the stored file's.
  - **Storing:** written to a temporary file, then renamed over `license.json`, so a power
    loss leaves either the old or the new file, never half of one. The previous file is kept
    as `license.prev.json`.
  - **No answer, or an error:** the device keeps the file it has and keeps working until
    `expiresAt`.
    - Short failures are only logged.
    - **After 7 days without a successful renewal, it shows a warning**
      (`LICENSE_CHECK_FAILED`) on Monitor and in the ESIR, every day until it succeeds: "No
      connection to the license server for 8 days. Receipts stop on 26 March if it doesn't
      connect." It shows the days and `expiresAt`. (User, 2026-12-21: a warning after "a
      reasonable period"; 7 days is our call, because the law already wants the L-PFR online
      within 5 days, so nobody legitimate reaches it.)
    - **After 14 days the file is stale and receipts stop** (`LICENSE_STALE`), until a
      renewal succeeds. Our call: without a stop, a copy would simply never contact the
      server and run until `payBy`, and the renewal token (below) would catch nothing. A
      store is never stopped by a short outage of our server, but a device that hides from
      it for two weeks stops.
    - No internet at all also shows the official `0220` (no internet) and the L-PFR's own
      offline limit (5 days), so an L-PFR always needs the internet sooner than its license
      does.
- **What the server checks on every renewal:** the key exists, isn't cancelled and belongs
  to this PIB; the `product` fits the caller (an `ecrs-paket` key serves one L-PFR and one
  ESIR); **the renewal token is the one it issued last** to this device. It records the
  time, the IP address, the platform and the version it was told, for the back office.
- **Copying is caught by the server, not by the device** (user's decision, 2026-12-20:
  nothing is read from the device). A copied installation holds the key and the current
  renewal token, exactly like the original. **The first of the two to renew gets the next
  token; the second comes with a token already spent,** and the server knows there are two
  installations:
  - the second one gets a file with `state: "duplicate"` and stops at once
    (`LICENSE_DUPLICATE`); the first keeps working
  - the license is flagged in the back office and on the portal, with both IP addresses and
    platforms
  - the partner decides which one is the real till, cancels the device and issues a new key
    for the right installation (A new computer, below)
  - a copy therefore lives at most until the next renewal, 12 hours
  - a device restored from a disk image looks the same, and is solved the same way: a new
    key from the partner (our call, 2026-12-21)
  - it still needs its own PURS card, which is registered for one premises
  Without a token, a copy next to the original in the same shop (same PIB, same IP, same
  L-PFR, receipt numbers from the same card) would be invisible to the server.

### Trial and paid time

- **Every period starts on the activation day,** the day the key is used, not the day it is
  issued or the day of the order (user's decision, 2026-12-21: "the license starts whenever
  the key is typed, and works from then"). `activatedOn` is the anchor of the chain.
- **A trial license** (user's decision, 2026-12-21): the partner may ask for a license
  without a payment. It is activated like any other and the file says `state: "trial"`,
  with `dueOn` = `payBy` = the activation day + the trial days (a setting, 7). Receipts
  work. A payment within the trial starts the paid chain on the activation day, so the
  trial days aren't lost; no payment, and the license is `expired` after the trial, with
  the same rules as any unpaid license. The portal shows trials that end soon, so the
  partner can call.
- **One period is one month, up to and including the customer's start day in the next
  month.** A customer who starts on 12 March pays by the 12th of every month. His license
  is valid through the 12th, and it expires on the 13th.
  - **A customer buys 1, 3, 6 or 12 months at a time** (user's decision, 2026-12-21), each
    with its own price in `products`. Paid months are added to the chain, so someone who
    paid 3 and then says "make it a year" simply buys 9 more, and the next renewal shows the
    new `dueOn`.
- **A start on the 29th, 30th or 31st: the due date is the last day of every month,** so
  the license always expires on the 1st. Those days don't exist in every month (February),
  and "always the 1st" is easier than a date that changes from month to month.

  | Start | Valid through (due) | Expires |
  |---|---|---|
  | 12 Mar | the 12th of every month | the 13th |
  | 30 Jan or 31 Jan | 28 Feb, 31 Mar, 30 Apr, 31 May … | 1 Mar, 1 Apr, 1 May, 1 Jun … |

  - The months are counted from the first day of the chain (the anchor), never from the
    previous due date.
  - Cycles are 28 to 31 days long.
- **After the paid month, there are 10 days to pay,** so a store isn't stopped on the first
  day it is late.
  - Receipts keep working during those days.
  - The 10 days are always counted in days, not months.
- **Every cycle has two fixed dates:**
  - **Due date:** the last day the paid month covers: the start day in the next month
    (`dueOn`, valid through the whole day).
  - **Last day to pay:** the due date + 10 days (`payBy`). After it, new receipts stop.

  Both are in the license file, shown on Monitor, in the ESIR and in the back office, and
  they are printed on the invoice for the next cycle.
- **Example, a customer who started on 12 March 2027:**

  | Cycle | Paid month | `expiring` | `overdue` (receipts still work) | Not paid: receipts stop on |
  |---|---|---|---|---|
  | 1 | 12 Mar – 12 Apr | 8–12 Apr | 13–22 Apr | 23 Apr |
  | 2 | 13 Apr – 12 May | 8–12 May | 13–22 May | 23 May |
  | 3 | 13 May – 12 Jun | 8–12 Jun | 13–22 Jun | 23 Jun |

  - `expiring` (`LICENSE_EXPIRING`): "Payment due by 12 May" (`daysLeft`), for the last 5
    days of the paid month.
  - `overdue` (`PAYMENT_OVERDUE`): "Pay by 22 May, or receipts stop" (`payBy`, `daysLeft`),
    every day.
  - `expired` (`LICENSE_EXPIRED`): new receipts stop.
- **The cycle stays fixed.** A payment during the 10 days continues the chain, not from the
  payment day.
  - Example: he pays cycle 2 on 15 April. It is still 13 Apr – 12 May, and the next due
    date is still 12 May.
  - Otherwise someone who always pays late would get free days every month, and his due
    day would drift.
  - Paying early loses no days.
- **Skipping months is simply not paying.**
  - After the stop, the next payment starts a new chain.
  - The payment day becomes the new start day (the anchor).
  - The months without a license aren't charged.
- **The numbers are settings in the back office:** 10 days to pay, warnings 5 days before the
  due date, 7 trial days, 14 days of license life, renewal every 12 hours, 7 days without
  contact for the warning, 24 hours of key life.
  - Each paid cycle keeps the values it was paid with, so a change never alters cycles
    already paid.
- **Every license ends.** A device that never contacts our server again (for example, our
  domain is blocked) runs at most 14 days.

### Customers, orders and payments

- **Payments are entered by hand in the back office for now.** Bank imports and card
  payments can come later. They would only call the same function, so nothing else changes.
- **How a payment is entered** (by our support; which partner tier may do it, and who is
  billed, is PLANNING 48):
  1. Open the customer by PIB, or create them.
  2. Create the order: a new license or more months, how many months, which licenses.
  3. Mark it paid: amount, date, and a note or bank reference.
  4. On save, the backend calls `on_payment_confirmed(order)`. It runs once per payment:
     - **New license, paid in advance:** creates the license record; its first cycle starts
       when the partner's key is used.
     - **A trial being paid:** adds the paid cycles from `activatedOn`.
     - **More months:** adds the paid cycles to the chosen licenses, by the rule above.
  A license without any payment is a **trial**, created by the partner on the portal when he
  asks for the key. Whether a partner may also create a paid license before the money
  reaches us, and who is billed, is PLANNING 48.
  5. Every entry is logged: who, when, what.
- **The link is the order:** PIB → order → payment → license → key → device. That answers
  "was this license paid?" and "what did this payment buy?".
- **Our invoices to companies go through SEF (e-faktura).** The invoice number can be the
  order number and the payment reference.

### Keys

- **A key is issued by the service partner on the portal, for one license and one new
  device.** It is bound to the license's PIB.
- **One key = one activation.** A package key (`ecrs-paket`) is one activation of a till:
  the ESIR, which passes it to our L-PFR (below).
- **The key only activates. The time comes from payments.**
- **Only a hash is stored.** The portal shows the key once, to the partner who issued it.
- **A key that is never used dies after 24 hours.** A used key can be cancelled, which stops
  its device at the next renewal (see Revocation).
- **Nobody waits for us:** the partner issues the key on the spot, and the activation
  answers at once.

### First install

1. **Anyone downloads** the installer from the public page (ADR-0016). It installs the
   service and L-PFR Monitor (ADR-0015).
   - Without activation, the service starts as "not activated" and refuses receipts.
   - `/api/v3/status` reports `2400` (PFR not configured). This is an official code, so the
     protocol doesn't change. To confirm: that PURS accepts `2400` for this (PURS-QUESTIONS 6).
2. **Monitor checks everything:** the Smart Card service, the reader and the card, disk
   space, internet, reaching our server, free ports. No TPM is required.
3. **The partner enters the PIB and the key.**
   - If the card is in the reader, Monitor reads the PIB from it, and the partner only
     confirms.
   - Monitor checks the PIB format (9 digits and the check digit) before sending.
4. **The service sends the PIB and the key, with the place and the till name,** to
   `POST https://<OUR_WEB>/<path>/license/activate { pib, key, product, companyName, address,
   tillName, platform, version }`.
5. **The server answers at once,** in one database transaction, so two devices can't both
   win with the same key:

   | The key is | Answer |
   |---|---|
   | unknown | `ACTIVATION_CODE_INVALID` |
   | for another PIB | `ACTIVATION_CODE_WRONG_COMPANY` |
   | older than 24 hours and unused | `ACTIVATION_CODE_EXPIRED` |
   | cancelled | `ACTIVATION_CODE_BLOCKED` |
   | unused | Marked taken, with the `licenseId`; the license file is returned |
   | already taken | `ACTIVATION_CODE_USED`: the partner cancels the old device and issues a new key (below) |

6. Wrong attempts are limited per IP (`ACTIVATION_RATE_LIMITED`).
7. **The device stores the key and the file,** and from then on only renews.

- **A package on one till** (`ecrs-paket`): the partner types the PIB and the key once, on
  the ESIR's First start screen. The ESIR core activates itself, then passes the same PIB and
  key to our L-PFR (`POST /mgmt/v1/license/activate`, ADR-0015), which activates too. The
  server accepts a package key once for the ESIR and once for the L-PFR; both renew with it
  afterwards, each getting the file with `product: "ecrs-paket"`. The ESIR must be connected
  to the L-PFR first (ADR-0011), because its PIB comes from there.
- **There is no offline activation.** A device that can't reach our server can't be
  licensed, and the L-PFR needs the internet for SUF anyway. `ACTIVATION_UNREACHABLE` tells
  the partner to retry.

### Without a license: what works before activation

The program must let the partner set everything up before the key, because the key needs the
PIB and the PFR to be in place first (user's decision, 2026-12-21). Not activated is one of
the stopped states below, so the rule is the same: everything except new receipts.

| | Works without a license | Refused |
|---|---|---|
| **L-PFR** | install, Monitor, the checks (card, reader, internet, our server), reading the card and its PIB, status and errors, updates, the activation itself | signing: `/api/v3/invoices` and `/api/v3/pin` answer `2400` |
| **ESIR** | first start and settings: Firma, cashiers and PINs, PFR connection (address, PIN, V-PFR certificate and PAC), devices (printer, scanner, scale, display), the catalog with import and export, test page, updates, the activation itself | every command that issues a receipt, training receipts included; the cashier sees "License missing. Call your partner" instead of `2400` |

- **Before the key, the place must be fully described** (user's decision, 2026-12-21):
  the PIB, the company's name and the exact address of the premises, because the law wants
  them anyway, and a **till name** ("Kasa 1", "Blagajna ulaz"), required but free text that
  we never check. The PIB typed must equal the card's (L-PFR) or the PFR's (ESIR); otherwise
  the activation isn't even offered. All of it is sent with the activation and shown on the
  portal per device, so the partner tells a company's tills apart.
- The order on the ESIR's First start is therefore: **Firma** (PIB, name, address, till
  name), **PFR veza**, then **Licenca**. A wrong key or a key for another PIB is answered at
  once, and the partner tries again; nothing is spent.
- **Two ways to get the key** (user's decision, 2026-12-21):
  1. **The partner already has it:** he asked for it on the portal and types it (`UNESI
     KLJUČ`).
  2. **The till asks for it** (`ZATRAŽI KLJUČ`): the device sends the PIB, company, address,
     till name and the wanted product to `POST <path>/license/request`, and the request
     appears on the partner's portal as pending, under that PIB. When the partner approves
     it (choosing trial or an order), the server binds the key to the request, and the
     device, which polls the request every minute while the screen is open and at every
     start, receives the key and the license without anyone typing. The request dies
     unanswered after 7 days (our call). A request from a PIB no partner serves goes to our
     support.
  On the L-PFR alone (a third-party ESIR), Monitor reads the PIB and the company from the
  card and asks for the address and the till name in the request form (our call).
  Both end in the same place: a key taken by this device, a license file, renewals.
- The same table applies while a license is expired, suspended, duplicate or stale: the
  manager can still open every setting, pay, and refresh.

### A new computer, a reset or a reinstall

The key and the file are gone with the installation, so the device can't renew.

1. **The partner asks, on the portal, for the old device to be cancelled and a new key
   issued on the basis of the old license** (user's decision, 2026-12-20): same license,
   same paid cycles, same due date. The old key is cancelled.
2. On the new installation the partner enters the same PIB and the new key.
3. If the old installation still runs (a copy, or the "broken" PC came back), it gets a
   `revoked` file at its next renewal and stops after the 7 days.
4. **At most 3 reissues per license in 30 days** (`MOVE_LIMIT_REACHED`). Anything more is
   flagged and goes through our support.

- **A reissue doesn't change the due date.**
- **The PURS card moves to the new computer's reader.** Its counters are on the card, so they
  continue.
- **Audit packages that never reached SUF on a broken computer** would be lost.
  - If its disk can still be read, Monitor on the new computer can import them from the old
    `fiscal.db`. They are encrypted for SUF and signed by the card, so the new L-PFR only
    sends them.
  - Open: whether PURS accepts this, and the procedure when the disk is lost.
  - A stopped or revoked L-PFR keeps sending its audit packages (below), so a planned move
    needs no "release" step: the old L-PFR finishes its audit on its own while it is
    stopped.

### Suspension

- **The back office can suspend a license at any time, whatever is paid** (user's decision,
  2026-12-21): a dispute, a partner's request, fraud. At its next renewal the device gets
  `state: "suspended"` and new receipts stop (`LICENSE_SUSPENDED`), with the message
  "License suspended. Call your partner."
- **Lifting it** is the reverse: the next renewal, or "Refresh license", brings `valid`
  back. Nothing is lost on the device.
- The paid time keeps running while suspended (our call: the common reason is a dispute
  about money, and a refund is a payment row, not a pause).
- A suspended device keeps renewing, sending its audit and taking updates, like every
  stopped state.

### Revocation

- It happens when the partner cancels a device (a reinstall, a copy found) or when the back
  office revokes a license (a refund, fraud).
- **At its next renewal the device gets a file with `state: "revoked"`** and `graceUntil` 7
  days later.
- **Receipts continue for the 7 days, with a warning** (`LICENSE_REVOKED`), then stop.
  - That is enough time to correct a real mistake.
  - It is too short for two devices to take turns with one key.
- The revoked device gets no more updates.
- **An activated device is never stopped by a short outage of our server.** Only the end of
  the paid time, a revocation, or 14 days without any renewal can stop it.

### No payment within the 10 days

- **From `payBy` on, the server answers renewals with `state: "expired"`,** and new receipts
  stop (`LICENSE_EXPIRED`, and `/api/v3/status` reports `2400`).
  - Monitor and the ESIR show: "License expired. Receipts are blocked until the payment
    arrives."
  - The device renews every hour in this state, so a payment is picked up within the hour.
- **Nothing is deleted.** The license, the device, the key and `fiscal.db` stay. There is no
  new activation.
- **When he pays later:**
  1. Support enters the payment, which starts a new chain from the payment day.
  2. Within an hour, or at once with "Refresh license", the device gets a `valid` file.
  3. Receipts work again.
- **The customer is warned before it happens,** by email, at the start of `expiring`, at
  `dueOn`, and 2 days before `payBy`, as well as on the screens.
- **The back office** lists stopped devices, so we or the partner can call the customer.

### A stopped license refuses everything new, and keeps everything that explains or finishes

This applies to every stopped state: not activated, expired, suspended, duplicate, revoked
after its 7 days, stale, wrong company.

| Request | Stopped | Why |
|---|---|---|
| `POST /api/v3/invoices`, every type (sale, refund, copy, proforma, training) | **refused** | No new receipts of any kind |
| `POST /api/v3/pin` | **refused** | Nothing can be signed anyway |
| `GET /api/v3/status` | answers, with `2400` | The ESIR must be able to show why. Without an answer it would only show "L-PFR not reachable" |
| `GET /api/v3/attention` | answers | The same reason |
| `GET /api/v3/environment-parameters` | answers | It issues nothing |
| `GET /api/v3/invoices/{requestId}` | answers | Recovers a receipt signed **before** the stop, so a paid sale is never lost |
| `/mgmt/v1` (license, refresh, update, version) | answers | Paying, "Refresh license" and updates must still work, or the device can never be unlocked |

- **Keeps running in the background:**
  - sending audit packages to SUF, and SUF commands
  - local audit to USB, and the error log
  - version checks and updates
  - the license renewal, every hour
- **Why:** the fiscal data already issued must reach SUF by law, and a PURS-required update
  must still reach the device. Stopping these would put the customer in breach because of
  our license.

**The errors:**

- **On `/api/v3`, only official codes** (the protocol must not change, guide 18 П3):
  - `/status` reports `2400` (PFR not configured) in its status codes.
  - A refused `pin` or `invoices` request returns the same `2400`.
  - To confirm on the sandbox: the exact form of the refusal, tagged `assumption` until
    then.
  - A third-party ESIR sees only `2400`, and the full reason is on L-PFR Monitor.
- **On `/mgmt/v1`, on Monitor and in our ESIR,** our code with the reason (format in
  ADR-0015):

  ```json
  { "code": "LICENSE_EXPIRED",
    "message": "License expired. Receipts are blocked until the payment arrives",
    "details": { "dueOn": "2027-04-12", "payBy": "2027-04-22" } }
  ```

  - The code is the one of the state: `LICENSE_EXPIRED`, `LICENSE_SUSPENDED`,
    `LICENSE_DUPLICATE`, `LICENSE_REVOKED`, `LICENSE_STALE`, `LICENSE_MISSING` or
    `LICENSE_WRONG_COMPANY`.
  - Our ESIR shows it instead of the bare `2400`, with what to do: pay, refresh, activate,
    or call the partner.

### Our server, the portal and the back office

- **Endpoints** (on the same host as the update API, ADR-0016):

  | Endpoint | Does |
  |---|---|
  | `POST https://<OUR_WEB>/<path>/license/activate { pib, key, product, companyName, address, tillName, platform, version }` | Activation. Marks the key taken and returns the license file |
  | `POST https://<OUR_WEB>/<path>/license/request { pib, product, companyName, address, tillName, platform }` | The till asks for a key. Returns a `requestId`; the request waits for the partner on the portal |
  | `GET https://<OUR_WEB>/<path>/license/request/{requestId}` | `pending`, `approved` (with the key and the license file, once), `rejected` or `expired` |
  | `POST https://<OUR_WEB>/<path>/license/renew { pib, key, renewToken, platform, version }` | The current license file of this device and the next token, in every state. Called every 12 hours, hourly when overdue, stopped or after a failure. A spent token answers `duplicate` |

  Both are rate-limited per IP. There is no release endpoint: moves are done on the portal.
- **The L-PFR's own endpoints** for this (`/mgmt/v1`, ADR-0015):
  - `GET /mgmt/v1/license`: the state, `licenseId`, `product`, PIB, `activatedOn`,
    `dueOn`, `payBy`, `expiresAt`, time of the last renewal
  - `POST /mgmt/v1/license/refresh`: renews now
  - `POST /mgmt/v1/license/activate { key, pib }`: activation, also the step our ESIR does
    for a package
- **The partner portal** (PLANNING 48): the partner creates a customer and asks for a
  license (trial, or against an order) and gets the key for a new device, **approves or
  rejects pending requests from tills**, cancels a device and reissues a key, and sees each
  license's state, `dueOn`, trials ending soon, each device's place and till name, last
  renewal, version and the flags (duplicate, too many reissues). Which tier may enter payments, and who is billed for a
  cycle, is still PLANNING 48.
- **Postgres:**

  | Table | Holds |
  |---|---|
  | `customers` | PIB, name, address, email, contact person, partner |
  | `products` | What we sell (`ecrs-lpfr`, `ecrs-esir`, `ecrs-paket`, `esir-plus` plans), and the price per month and per year |
  | `orders` | Customer, `product`, type (new license / more months), months, licenses, status, created by |
  | `payments` | **Every payment, whatever way it came in** (below) |
  | `payment_allocations` | What a payment paid for: order and amount. One payment can pay several orders, or part of one |
  | `license_periods` | **Only paid cycles** (below) |
  | `licenses` | PIB, `product`, order (null for a trial), activated on, trial ends on, suspended at, revoked, grace until, reissue count |
  | `license_keys` | Key hash, license, PIB, issued by, issued at, dies at (24 h), taken at, cancelled at |
  | `devices` | License, key, part (`lpfr` / `esir`), company name, address, till name, renew token hash, platform, last reported version, last renewal at, last IP, flags |
  | `license_requests` | PIB, product, company name, address, till name, platform, created at, state (pending / approved / rejected / expired), key, approved by |
  | `license_moves` | Every cancel-and-reissue per license, for the 3-in-30-days rule |

- **Every payment is stored, whatever way it is entered** (manual now, bank import or card
  later):

  ```sql
  create table payments (
    id            uuid primary key,
    source        text not null,          -- manual | bank_import | card
    source_ref    text,                   -- bank reference, card transaction id
    amount        numeric(12,2) not null, -- a refund is a new row with a negative amount
    currency      text not null default 'RSD',
    paid_at       date not null,
    payer_pib     text,
    payer_name    text,
    payer_account text,
    reference     text,                   -- payment reference as written by the payer
    note          text,
    raw           jsonb,                  -- the original: form, bank line, webhook
    status        text not null,          -- matched | unmatched | refunded
    entered_by    uuid,                   -- support user, null for an import
    created_at    timestamptz not null default now(),
    unique (source, source_ref)           -- the same bank line or webhook only once
  );
  ```

  - Every payment is stored first, even without an order. Without a match it is
    `unmatched`, in "Check manually" in the back office.
  - **Never edited, never deleted.** A mistake or a refund is a new row with a negative
    amount.
  - `raw` keeps exactly what was entered or received.
- **Only paid cycles are stored. The next cycle is calculated, not stored:**

  ```sql
  create table license_periods (
    id           uuid primary key,
    license_id   uuid not null references licenses,
    payment_id   uuid not null references payments,
    anchor_on    date not null,   -- first day of the chain: gives the start day
    cycle_no     int  not null,   -- 1, 2, 3 … within the chain
    starts_on    date not null,
    due_on       date not null,   -- due date = the last valid day (inclusive)
    grace_days   int  not null,   -- 10, copied from the settings when paid
    cancelled_at timestamptz,     -- refund: never deleted
    created_at   timestamptz not null default now(),
    exclude using gist (license_id with =, daterange(starts_on, due_on, '[]') with &&)
      where (cancelled_at is null)
  );
  ```

  - Two cycles of one license can never overlap (needs the `btree_gist` extension).
  - **The due date of cycle `n`:**

    ```sql
    create function license_due_date(anchor date, n int) returns date
    language sql immutable as $$
      select case
        when extract(day from anchor) >= 29        -- start on 29–31: the last day of the month
          then (date_trunc('month', anchor) + (n + 1) * interval '1 month'
                - interval '1 day')::date
        else (date_trunc('month', anchor) + n * interval '1 month')::date
             + (extract(day from anchor)::int - 1)  -- start on 1–28: the same day
      end
    $$;
    ```

  - **When a payment is entered,** per license, with the license row locked:
    - **Paid by the last day to pay:** the chain continues. Same `anchor_on`, `cycle_no` + 1,
      `starts_on` = the last cycle's `due_on` + 1 day.
    - **Otherwise** (the first payment, or after a break): a new chain. `anchor_on` = the
      payment day, `cycle_no` = 1, `starts_on` = the payment day.
    - `due_on` = `license_due_date(anchor_on, cycle_no)`, repeated for every paid month.
  - **The state the server writes into the file** comes from a view over the last paid
    cycle: `dueOn` = its `due_on`, `payBy` = `due_on` + `grace_days`; `valid`, `expiring`
    (last 5 days), `overdue` (the 10 days) or `expired`. Without a paid cycle: `trial` until
    `trial_ends_on`, then `expired`. `suspended`, `duplicate` and `revoked` override them
    all. Nothing has to be kept up to date by a job.
  - Refund: the cycle gets `cancelled_at`, and the state is recalculated.
- **Back office, licenses screen:**
  - customers, orders and manual payment entry
  - licenses and keys: issue, cancel, reissue; devices with state, last renewal, version
  - flagged licenses (renewing from two places, too many reissues)
  - suspending and lifting a license
  - the settings: days to pay (10), warning days (5), trial days (7), license life (14 days),
    renewal (12 h), days without contact before the warning (7), key life (24 h), request
    life (7 days)
- **Stage A:** test builds use a test signing key, and the PIB comes from the simulated
  card (ADR-0017). Test licenses for the sandbox tills of the launch (PLANNING 49) are
  ordinary licenses on a test product with no price.

### The ESIR

Everything above applies to the ESIR too, with these differences:

| | L-PFR | ESIR |
|---|---|---|
| Where the PIB comes from | The PURS card in the L-PFR | The PFR it uses (the PIB in its receipts and certificate). It must match the license |
| Activation | Monitor: PIB + key, `POST <path>/license/activate` | The First start screen of the UI: PIB + key, sent to the ESIR core (`license.activate`), which activates through our backend (ADR-0020) and, for a package, passes them on to our L-PFR |
| Renewal | `POST <path>/license/renew` once a day | The same call, through the ESIR's normal connection to our backend (ADR-0006), at start and once a day |
| What stops after the 10 days | New receipts and the PIN | New sales and receipts: `pos-core` refuses the commands that issue a receipt |
| What keeps working | Audit to SUF, SUF commands, updates | Logging in, the 30-day electronic journal (required, guide П16), the reports and presek (ADR-0024), sending unsynced data to our backend, exports, updates, the license renewal |
| Error codes | The list above | The same codes, shown in the ESIR's problems list |

- **The ESIR is sold alone too** (decision 31 of the audits, taken 2026-12-20): with the
  V-PFR or a third-party L-PFR it needs only an `ecrs-esir` license. ADR-0020's "we don't
  sell the ESIR without our L-PFR" is corrected to "the default installation puts on both".
- **Plans can only add, never remove what the tax law requires.**
  - Everything the PURS guide requires of an approved ESIR is in every plan: receipts only
    through the PFR, every receipt type of our approval class, all payment types, the
    30-day journal, the catalog with import and export, barcode scanning, and tax rates only
    from the PFR (`doc/fiscalization-serbia/FLOW.md` §9).
  - PURS checks that the model in use matches the approved one (§7.10).
  - A plan may add only non-fiscal functions: several stores, the back office, reports
    beyond what's required, loyalty, integrations, more users.
  - Until PURS answers whether a plan may switch off a function of our approval class (for
    example advances), every plan includes the whole approved class.
- **The legal minimum is the ESIR's Rust core, the same on every device** (ADR-0002):
  - the fiscal flow and the PFR client, receipt types and payments
  - the 30-day journal, the catalog with import and export, barcodes, printing

  It is always on, whatever the plan. Only an unpaid license stops new receipts.
- **What the ESIR license includes:** the certified ESIR core and the UI. The UI has no
  license of its own (ADR-0020).
- **L-PFR Monitor is free.** It has no license and works only with our L-PFR.
- **Extra functions are in ESIR Plus** (ADR-0019, ADR-0020): one part with its own
  version and its own license.
- **The ESIR Plus license** (ADR-0019):
  - **Its own license, with one plan at a time.** The plan gives ESIR Plus its sub-name
    (ESIR Plus - Start, ESIR Plus - Pro, ESIR Plus - Biznis) and lists the functions it
    opens. It travels in the same license file as the ESIR's, as a `plus` section:

    ```json
    { "license": { "product": "ecrs-paket", "…": "…",
                   "plus": { "id": "biznis", "name": "Biznis",
                             "functions": ["calculations", "reports", "loyalty", "multi_store"],
                             "limits": { "stores": 3 },
                             "state": "valid", "dueOn": "…", "payBy": "…" } } }
    ```

  - **Rule-based:** what a plan contains comes from the license file, so it can change
    without a new ESIR Plus release.
  - **The same PIB and key as the ESIR license, with nothing to type.** Support or the
    partner adds or changes the plan after payment, and the next renewal brings it.
  - **The same due date as the ESIR:** a plan bought mid-cycle runs until the ESIR's next
    due date, and that first part is charged by days. After that it renews with the ESIR, so
    there is one due date and one invoice.
  - **Changing the plan:** up works at once, with the difference charged by days until the
    due date. Down takes effect from the next due date.
  - **Paid and stopped on its own,** with the same rules (5 days of warnings, 10 days to
    pay). If the ESIR license stops, ESIR Plus stops too.
  - **`scope` per plan:** `company` (all of the PIB's devices) or `device`.
  - **In the database:** `licenses.product` = `esir-plus`, with `parent_license_id`
    pointing to the ESIR license, and its plan.
  - **ESIR Plus decides access itself,** from the `plus` section: `access.check(function)`
    answers `Allowed` or `Denied { code: "PLUS_NO_LICENSE" }`, and every action checks
    again. The UI never reads the license, and the certified ESIR core doesn't either.
  - Functions on our backend are checked by the backend against the same plan.
- **One customer, several tills:** one invoice and one payment can extend several licenses.
  `payment_allocations` splits the payment between the orders.
- **Separate cycles:** each license has its own cycle and start day, unless support starts
  them on the same day. One `ecrs-paket` license has one cycle for both parts by nature.
- **Open question for PURS:** whether an approved ESIR may stop issuing receipts because of
  our license (the same question as for the L-PFR, PURS-QUESTIONS 5).

### Errors

The format is the one in ADR-0015 (`code`, `message`, `details`).

| Code | HTTP | When | Retry |
|---|---|---|---|
| `LICENSE_MISSING` | in the state | Not activated. Receipts are refused | partner: activate |
| `LICENSE_INVALID` | in the state | The license file is damaged or not signed by us | auto: renew, then support |
| `LICENSE_WRONG_COMPANY` | in the state | The card's (or the PFR's) PIB isn't the one in the license | manager: the right card, or partner |
| `LICENSE_EXPIRING` | in the state | 5 days or less of paid time left (`daysLeft`). Receipts work | manager: pay |
| `PAYMENT_OVERDUE` | in the state | The paid time ended, and these are the 10 grace days (`payBy`, `daysLeft`). Receipts work | manager: pay |
| `LICENSE_EXPIRED` | in the state | Not paid within the grace days, or the trial ended unpaid. New receipts stop | manager: pay |
| `LICENSE_SUSPENDED` | in the state | Suspended in the back office, whatever is paid. New receipts stop | manager: call the partner |
| `LICENSE_DUPLICATE` | in the state | This installation renewed with a token another installation already spent: a copy, or a restored image. New receipts stop | partner: cancel the wrong device, new key |
| `LICENSE_REVOKED` | in the state | Cancelled by the partner or revoked. Receipts continue until `graceUntil` (7 days), then stop | partner: new key, or support |
| `LICENSE_STALE` | in the state | No successful renewal for 14 days. New receipts stop | manager: internet; auto: hourly |
| `LICENSE_CHECK_FAILED` | in the state | No successful renewal for more than 7 days (`daysSince`, `expiresAt`). The stored file is used, and receipts work | auto: hourly, then manager: check the internet |
| `ACTIVATION_CODE_INVALID` | 422 | The key doesn't exist | partner: check the key |
| `ACTIVATION_CODE_WRONG_COMPANY` | 422 | The key belongs to another PIB | partner: check the PIB |
| `ACTIVATION_CODE_EXPIRED` | 422 | The key wasn't used within 24 hours | partner: issue a new key |
| `ACTIVATION_CODE_USED` | 422 | The key already activated a device | partner: cancel the old device and issue a new key |
| `ACTIVATION_CODE_BLOCKED` | 422 | The key was cancelled | partner: new key |
| `MOVE_LIMIT_REACHED` | 429 | More than 3 reissues of this license in 30 days | support |
| `ACTIVATION_RATE_LIMITED` | 429 | Too many wrong attempts from this IP | partner: wait |
| `ACTIVATION_UNREACHABLE` | 503 | Our server can't be reached during activation | partner: internet, retry |

## Consequences

- The installer can be public. Only a key from the partner activates it, and only for that
  company.
- No waiting: the partner issues the key on the portal and types it on the spot. Nothing is
  read from the device, and nothing is e-mailed.
- A store that pays late has 10 days before anything stops, and a short outage of our server
  never stops a store. A device that doesn't reach our server for 14 days stops.
- Plan changes, payments, longer periods, suspensions and cancellations need nothing on the
  device: the next renewal, within 12 hours, brings them.
- A customer can start on a trial the day the partner comes, and pay within the week.
- Reinstalls and new computers go through the partner, within 3 reissues in 30 days; a
  device is never stopped by a reinstall as long as the partner reissues the key.
- No TPM, no Keystore, no KMS: any PC or tablet can run it, and the server is simpler.
- **The price of reading nothing from the device:** a copied installation runs until its
  next renewal, at most 12 hours, when the spent renewal token gives it away, and the
  partner has to sort out which installation is the real one. A device restored from a disk
  image needs a new key for the same reason. Accepted (user's decision, 2026-12-20 and
  2026-12-21); the other vendors accept more.
- Costs: the portal for partners (keys, devices, flags), the back office screens for
  customers, orders and payments.
- Open questions:
  - for PURS: blocking receipts for our license reasons, `2400` for "not activated",
    importing audit packages from a broken computer, and test keys for their testing
    (PURS-QUESTIONS 5–7)
  - PLANNING 48: the partner tiers, who enters payments and who is billed

## Alternatives considered

- **Payments by PIB only:** the PIB is public and doesn't say what was paid for, or for
  which device.
- **A prepaid balance per PIB:** no orders, but an advance invoice for every payment, and a
  balance to manage.
- **The original model of this ADR (2026-11-30 to 2026-12-20): a signed license file bound
  to a device key in the TPM or Keystore, an activation code e-mailed after payment, offline
  activation by file, and a license that ran until `validUntil` + 10 days without any
  contact.** Dropped: the TPM requirement excluded PCs and VMs, the KMS and three signing
  keys were heavy, and it didn't fit sales through partners who activate on the spot. No
  other vendor on the market binds to hardware.
- **Self-registration: the device registers itself with the PIB it sees, and the partner
  approves it on the portal.** Nothing to type, but it leaves unclaimed devices on the
  server and the partner approves after the fact. The key issued first is the same amount
  of work for the partner and keeps the count explicit (user's decision, 2026-12-20).
- **Binding the ESIR to the card's JID to count tills:** fails when several ESIRs share one
  L-PFR, and it reads something from the device.

## Amendment 2026-12-20: the license lives on the server, a key per device

User's decisions, 2026-12-20, after comparing the market
(`answers/licensing-other-vendors.md`, `answers/teron-licensing.md`):

- The license is a record on our server, bound to the PIB. The device holds only the key
  and the current file.
- Three products: `ecrs-lpfr`, `ecrs-esir`, and `ecrs-paket` as **one** license for ESIR +
  L-PFR, the usual sale. One license = one till.
- The service partner asks for a license for a new device on the portal and gets a key,
  `XXXX-XXXX-XXXX-XXXXX`, letters case-sensitive, bound to the PIB, usable once, dead
  unused after a day. He types the PIB and the key; the device downloads the license and
  the key is marked taken.
- The license file lasts 14 days and is renewed every day, so every change is made on the
  server and the device needs nothing entered again.
- A reset or reinstall: the partner cancels the old device and asks for a new key on the
  basis of the old license.
- Nothing more is read from the device: no device key, no TPM, no fingerprint. The PIB is
  enough; copies are caught by the server.
- The ESIR is sold alone too (decision 31).

User's decisions, 2026-12-21:

- A trial license: the partner may activate without a payment, and the customer pays within
  the trial (7 days). The license file carries how long it is valid.
- Periods of 1, 3, 6 or 12 months, and every period starts on the day the key is used.
- A license can be suspended at any time, whatever is paid, and extended at any time; the
  device learns both at the next renewal, every 12 hours.
- Without contact with our server for a reasonable period, a warning that the till needs the
  internet. We want every till online, to sync its data for further services.
- The rotating renewal token, to catch a copy next to the original (proposed 2026-12-20,
  accepted 2026-12-21).
- Before the key the place is described in the app: PIB, company, exact address, and a till
  name we never check. The till may ask for the key itself from the app, or the partner types
  the key he got on the portal.

Our calls, marked in the text: the key lives 24 hours; the file is signed by the server;
the warning after 7 days and `LICENSE_STALE` with a stop after 14 days without contact (the
user named "a reasonable period"; without any stop a copy could hide from the server);
`duplicate` stops the second installation at once; paid time keeps running while suspended;
`ACTIVATION_CODE_EXPIRED` and `ACTIVATION_CODE_USED`; the revocation grace of 7 days, the
3-in-30-days limit and the whole payment model are kept from the original.

## Amendment 2026-12-27: serial numbers (decision 12, decided 2026-12-23)

- The licence server gives each device its serial number at activation: `E-nnnnnn` for an
  ESIR, `L-nnnnnn` for an L-PFR (at most 32 characters; the L-PFR's goes into the MRC). It is
  given once and never changes for that device. Before activation: `Nije aktivirano`.
- It is shown only in `O programu` and on the Monitor, never on a receipt.
