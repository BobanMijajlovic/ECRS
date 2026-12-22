# How our L-PFR works

This describes how our L-PFR (E-SDC) works, as designed. The design is still **Proposed**
(ADR-0015, ADR-0016, ADR-0017), and the parts we haven't confirmed are listed in §13.

Sources:
- the PURS guide v1.17 ([sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt](sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt)),
  cited like "13 П7" (section 13, requirement П7)
- the TaxCore help pages in [sources/taxcore-en/](sources/taxcore-en/), cited by page name

Related:
- [FLOW.md](FLOW.md): how the ESIR uses a PFR
- [ENDPOINTS.md](ENDPOINTS.md): every endpoint with its fields

---

## 1. What the L-PFR is

The L-PFR is the local fiscal processor:
- It takes a receipt from the ESIR.
- It calculates the taxes.
- It has the smart card sign the receipt.
- It stores the fiscal data and sends it to the Tax Administration (SUF) when there is
  internet.

It works offline.

It is **a separate product**, with its own install, version, updates and PURS approval
(ADR-0015). Any approved ESIR can use it, not only ours.

| The L-PFR does | The L-PFR doesn't |
|---|---|
| Validates receipts, calculates taxes, signs with the card | Keep the catalog, cart, prices or customers |
| Builds the receipt text (`journal`) and the QR code | Print. The ESIR prints exactly what it returns |
| Stores audit packages and sends them to SUF | Read or write the ESIR's database |
| Runs SUF commands (tax rates, URLs, proof of audit) | Store the PIN anywhere but RAM (18 П4) |
| Keeps an error log | Send events. It only answers requests |

```
 ESIR (ours or third-party)
   │  HTTP  /api/v3   (official, fiscal port)
   │  HTTPS /mgmt/v1  (ours, separate port, only for our L-PFR)
   ▼
 ┌──────────────────────── L-PFR ────────────────────────┐
 │  fiscal API  ·  receipt engine  ·  audit  ·  commands │
 │  fiscal.db  ·  log/  ·  updater  ·  own screen        │
 └──────┬─────────────────────────────────────┬──────────┘
        │ APDU (PC/SC, USB, BLE)              │ HTTPS /api/v3/sdc/*
        ▼                                     ▼
   card reader + smart card            SUF / TaxCore.API
```

## 2. Installing it

| Platform | Package | Runs as | Card reader |
|---|---|---|---|
| Android | Its own APK (`rs.ecrs.lpfr`). It is installed by the MDM or the Android dialog | Foreground service that starts on boot and is exempt from battery optimization | USB-C CCID reader, the terminal's built-in slot, or a BLE reader |
| Windows | MSI | Windows service | Any PC/SC (CCID) reader |
| Linux | `.deb` from our apt repository | systemd unit | Any PC/SC reader, through `pcscd` |

**L-PFR Monitor (Windows and Linux):** the L-PFR's own screen.
- A separate app with its own download (`/download/lpfr-monitor`), installer, version and
  updates.
- It shows the status, card, PIN, pairing code, activation and update acceptance.
- It talks to the service only over a local pipe or socket, and closing it never stops
  receipts.
- On Android, the screen is part of the L-PFR app. See ADR-0015.

**Where it runs:**
- **On the device (the default):** the L-PFR listens on `127.0.0.1`.
- **Per store:** one L-PFR on the store's LAN serves several ESIRs (guide p. 7). Use it only
  on a separate POS Wi-Fi or VLAN.

**First start:**
1. The L-PFR starts in the environment its build allows (§11).
2. It shows its own screen (L-PFR Monitor on Windows and Linux): version, card state, PIN
   state, internet state.
3. **Activation** (once; ADR-0018):
   1. Anyone can download and install. Without activation, receipts are refused (`2400`).
   2. L-PFR Monitor checks the reader, the card, disk space and internet.
   3. The service partner enters the PIB (read from the card if it is inserted) and the
      **key** he got on our portal for this device (`XXXX-XXXX-XXXX-XXXXX`, bound to the
      buyer's PIB, one use, dead after a day).
   4. Our server answers at once:
      - an unused key gets a license file (14 days, renewed every 12 hours; trial or paid)
      - a key for another company, a used or a dead key is refused
   5. Without internet there is no activation; the L-PFR needs the internet for SUF anyway.

   **Paid time:** monthly, valid through the customer's start day (a start on the 29th–31st:
   through the last day of every month), paid in advance if wanted, plus 10 days to pay after the due date before new
   receipts stop. A late payment doesn't move the cycle.

   **A new computer:**
   - If the old one still works, Monitor's "Move to a new computer" sends all audit data,
     then gives the license back. The same code then works on the new one.
   - If the old one is broken, the same code moves the license (at most 3 times in 30
     days). The old device gets 7 days of grace, then stops.
4. **Pairing with our ESIR:**
   1. The L-PFR's screen shows a 6-digit code. It is valid for 2 minutes and allows 5 tries.
   2. The manager enters it in the ESIR.
   3. The ESIR calls `POST /mgmt/v1/pairing` and receives a token.
   4. The ESIR pins the L-PFR's certificate.

A third-party ESIR doesn't pair. It only uses `/api/v3`.

## 3. Startup, every time

1. Open `fiscal.db` and the log folder, and check `fiscal.db`'s integrity. If the check
   fails, sign nothing (`FISCAL_STORE_DAMAGED`). Unfinished work from before a power loss is either
   finished or still queued (П15).
2. Check the card through the reader. Without a card, `/status` reports `1300`.
3. Read from the card's certificate (П8–П13):
   - the company's tax ID (PIB), the card ID (JID/UID), the company name and the address
   - the TaxCore URL (OID `1.3.6.1.4.1.49952.X.Y.5`). It is never hardcoded.
4. Wait for the PIN. `/status` reports `1500` until the cashier enters it through the ESIR
   (`POST /api/v3/pin`).
   - The PIN is kept in RAM only.
   - It stays valid until the card is removed or the L-PFR stops.
5. Sync the clock through NTP. The NTP server comes from SUF command 1.
6. If there is internet:
   1. Get a token (`GET /api/v3/sdc/token`, with the card's client certificate).
   2. Pull the initialization commands (`GET /api/v3/sdc/commands`).
   3. Start the background loops (§5).

## 4. Issuing a receipt

What the ESIR sends and gets back is in [FLOW.md §5](FLOW.md). Inside the L-PFR:

1. **Checks before signing:**
   - the card is present, the PIN was entered, the card isn't locked (`2210`)
   - the offline limits haven't been reached (§6)
   - the request is valid (`2800`–`2808`)
   - every tax label exists and is active, or was active at `referentDocumentDT` (2310, 18 П2)
2. **Taxes:** calculated from the current tax-rate group, rounded half-up to 4 decimals
   (*How SDC Calculates Taxes*).
3. **Signing:** the card signs the receipt (Sign Invoice APDU) and returns the signature,
   the counters and the internal data.
4. **The receipt text and QR code:**
   - the `journal` text, in the language from `Accept-Language`
   - the verification URL (base from SUF command 2) and the QR code
5. **The audit package:** built and encrypted (AES-256, with the key from
   `/api/v3/encryption-certificate`).
6. **Saved before answering:** the package, the journal entry and the `RequestId` are
   written in one SQLite transaction with `fsync` (13 П7).
7. **Answer:** `InvoiceResult` goes to the ESIR.
8. **Recovery:** `GET /api/v3/invoices/{RequestId}` returns the same result later, so an
   ESIR that timed out never signs twice.

Sending the package to SUF happens later, in the background. Receipts are never slowed down
by SUF (10 П7).

## 5. Talking to SUF (online)

Every call goes to the TaxCore URL from the certificate. Every call except `token` carries
`TaxCoreAuthenticationToken`.

| Loop | Call | How often |
|---|---|---|
| Token | `GET /api/v3/sdc/token` | At startup, and before the 8-hour token expires |
| Online status | `PUT /api/v3/sdc/status` with `true` | Every 1–5 minutes. Returns commands |
| Audit | `POST /api/v3/sdc/audit`, one package per call | As soon as there are packages and internet |
| Proof of audit | `POST /api/v3/sdc/audit-proof` (ARP from Start Audit APDU, `sum`, `limit`) | When needed, at most every 5 minutes |

**The answer to each audit package (`status`):**

| Status | The L-PFR |
|---|---|
| 4 (verified) | Deletes the package at once (*Submit Audit Package*) |
| 1 (server couldn't store it) | Sends it again later |
| anything else | Neither deletes nor resends it. It logs the error and shows it on its screen |

**Proof of audit:**
1. SUF checks the packages.
2. SUF sends command 5 (ForwardProofOfAudit).
3. The L-PFR passes it to the card with End Audit APDU.
4. This clears the card's unconfirmed amount, so `1400` and `2210` go away.

## 6. Working offline

- Receipts keep being signed and stored. Audit packages wait in `fiscal.db` with no time
  limit (15 П4).
- `/status` reports `0220` (no internet).
- **The card's limit:**
  - At 75% of the card's amount limit, the L-PFR reports `1400` / `auditRequired`.
  - At the limit, the card locks and the L-PFR reports `2210`. No receipts can be issued
    until an audit, internet or local, completes.
- **Storage:** at 90% full, the L-PFR reports `1100`.
- **The 5-day rule (Law čl. 8 st. 2):** every receipt must reach SUF "immediately once the
  connection is back, and at the latest within five days from the day that receipt was
  issued". So the limit is **the oldest undelivered receipt older than 5 days**, counted per
  receipt, not "5 days without internet". No proof of the outage is needed, and once the
  receipts are delivered a new offline period starts from zero (confirmed at a PURS webinar,
  per a cash-register technician, 2026-12-09). Missing the deadline is a fine (čl. 16:
  300.000 din for a company), not a lock.
- **Limits seen in another certified vendor's L-PFR** (Teron, not from an official source):
  - more than 5 days without internet (Teron seems to lock; the law doesn't ask for it)
  - the clock more than 15 minutes off the server
- **Local audit**, when there is no internet (guide 14):
  1. On request, the L-PFR writes to a USB drive or SD card:
     - `\<JID>\Audit\ARP.bin` (result of Begin Audit APDU)
     - `\<JID>\Audit\{JID}-{JID}-{n}.json` (the audit packages)
  2. It creates the folders if they don't exist (14 П2). It shows a message when the export
     starts and when it ends (14 П4).
  3. The taxpayer takes the drive to the TAP portal.
  4. TAP puts a `\<JID>\<JID>.commands` file on the drive, which includes the end-of-audit
     command.
  5. The L-PFR reads and runs those commands (13 П6, 14 П5).

## 7. SUF commands

SUF commands change data and settings, never the L-PFR program.

**Where commands come from:**
- the answer to `sdc/status`
- `sdc/commands`
- the answer to `sdc/audit`
- the `.commands` file from a local audit

**How the L-PFR processes them:**
1. Save them in `fiscal.db` as they arrive.
2. Run them one at a time, in the order of the array (*Commands*).
3. Record each `commandId` as done. A repeated command doesn't run twice.
4. Confirm each one:
   - online: `PUT /api/v3/sdc/commands/{commandId}` with `true` or `false`
   - offline: *Commands Execution Results* (`commandId`, `success`, `dateAndTime`), sent
     back through the drive
5. Every command must be processed (10 П5).

| Type | Command | What the L-PFR does |
|---|---|---|
| 0 | SetTaxRates | Saves every group, past and future, and switches at `validFrom`. On the same date, the higher `groupId` wins. Old groups are kept forever |
| 1 | SetTimeServerUrl | Changes the NTP server |
| 2 | SetVerificationUrl | Changes the base of the verification URL and QR code |
| 5 | ForwardProofOfAudit | Checks the format, then passes the proof to the card (End Audit APDU). If either fails, shows an error |
| 7 | SetTaxCoreConfiguration | Saves the configuration and endpoints (same shape as `/api/v3/configuration`) |
| 8 | ForwardSecureElementDirective | Passes the directive to the card |

A new tax rate is a command, not a new L-PFR version.

## 8. Local data

```mermaid
flowchart LR
  ESIR["ESIR<br/>(ours or third-party)"] -->|"/api/v3 receipt"| LPFR["L-PFR service<br/>PIN only in RAM"]
  LPFR <-->|APDU| CARD[("Smart card<br/>receipt counters, signing")]
  LPFR --> KS[("OS key store<br/>license key + renewal token")]
  LPFR --> LOG["log/ — one file per day<br/>90 days or 50 MB"]
  LPFR -->|"one transaction<br/>per receipt"| FDB

  subgraph FDB["fiscal.db (SQLite, full fsync)"]
    direction TB
    subgraph FIS["Fiscal data (guide) — emptied by a reset"]
      AP["Audit packages<br/>until SUF confirms"]
      JR["Journal + verification URL + InvoiceResult<br/>by RequestId, 30 days"]
      TR["Tax-rate groups<br/>forever"]
      CM["SUF commands<br/>+ executed IDs"]
      ST["SUF settings<br/>time of the last receipt"]
    end
    subgraph OUR["Our data — kept through a reset"]
      LI["License file<br/>last license check"]
      PA["Paired ESIRs<br/>token hashes"]
      VE["Last version, update result<br/>last server time"]
    end
  end

  AP -->|"online, within minutes"| SUF["SUF"]
  AP -.->|"backup while SUF is<br/>unreachable > 1 h"| BE["Our backend<br/>(can't read them)"]
  AP -.->|"backup, at least daily"| USB["USB drive / folder<br/>local audit format"]
```

| Store | Contents | Kept |
|---|---|---|
| `fiscal.db` | Audit packages | Until status 4, then deleted at once |
| | Journal, verification URL and `InvoiceResult`, by `RequestId` (for recovery) | 30 days, separate from the packages, never before the package is confirmed |
| | Tax-rate groups | Forever, including old ones (18 П2) |
| | Executed command IDs | Until confirmed, then a while longer, so no command runs twice |
| | Settings from SUF commands, time of the last receipt | Current value only |
| | Ours: license file, last license check, last server time, paired ESIRs (token hashes), last version and update result | Current value only, kept through a reset |
| `log/` (one file per day) | Error log in local time, exportable to USB or SD in a readable format | 90 days or 50 MB, whichever comes first, rolling. The guide's 30 days is optional (12 П4) |

- The log is kept apart so it can never take space from `fiscal.db`, and is cut first when space is low.
- `fiscal.db` uses SQLite with full `fsync` and survives power loss. The log is plain files: a lost last line after a power cut doesn't matter.
- The PIN is never stored. The ESIR never reads these stores.
- Uninstalling is refused while audit packages are unsent (ADR-0020).
- **Reset:** only after every audit package is confirmed (or a local audit while offline).
  It empties the fiscal tables and keeps our own data and the log. Otherwise
  `RESET_AUDIT_PENDING`.
- **Backup:** only the unsent audit packages, never the whole `fiscal.db`. While SUF is
  unreachable for more than 1 hour, each new package is copied to our backend (when
  reachable) and to a USB drive or folder, in the local audit format. A restore of an old
  `fiscal.db` would rerun commands and move the last receipt time back, so it never happens.
- **Damaged `fiscal.db`:** nothing is signed, readable packages are copied out, and
  support repairs it. It is never replaced with an empty one automatically.
- Details: ADR-0015, "Local data of the L-PFR".

## 9. Updating the L-PFR

Updates change the program. The L-PFR checks by itself, so it is updated with any ESIR.
Only PURS-approved versions are offered, and nothing installs without a manager's
acceptance (ADR-0015, ADR-0016).

1. **Check:**
   - At every start (after a random 0–30 minutes), then about every 24 hours.
   - The time of the last check is kept only in RAM.
   - It calls `GET https://<OUR_WEB>/<path>/lpfr/version`. The path isn't decided yet.
   - Same version: wait 24 hours.
   - Any failure (no internet, `404`, server error, no valid version): set a readable error
     and keep working. Retry every hour.
2. **New version:**
   - It checks our signature, `pursApproved`, the platform and "newer".
   - It checks the space: the package, plus a backup of the current version, plus at least
     10 days of fiscal data and log.
   - Not enough space: `NO_SPACE`, and it keeps working.
3. **Download** in the background (receipts and audit go first), then check the `sha256`
   from the signed manifest.
4. **Ready:** the package waits next to the current one. `GET /mgmt/v1/update` shows `ready`,
   and that is the flag the ESIR reads.
5. **Accept:**
   - A manager accepts in our ESIR or on the L-PFR's screen, now or tonight.
   - The install takes about 30 seconds without receipts.
6. **Backup and rollback:**
   - The previous version is always kept.
   - If the new one fails its self-test, or doesn't start within 5 minutes, the L-PFR goes
     back automatically.
   - A manager can also go back by hand (`POST /mgmt/v1/update/rollback`).
7. **Report:** the version, the result and any error go to
   `POST https://<OUR_WEB>/<path>/lpfr/report`.

Every error has a code (`NO_SPACE`, `VERSION_CHECK_UNREACHABLE`, `HASH_MISMATCH`, …). The
full list is in ADR-0015.

## 10. Security

- **`/api/v3`:**
  - It has no client authentication, by the official design, so access is limited by where
    it runs: `127.0.0.1`, dedicated POS devices, and an MDM allowlist on Android.
  - It exposes only the six official endpoints.
- **`/mgmt/v1`:** separate port, always HTTPS, a pairing token on every call except pairing.
- **The card:**
  - Only the L-PFR talks to it. There are no endpoints for it.
  - After too many wrong PINs, the card locks permanently (`2110`) and goes back to the
    Tax Administration.
- **Updates:**
  - Signed with our update key, which is separate from the Android APK key.
  - The L-PFR has two public keys built in, the current one and an offline backup.
- **Secrets:** the pairing token and the certificate pin are kept in the OS key store.

## 11. Environments and testing

| Environment | Allowed in | Talks to |
|---|---|---|
| `Simulator` | test builds only (`--features se-sim`, `rs.ecrs.lpfr.dev`) | `suf-sim` in Docker, with the card simulator |
| `Sandbox` | test and release builds | the PURS sandbox, with test cards |
| `Production` | release builds | the real SUF |

- The card's certificate decides the server.
- A release build contains no simulator and refuses a simulator certificate.
- The environment is always visible:
  - a banner on the L-PFR's screen
  - `environment` in `/mgmt/v1/version`
  - the log at every start
- **Stage A (now): the card is simulated (`se-sim`, ADR-0017),** together with the tax
  server (`suf-sim`). Stage B is the real PURS test card on the sandbox, and stage C is the
  SDC-Analyzer and the approval.
  - Every step in §3–§7 that touches the card runs against the simulator: PIN, signing,
    certificate, amount limit, Start/End Audit.
  - It keeps its state (counters, amount, PIN tries) across restarts, the same way a real
    card does.
  - Tests can remove the card, lock the PIN, fill the limit, or expire the certificate,
    through `/dev/card/*`, which exists only in test builds.
  - When the PURS test card arrives, the same scenarios run with a reader in `Sandbox`.
- The test setup (`suf-sim`, `lpfr-tester`, test levels) is in ADR-0017.

## 12. Codes the L-PFR reports

The full list is in [FLOW.md §11](FLOW.md). The ones the L-PFR itself produces most often:

| Code | When |
|---|---|
| `0210` / `0220` | Internet available / not available |
| `1100` | Storage 90% full |
| `1300` | No card, or the BLE reader disconnected |
| `1400` | 75% of the card's limit, audit needed |
| `1500` | PIN needed |
| `2100` / `2110` | Wrong PIN / card locked for good |
| `2210` | Card locked until an audit completes |
| `2220` / `2230` | Card communication failed / protocol mismatch |
| `2310` | Unknown or inactive tax label |
| `2400` | L-PFR not configured |
| `2809` | Card certificate expired |

## 13. Not confirmed yet

- **Docs we haven't saved:**
  - the card commands (APDU) and the PKI applet
  - the audit package format and encryption
  - the verification URL and QR code formats

  §4–§6 can't be implemented exactly without them.
- **Offline limits:** the 5 days are in the law, per receipt (§6). The 15 minutes of clock
  drift we only have from Teron, not from an official source.
- **The internal-memory rulebook** (Sl. glasnik RS 31/21, 99/21) may add rules for §8.
- **The user documentation must state** how many receipts the L-PFR can store offline
  (10 П6).
- **When audit packages are deleted:** *Submit Audit Package* says at status 4, but
  [FLOW.md §10](FLOW.md) says "only after a proof of audit". Confirm on the sandbox and fix
  the one that is wrong.
- **Questions for PURS:**
  - whether an external Bluetooth reader is accepted
  - whether PURS cards break out to SIM size
  - whether a fix that changes nothing visible needs re-approval
- **Checked against the real thing only once we have sandbox access and the SDC-Analyzer**
  (ADR-0017).
