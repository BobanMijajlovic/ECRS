# ADR-0015: ESIR and L-PFR as separate products, connected only through the PFR protocol

- Status: Accepted 2026-12-24. Amended 2026-12-17 (Monitor required, the till's status button, no push
  channel; no pairing, `/mgmt/v1` on localhost only). Amended 2026-12-21 (license endpoints
  follow ADR-0018: a key instead of a code, no release, no file import). Amended 2026-12-27
  (product file, serial number). Amended 2026-12-29 (the network address, audit packages kept
  until the proof of audit, the clock rule, the key for audit packages, local audit files)
- Date: 2026-11-29
- Refines: ADR-0011 (answers its open question "the choice of L-PFR")

## Context

We want a stable fiscal part that is built once and rarely changes, separate from the
business part (catalog, cart, money, database, sync, printing), which changes often.

The PURS guide v1.17 (`doc/fiscalization-serbia/sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt`)
draws the same boundary:

- ESIR and L-PFR are separate elements. **Each one is approved separately** and gets its
  own ID number (ИБ) (§3, p. 10).
- An integrated "ESIR + L-PFR in one product" option exists (p. 22 П4, p. 30 П3). Then any
  change risks re-approval of both.
- The L-PFR connects to the ESIR over Wi-Fi or Ethernet (p. 30, item 6).
- The L-PFR must:
  - work without internet (П1)
  - sign receipts and keep internal data using the secure element (smart card) (П2)
  - read the PIB, JID, company name and address from the card (П8–П13)
  - handle all SUF commands in order, with tax rates arriving through the Tax Rates
    Command (П5, П17, П24)
  - keep audit packages until it receives the proof of audit (П18–П21)
  - never slow down the ESIR (П20)
- PURS can revoke an approval when the technical guide changes (§2, p. 9), so "never
  changes" cannot be guaranteed. "Changes rarely" is the realistic goal.

## Decision

- **Two products** with separate versions, releases and PURS approvals:
  - **ESIR:** the UI plus the ESIR core (catalog, cart, money, database, sync, printing,
    devices, `pfr-client`).
  - **L-PFR:**
    - smart card (PC/SC / APDU, PKI applet), signing, fiscal journal
    - audit packages to SUF, SUF commands, tax rates
- **They are connected only over HTTP:** the official PFR protocol (`/api/v3/...`) for all
  fiscal work, plus our `/mgmt/v1` (below) for managing our own L-PFR. There are no
  in-process calls and no shared database.
- **`pfr-protocol` crate:** contains only the `/api/v3` request and response types and is
  the contract. Both products depend on it. It changes only when PURS changes the protocol.
- **A second protocol, ours: `/mgmt/v1`** (version, update, rollback, license, pairing),
  only for our L-PFR.
  - Its contract is a separate `lpfr-mgmt-protocol` crate and `lpfr-mgmt.openapi.yaml`, so
    `pfr-protocol` stays an exact copy of the official protocol.
  - It only grows: fields are added, never removed or renamed. A breaking change means
    `/mgmt/v2`, and the L-PFR keeps serving `/v1`.
  - `GET /mgmt/v1/version` returns the version and a capabilities list, and the ESIR uses
    only what is listed.
- **Compatibility:** the ESIR updates often and the L-PFR rarely.
  - Every ESIR version must work with every L-PFR version still in the field. CI tests a
    new ESIR against each of them.
  - For `/api/v3`, the ESIR reads `protocolVersion` from `/status` and warns if it doesn't
    support it.
- **One `pfr-client` for every PFR:** the ESIR talks the same way to our L-PFR, a
  third-party L-PFR and the V-PFR.
- **Request/response only.** The L-PFR sends no events. The ESIR core polls `/status` and
  `/attention` and turns the results into events for the UI.
- **Deployment: the L-PFR is installed once and updated only for an approved L-PFR version.**
  - **Android:**
    - Its own APK, with its own package name, signing key and version.
    - It runs as a foreground service: it starts on boot and is exempt from battery
      optimization.
    - It serves HTTP on `127.0.0.1`.
    - It has a small UI of its own showing status, the smart card and the PIN (П14).
    - The smart card is reached through a USB CCID reader or the terminal's built-in slot.
    - **On phones and tablets:** a small SIM-size USB-C reader dongle (e.g. ACS ACR39T) with
      the card in SIM format. A certified Serbian vendor (Teron) uses this for its phone
      L-PFR. To check: whether PURS cards break out to SIM size.
    - **Option: a Bluetooth (BLE) contact card reader,** for phones without USB OTG or when
      the port is needed for charging.
      - Candidate models: ACS ACR3901U-S1 (Android BLE EVK) and Feitian bR301BLE (its own
        SDK, iOS too). Both take full-size cards.
      - Rust does all the APDU work. A small Kotlin adapter per reader model passes the
        bytes through the vendor SDK (the ADR-0008 pattern).
      - A dropped connection is reported as `1300` (no card), and the PIN is asked again
        after reconnecting.
      - To check: PURS accepts an external Bluetooth reader (v1.17 p. 30, item 8 П3).
      - Spike: time to sign one receipt over BLE.
  - **Offline limits seen in a certified vendor's L-PFR** (doc.teron.rs). Find the official
    source before implementing:
    - fiscalization stops after more than 5 days without internet
    - fiscalization stops when the total of receipts not yet confirmed exceeds the maximum
      amount (likely the `sum`/`limit` of the proof of audit)
    - fiscalization stops when the clock deviates more than 15 minutes from the server
  - **Windows:** its own MSI that installs a Windows service. The smart card is reached
    through PC/SC.
  - **Linux:** its own `.deb` with a systemd unit. The smart card is reached through PC/SC
    (`pcscd`).
  - **L-PFR Monitor (`ecrs-lpfr-monitor`): the L-PFR's own screen on Windows and Linux,
    as a separate app.**
    - A service has no window (on Windows it runs in session 0), so the screen the guide
      requires (section 5, П14) is a separate desktop app with a tray icon. It is built with
      Tauri + React, like the ESIR desktop.
    - **It shows:**
      - status, card and PIN state, internet, audit and errors
      - the pairing code
      - activation, and update and rollback acceptance
      - the `SIMULATOR` / `SANDBOX` banner
    - **Downloaded and installed separately,** with its own MSI or `.deb`, its own version
      and its own updates.
    - It can be installed later, or reinstalled, without touching the service.
    - **It never touches the card or `fiscal.db`.** It only talks to the service, so
      closing it or a crash never affects receipts.
    - **It talks to the service over a local channel, not over the network:** a named pipe
      on Windows, a Unix socket on Linux.
      - Only users in the local group `ECRS LPFR Operators`, plus administrators, can open
        it.
      - Plain localhost HTTP would let any program read the pairing code.
      - The messages are the `/mgmt/v1` JSON, plus two that exist only for the Monitor:
        showing the pairing code, and acceptance given on the screen.
    - **It runs on the same machine as the service.** A Monitor for a per-store L-PFR on
      another machine is not covered yet.
    - **Compatibility:**
      - The Monitor reads `capabilities` from the service and uses only what is listed, so
        any Monitor version works with any service version still in the field.
      - CI tests the combinations.
    - **Updates:**
      - The service checks for and downloads Monitor updates, the same way as its own
        (`product=ecrs-lpfr-monitor`). It has the license key, the space check and the
        acceptance rules.
      - A Monitor update doesn't stop receipts. Only the window restarts.
    - **Open question:**
      - PURS may treat the screen as part of the approved L-PFR, because of П14.
      - If so, a Monitor update also needs approval, and the separate version only means
        a separate package.
      - Ask PURS before the first approval.
    - **Android:** one APK. The L-PFR's screen is part of the same app as the service.
  - **Per store, if that's preferred:**
    - The guide allows one PFR serving several ESIRs (p. 7, definition of ЕФУ).
    - One L-PFR on a small box or on one device on the LAN can serve all the store's tablets.
    - Tablets used away from the store need their own L-PFR on the device.
  - **The ESIR's connection to the PFR:** the PFR's URL is configurable
    (localhost, LAN address, third-party device or V-PFR).
  - **The ESIR's setup screen:**
    - It checks whether an L-PFR is reachable.
    - If none is, it offers to download ours.
  - **Update channels:**
    - The L-PFR has its own update manifest, separate from the ESIR's.
    - Its updates are limited to PURS-approved versions.
    - The ESIR's auto-update never includes the L-PFR.
- **Versions and updates of the L-PFR:**
  - **Its own version is built into the program.**
    - CI sets it from the release tag, `MAJOR.MINOR.PATCH`, compared as numbers.
    - It is reported in `GET /api/v3/status` (`softwareVersion`) and in
      `GET /mgmt/v1/version`.
    - `fiscal.db` keeps the version it last ran as. At startup:
      - built-in version higher: it was just updated, so run the migrations and the
        self-test
      - built-in version lower: it was rolled back
  - **The L-PFR checks for a new version itself, and the ESIR doesn't.** So it is updated
    with any ESIR, ours or third-party.
    - **Endpoint:** `GET https://<OUR_WEB>/<path>/lpfr/version?product=…&platform=…&installed=…`.
      `product` is `ecrs-lpfr` or `ecrs-lpfr-monitor`.
      The path isn't decided yet (ADR-0016).
    - **It answers with the current valid version for this device:** a signed manifest and
      a temporary download link.

      ```json
      { "updateAvailable": true,
        "manifest": { "product": "ecrs-lpfr", "platform": "android", "version": "1.3.0",
                      "protocolVersion": "…", "pursApproved": true, "sha256": "…",
                      "sizeMb": 45, "expiresAt": "…", "changes": ["…"], "deadline": null },
        "signature": "…",
        "downloadUrl": "https://… (temporary, about 1 hour, this device only)" }
      ```

  - **When it checks:**
    - At every start, after a random 0–30 minutes, so the devices of all stores don't call
      the server at the same moment.
    - The time of the last successful check is kept only in RAM. A restart checks again.
    - Same version: the next check is in 24 hours. The exact interval doesn't matter, but it
      checks at least once a day.
    - The check fails (no internet, server error, the endpoint doesn't exist, no valid
      version, an invalid answer):
      - Set a readable error (codes below).
      - Keep working normally.
      - Retry every hour.
    - **Nothing in the update process ever stops receipts,** except the install itself
      (about 30 seconds after acceptance).
  - **A new version exists:**
    1. **Check the answer:**
       - our signature on the manifest, with the two built-in update keys
       - `expiresAt`, `pursApproved`, the product and the platform
       - a version higher than the installed one
    2. **Check the space.** What is needed:
       - the new package
       - a backup of the current version
       - space for **at least 10 days** of fiscal data and log. This is 10 × the average
         daily growth of `fiscal.db` and the error log over the last 30 days, with a fixed
         minimum until there is enough history.

       If there isn't enough space, set `NO_SPACE` and keep working. Never delete fiscal
       data or the log to make room.
    3. **Download in the background** at low priority (10 П7):
       - receipts first, then audit packages to SUF, then the download
       - it resumes where it stopped after a lost connection or a restart
    4. **Check the file:** `sha256` from the signed manifest. A CRC isn't enough, because it
       only catches accidental damage, not a changed file. A bad file is deleted, and the
       error is `HASH_MISMATCH`.
    5. **Prepare the replacement:**
       - The package is stored next to the current one.
       - The state is `ready`, with the version, `changes` and `deadline`. This is the flag
         the ESIR reads (`GET /mgmt/v1/update`).
  - **Installing, only after a manager accepts:**
    - In our ESIR (`POST /mgmt/v1/update/apply`) or on the L-PFR's own screen. With a
      third-party ESIR, only on the L-PFR's own screen.
    - The screen shows:
      - the current and the new version, and what changed
      - that receipts are unavailable for about 30 seconds
      - the deadline, if PURS has set one
    - "Now", "Tonight" or "Later":
      - "Now" is refused while a request is in progress.
      - "Tonight" counts for that night only. If it doesn't run, the manager must accept
        again.
      - "Later" is always allowed, and the reminder comes back every day.
    - Nothing installs without acceptance: no automatic install, and no install started
      from the back office. On MDM-managed Android devices (ADR-0010), the MDM installs, but
      only after the acceptance.
  - **The previous version is always kept as a backup:**
    - On every install, the current package is kept as the backup, and only the backup
      before it is deleted.
    - **Automatic rollback:** if the new version fails its self-test, or doesn't start
      within 5 minutes, the backup is reinstalled.
    - **Manual rollback:** a manager can go back to the backup version
      (`POST /mgmt/v1/update/rollback`, or on the L-PFR's own screen), with the same
      acceptance as an install.
    - **The data stays readable by the previous version:**
      - migrations only add fields, and older versions ignore fields they don't know
      - CI tests every upgrade and every rollback
    - **Per platform:**
      - Windows: the kept MSI is reinstalled, and the installer allows going back one
        version.
      - Linux: the kept `.deb` is installed with `dpkg`.
      - Android doesn't install an APK with a lower `versionCode` over a higher one. Our
        proposal: CI builds each release's rollback package together with the release:
        - the previous version's code
        - a `versionCode` just above the new release's
        - for example, release `1.3.0` = code 130, rollback to `1.2.0` = code 131, and the
          next release = code 140

        To check: whether PURS accepts this rebuilt package as the approved version, plus a
        spike on a real device.
    - Going back further than the backup version isn't possible.
  - **A newer version arrives before the waiting one is installed:**
    - The server returns one target per device: the newest approved version, or a pinned
      one. There is no queue.
    - The waiting package is deleted, and the new one is prepared. The screen shows
      "current → newest", the changes of every skipped version, and the earliest deadline.
    - Acceptance is tied to one version. A "Tonight" acceptance for an older version is
      dropped.
    - No downgrades, except the rollback to the backup.
  - **The installed version loses its PURS approval:**
    - The ESIR and the L-PFR show a permanent warning with the date by which use must stop.
    - The back office marks the store as urgent.
    - The device is not blocked automatically (open question).
  - **Reporting:** after every check, install, rollback or error, the L-PFR sends its
    version and the result to `POST https://<OUR_WEB>/<path>/lpfr/report` (ADR-0016). When
    offline, it sends them later.
- **The management endpoints** (`/mgmt/v1`, on its own port, HTTPS, separate from
  `/api/v3`, so the fiscal protocol stays unchanged):

  | Endpoint | Auth | Does |
  |---|---|---|
  | `POST /mgmt/v1/pairing { code }` | 6-digit code | Returns the token. The ESIR pins the L-PFR's certificate |
  | `GET /mgmt/v1/version` | token | `version`, `platform`, `protocolVersion`, `environment`, `buildSha256`, `capabilities` |
  | `GET /mgmt/v1/license` | token | License state (trial, valid, missing, or the error), `licenseId`, `product`, company tax ID, `activatedOn`, `dueOn`, `payBy`, time of the last renewal (ADR-0018) |
  | `POST /mgmt/v1/license/activate { key, pib }` | token | Activation with the partner's key; for a package, our ESIR passes on the key it was given (ADR-0018) |
  | `POST /mgmt/v1/license/refresh` | token | Renews the license from our server now, e.g. right after a payment |
  | `GET /mgmt/v1/problems` | token | Every active problem as a list (below) |
  | `GET /mgmt/v1/update` | token | Update state, available version, `changes`, `deadline`, backup version, time of the last check, last error, result of the last update |
  | `POST /mgmt/v1/update/check` | token | Checks now instead of waiting |
  | `POST /mgmt/v1/update/apply { version, when, acceptance }` | token | Installs the `ready` version. `when` is `now` or `tonight`. `acceptance` is who, role and when |
  | `POST /mgmt/v1/update/rollback { acceptance }` | token | Goes back to the backup version |
  | `DELETE /mgmt/v1/update` | token | Deletes the waiting package and cancels a scheduled install |
  | `GET /mgmt/v1/audit` | token | Unsent audit packages (count, oldest, size) and the last backup copy (where, when, result) |
  | `POST /mgmt/v1/audit/backup { folder }` | token | Sets the backup folder and copies the unsent packages now |
  | `POST /mgmt/v1/reset { acceptance, reason }` | token | Empties the fiscal data once every audit package is confirmed (Local data, Reset) |

  - **Update state:**
    - `idle` → `downloading { percent }` → `ready { version }` → `scheduled { window }`
      (only for `tonight`) → `installing` → `idle` with the new version
    - or `rolledBack { error }`
    - other failures appear as `failed { error }`
  - **The last result survives the restart.** `lastResult { from, to, ok | rolledBack }`.
    The ESIR polls it and `/api/v3/status` until the new version answers.
  - **Pairing, once at setup:**
    1. The L-PFR's own screen shows a 6-digit code.
    2. The manager enters it in the ESIR.
    3. The ESIR receives the token and keeps it in its encrypted database.
  - `/api/v3` stays protected by the smart card's PIN, as the official protocol defines.
- **All active problems are a list, not one error:** `GET /mgmt/v1/problems`.

  ```json
  { "problems": [
      { "code": "LICENSE_EXPIRED", "severity": "blocking", "area": "license",
        "since": "2027-04-22T22:00:00Z", "message": "…", "details": { … } },
      { "code": "LICENSE_CHECK_FAILED", "severity": "warning", "area": "connection",
        "since": "2027-04-21T08:00:00Z", "message": "…", "details": { "hoursSince": 31 } },
      { "code": "NO_SPACE", "severity": "warning", "area": "update",
        "since": "2027-04-20T03:10:00Z", "message": "…", "details": { "neededMb": 120 } } ] }
  ```

  - **`severity`:**
    - `blocking`: receipts are refused because of it
    - `warning`: receipts work, but someone must act
    - `info`: for the record only
  - **`area`:** `license`, `update`, `connection`, `card`, `storage`, `pairing`.
  - **Sorted** with `blocking` first, then by `since`.
  - **One entry per code.** A repeated problem keeps its first `since`.
  - **Gone when solved:** an entry disappears as soon as its cause is gone, and every start
    and end is written to the error log.
  - **Who shows it:**
    - Monitor shows the whole list.
    - Our ESIR shows the first `blocking` one prominently, and the rest in a list.
    - The daily `report` to our server sends the list too, so the back office sees every
      device's problems.
  - The update and license states still carry their own last error. The list is the one
    place where everything is shown together.
- **Errors use one format** in every error response, in the list, and in the update or
  license state:

  ```json
  { "code": "NO_SPACE", "message": "Not enough disk space for the update",
    "details": { "neededMb": 120, "freeMb": 40 } }
  ```

  - The ESIR decides what to do and what to show by `code`. `message` is English text for
    logs only. `details` depends on the code.
  - Codes are text, so they can't be confused with the official 4-digit codes of `/api/v3`.
  - The list only grows. An unknown code is shown with its `message`.
  - **Retry column:**
    - **auto:** the next check or the hourly retry repeats it by itself
    - **manager:** the manager has to do something
    - **support:** we have to step in. The back office marks the store as urgent, once the
      report reaches it

  **Errors from the L-PFR:**

  | Code | HTTP | When | Retry |
  |---|---|---|---|
  | *Pairing and access* | | | |
  | `UNAUTHORIZED` | 401 | Missing or wrong pairing token | manager: pair again |
  | `PAIRING_CODE_INVALID` | 400 | Wrong code | manager |
  | `PAIRING_CODE_EXPIRED` | 410 | Code older than 2 minutes | manager: new code |
  | `PAIRING_LOCKED` | 429 | 5 failed attempts | manager: new code on the L-PFR's screen |
  | `INVALID_REQUEST` | 400 | Malformed body or missing fields | support (bug) |
  | *License* | | see ADR-0018 | |
  | *Checking for a version* | | | |
  | `VERSION_CHECK_UNREACHABLE` | in the state | No internet, DNS error or timeout | auto: hourly |
  | `VERSION_CHECK_NOT_FOUND` | in the state | The endpoint doesn't exist (404) | auto, then support |
  | `VERSION_CHECK_FAILED` | in the state | The server answered with an error (`httpStatus`) | auto, then support |
  | `VERSION_CHECK_UNAUTHORIZED` | in the state | Our server rejected this device (401 or 403, e.g. revoked) | support |
  | `NO_VALID_VERSION` | in the state | The server has no valid version for this platform | auto, then support |
  | `VERSION_RESPONSE_INVALID` | in the state | The answer is malformed or misses a field | support |
  | `BAD_SIGNATURE` | in the state | The manifest isn't signed by one of our built-in keys | support (possible attack) |
  | `MANIFEST_EXPIRED` | in the state | Past `expiresAt` | auto |
  | `NOT_APPROVED` | in the state | `pursApproved` isn't `true` | support |
  | `WRONG_PLATFORM` | in the state | For another product or platform | support |
  | *Download* | | | |
  | `NO_SPACE` | in the state | Not enough space for the package, the backup and 10 days of data (`neededMb`, `freeMb`) | manager: free up space |
  | `DOWNLOAD_UNREACHABLE` | in the state | No internet, DNS or connection error | auto |
  | `DOWNLOAD_LINK_EXPIRED` | in the state | The temporary link expired | auto: the next check gives a new one |
  | `PACKAGE_NOT_FOUND` | in the state | The version is offered, but its file isn't on the download server (404) | auto, then support: our release is broken |
  | `DOWNLOAD_FAILED` | in the state | The download server answered with another error (`httpStatus`) | auto, then support |
  | `HASH_MISMATCH` | in the state | The file doesn't match `sha256`. It is deleted | auto, then support |
  | `STORAGE_ERROR` | in the state | The file can't be written (permissions, disk error) | support |
  | *Install and rollback* | | | |
  | `NOT_READY` | 409 | `apply` for a version that isn't `ready` | auto |
  | `BUSY` | 409 | `apply` or `rollback` with `now` while a request is in progress | manager: try again |
  | `ACCEPTANCE_MISSING` | 400 | `apply` or `rollback` without the manager's acceptance | support (bug) |
  | `INSTALL_WINDOW_MISSED` | in the state | `tonight` didn't run (device off). The acceptance is dropped | manager: accept again |
  | `INSTALL_NOT_ALLOWED` | in the state | Android: the MDM agent is unreachable, or install permission is missing | support |
  | `INSTALL_DECLINED` | in the state | Android: the install dialog was cancelled | manager: accept again |
  | `INSTALL_FAILED` | in the state | The installer failed (`reason`). The old version keeps running | auto, then support |
  | `SELF_TEST_FAILED` | in `rolledBack` | The new version failed its self-test and was rolled back (`reason`) | support |
  | `ROLLBACK_NOT_AVAILABLE` | 409 | There is no backup version | none |
  | `ROLLBACK_FAILED` | can't be returned | The rollback failed too. The L-PFR may be down | support: urgent, see below |
  | *Reset, backup and storage* | | | |
  | `RESET_AUDIT_PENDING` | 409 | A reset while audit packages are unsent or unconfirmed (`unsent`, `oldest`) | manager: wait, or do a local audit |
  | `AUDIT_BACKUP_FAILED` | in the problems | The copy of unsent audit packages failed (`reason`: folder missing, full, drive removed) | manager: check the drive or folder |
  | `FISCAL_STORE_DAMAGED` | in the problems, blocking | The integrity check of `fiscal.db` failed. Nothing is signed | support: urgent |
  | `INTERNAL` | 500 | Anything else | support |

  **Errors from the ESIR core** (in the `LpfrUpdateState` event, same format):

  | Code | When | Retry |
  |---|---|---|
  | `LPFR_UNREACHABLE` | `/mgmt/v1` doesn't answer (the L-PFR isn't running, or wrong address) | auto, then manager: check the L-PFR |
  | `LPFR_NOT_PAIRED` | No pairing token stored | manager: pair |
  | `LPFR_CERT_MISMATCH` | The L-PFR's certificate isn't the pinned one (reinstalled, or a fake) | manager: pair again |
  | `LPFR_NOT_OURS` | `make` in `/status` isn't ours. Third-party L-PFRs aren't updated | none |
  | `LPFR_VERSION_UNREADABLE` | `/mgmt/v1/version` or `/status` gives no valid version | auto, then support |
  | `LPFR_MGMT_UNSUPPORTED` | The L-PFR lacks a capability the ESIR needs | support |
  | `NOT_MANAGER` | Someone other than a manager tried to install or roll back | manager |
  | `RECEIPT_OPEN` | "Now" while a receipt is open | manager: finish the receipt |
  | `UPDATE_TIMEOUT` | The L-PFR didn't answer within 5 minutes of `apply` or `rollback` | support |
  | `VERSION_MISMATCH` | The L-PFR answers, but with a different version than expected | support |

  - `ROLLBACK_FAILED`: the L-PFR can't report it, because it may not be running. The ESIR
    sees `UPDATE_TIMEOUT` or `LPFR_UNREACHABLE`. The L-PFR writes `ROLLBACK_FAILED` to its
    log, and its own screen shows it at the next start.
- **The L-PFR works only with a valid license**, bound to the company's PIB, renewed from
  our server every 12 hours, with trial or paid time. Keys, payments, reissues, suspension
  and revocation are in **ADR-0018**.
- **Who can trigger it from our ESIR:**
  - The UI never calls the L-PFR directly. It sends `pos-core` commands:
    - `check_lpfr_update()`
    - `start_lpfr_update(version)` (no `Tonight`, amendment 2026-12-21)
    - `rollback_lpfr()`
    - `activate_lpfr(key, pib)`
  - It shows the state from the `LpfrUpdateState` event, which the core fills by polling
    `GET /mgmt/v1/update` and `GET /mgmt/v1/license`.
  - The core enforces the rules:
    - only a manager can install, roll back or activate
    - "Now" is refused while a receipt is open
    - a warning that receipts are unavailable for about 30 seconds
- **Third-party L-PFRs:**
  - The ESIR only reads their version.
  - It warns if their `protocolVersion` isn't supported.
  - It never updates them, because that is their vendor's job.
- **One installation puts on the L-PFR, Monitor, the ESIR core and our UI together**
  (ADR-0020, "One installation"). They stay separate packages with separate versions.
  "L-PFR only" is one of the installer's choices.
- **Local data of the L-PFR** (guide v1.17, p. 31–35):
  - `fiscal.db`, the fiscal data (from the guide):
    - audit packages: saved before the response goes back to the ESIR, kept until the proof
      of audit (13 П7, 15 П4, П18, П21)
    - the journal text, the verification URL and the whole `InvoiceResult`, by `RequestId`.
      The guide only says the L-PFR creates them (16 П7) and sends them to the ESIR (П8).
      We keep them so `GET /api/v3/invoices/{RequestId}` gives an ESIR that timed out or
      crashed the same answer, and a receipt is never signed twice
    - all tax-rate groups including history and future ones (П17, 18 П2)
    - SUF commands as they arrive, and which ones were executed (11 П2, П24)
    - settings from SUF commands, and the time of the last receipt (11 П3)
  - `fiscal.db`, our own data (not in the guide), in separate tables:
    - the key, the renewal token, the license file and the time of the last renewal
      (ADR-0018)
    - the last server time seen, so `now` never goes backwards (ADR-0018)
    - the paired ESIRs, as a hash of each pairing token
    - the version it last ran as, and the last update result
  - **Never in `fiscal.db`:** the PIN (RAM only, below), the receipt counters (on the
    card), the license key and renewal token (OS key store), the error log (its own files).
  - **The error log is plain files, not a database:** one file per day in local time
    (`log/2026-12-01.jsonl`), written in order (12 П1–П2).
    - It is written once and only read on export, and losing the last line in a power cut
      doesn't matter, so a database adds nothing.
    - The readable export to USB/SD (П3) is a copy of the files, plus a readable text
      version of the same lines.
    - A repeated error is counted rather than written again each time ("card not found
      ×120, 10:02–10:04").
    - It is kept apart from `fiscal.db`, in its own folder with its own size limit, so it
      can never take space from the fiscal data (П5). When space is low, the log is cut
      first.
  - **`fiscal.db` is a database, the error log is files.** The rule:

    | Data | A lost or half-written record costs | Where |
    |---|---|---|
    | Audit packages, the journal and result by `RequestId`, commands, the time of the last receipt | a receipt signed twice, or one SUF never gets | `fiscal.db`: SQLite, one transaction per receipt with full `fsync`, survives power loss (П15) |
    | Error log | a missing line | files |

    - The audit package and the result are written in the same transaction. With a file
      next to the database, a power cut between the two writes could leave an audit package
      without a result (the ESIR gets 404 and signs again: two receipts) or a result without
      an audit package (a receipt SUF never gets).
    - Lookup by `RequestId` is one indexed query, not a search through 30,000–100,000 small
      files.
  - **The PIN is never stored, only kept in RAM.** After a restart the cashier enters it
    again (18 П4).
  - **Retention:**

    | Data | Kept |
    |---|---|
    | Audit packages | Until SUF confirms them (status 4 or proof of audit), then deleted at once. While offline, without a time limit. (Law on Fiscalization: "until the moment of transfer"; 15 П4) |
    | Journal and result by `RequestId` | 30 days from signing (an assumption), separate from the audit package, and never before the package is confirmed. Online, SUF confirms within minutes, and an ESIR that crashed and starts an hour later must still find its answer |
    | Tax-rate groups | Forever (for the life of this fiscal store, see Reset), including old ones (18 П2) |
    | Executed command IDs | Until confirmed, then a while longer so no command runs twice |
    | Settings, time of the last receipt | Only the current value |
    | Our own data (license, pairing, version, last server time) | Only the current value. Kept through a reset |
    | Error log | Rolling: files older than 90 days are deleted at start and at midnight. If the folder goes over 50 MB (an assumption) first, the oldest days are deleted until it is under, with a warning that the log covers fewer than 90 days. The guide's 30 days (12 П4) is optional, and 90 covers it. Nothing is kept forever |

  - Open: read the rulebook on internal memory (Sl. glasnik RS 31/21, 99/21) for any extra
    rule.
  - **Reset (start again with empty fiscal data):** only a manager, with acceptance (who,
    when, why), and logged. For example, the device goes to another taxpayer, or support
    asks for it (`POST /mgmt/v1/reset`).
    1. The L-PFR sends every unsent audit package to SUF at once.
    2. It waits until SUF has confirmed every one (status 4 or proof of audit).
    3. Offline: the manager does a local audit to USB instead, and the reset waits for the
       proof of audit.
    4. Only then are the fiscal tables emptied, and the L-PFR starts as on day one. SUF
       sends the tax rates, settings and commands again.
    5. Anything still unsent or unconfirmed: refused with `RESET_AUDIT_PENDING`, the same
       rule as uninstalling (ADR-0020).

    | Kept through a reset | Deleted |
    |---|---|
    | the license, the paired ESIRs, the version and last update result, the last server time, and the error log (the reset is written to it) | audit packages (only once confirmed), journal and results, tax-rate groups, SUF settings and commands, the time of the last receipt |

    - The receipt counters are on the card, so a reset never touches them.
    - The error log never goes to SUF. Support gets it only in the support bundle, when the
      manager sends it.
    - Android "Clear data" is a reset that skips all of this. The MDM blocks clearing data
      and uninstalling for the L-PFR (ADR-0010). Without an MDM, this is an accepted risk.
  - **Backup: only the unsent audit packages, never the whole `fiscal.db`.**
    - Everything else can be rebuilt: the ESIR has its own journal (ADR-0011), SUF sends
      the tax rates, settings and commands again, our server sends the license again,
      pairing takes 2 minutes, and the counters are on the card.
    - **The whole database is never restored.** An old copy would run executed commands
      again, move the time of the last receipt back and bring back old `RequestId` results,
      and the receipts signed after the copy would still be missing.
    - **When packages wait** (SUF unreachable for more than 1 hour, an assumption), the
      L-PFR copies every new unsent package as soon as it is created:
      - to our backend, whenever our server is reachable while SUF isn't. The packages are
        already encrypted for SUF, so we only hold them and can't read them
        (PURS-QUESTIONS.md, question 14)
      - to a USB drive or folder the manager chooses, at least daily, in the local audit
        format (`\<JID>\Audit\{JID}-{JID}-{n}.json`)
    - The copies are deleted once SUF confirms the packages.
    - **If the PC dies:** the card goes into the new PC, and the new L-PFR imports the
      copies and sends them, or they reach SUF through a local audit at TAP
      (PURS-QUESTIONS.md, question 11).
    - A failed copy (the USB drive removed, the folder full or missing) is
      `AUDIT_BACKUP_FAILED`, a warning on Monitor and in the ESIR. It never stops receipts.
  - **A damaged `fiscal.db`:**
    1. An integrity check runs at every start.
    2. On failure, the L-PFR signs nothing (`FISCAL_STORE_DAMAGED`, blocking).
    3. It copies every readable audit package to the backup folder and to our backend.
    4. Support repairs it. It never starts a new, empty `fiscal.db` by itself, because that
       would hide the problem.
  - The ESIR never reads these stores. It has its own database (ADR-0005).
- **Security:**
  - **The ESIR opens no port.** It is only a client, so nothing can connect to it.
  - **`/api/v3` has no client authentication, by the official design.**
    - "E-SDC does not require client authentication" (TaxCore, Verify PIN).
    - It is plain HTTP.
    - The PIN stays valid until the card is removed or the L-PFR is switched off.
    - Once the PIN is entered, any local client can issue receipts. We limit who can reach it:
      - The L-PFR binds to `127.0.0.1` by default.
      - Devices are dedicated POS devices with only our apps (kiosk mode or an MDM allowlist).
      - Per-store LAN mode only on a separate POS Wi-Fi or VLAN, with the L-PFR's firewall
        allowing only paired ESIR addresses.
  - **Accepted risk: we don't restrict which local app calls `/api/v3`.**
    - This is the official design, and every L-PFR on the market works this way.
    - On Android, the MDM in device-owner mode (ADR-0010) decides which apps can exist on
      the tablet, so a foreign app is unlikely.
    - Anything a foreign app issued would still be signed and reported to SUF, so it is
      visible.
    - On Windows and Linux the same risk remains, so POS PCs should be used only as POS
      machines.
    - One transport only: HTTP.
  - **Android signing key:** every APK must be signed. Updates install only over an app
    signed with the same key, and Google verification is not involved.
    - It is kept in CI secrets or a hardware key, with two offline backups.
    - Losing it means installed apps can never be updated, and uninstalling the L-PFR
      deletes its fiscal journal.
    - If it leaks, we rotate it with APK signature scheme v3.
    - Customers, including pilots, only ever get release-signed builds.
    - Test builds use their own package names (`rs.ecrs.esir.dev`, `rs.ecrs.lpfr.dev`).
      A build with another key over a customer's install would force an uninstall, and
      uninstalling the L-PFR deletes its journal.
  - **`/mgmt/v1` is on a separate port** from `/api/v3`.
    - The fiscal port serves only the six official endpoints (`doc/fiscalization-serbia/ENDPOINTS.md`, group A).
    - PURS's L-PFR tests see nothing extra.
  - **`/mgmt/v1` is always HTTPS,** even on localhost.
    - The L-PFR's self-signed certificate is pinned by the ESIR during pairing.
    - The pairing code expires after 2 minutes and allows at most 5 attempts.
    - The code is shown only on the L-PFR's own screen.
  - **The L-PFR enforces acceptance itself.** `apply` and `rollback` must carry the
    manager's acceptance (who, when, version), and the L-PFR logs it. Without it, they are
    refused.
  - **Secrets on the device:**
    - The license key and the renewal token are kept in the OS key store (Android Keystore,
      Windows DPAPI, Linux Secret Service), never in plain files (ADR-0018).
  - **Calls to our server** carry the PIB, the key and the renewal token, and the server
    knows the device from its activation. The download links are temporary and work for
    that device only (ADR-0016).
  - **Three separate keys:** the update key (CI), the license signing key (on our server,
    ADR-0018) and the Android APK key. A leak of one doesn't give the others.
  - **Update signing:**
    - The L-PFR has two public keys built in: the current one and a backup kept offline,
      so a leaked key can be replaced.
    - The update manifest is signed and has an expiry date, so a stale manifest is rejected.
    - The update package isn't encrypted. The signature and the hash protect it, and it
      must never contain secrets.
  - **It checks itself at startup:**
    - Android: its own APK is signed with our key.
    - Windows: its binaries are signed (Authenticode).
    - Linux: the hashes of its own files.

    On a mismatch it refuses to start.
  - **`fiscal.db` isn't encrypted as a whole.**
    - A lost key would make unsent audit packages unreadable, and that is a legal problem.
    - The audit packages are already encrypted and signed by the card.
    - The OS protects the files: Android's app storage, and the service account on Windows
      and Linux.
    - Revisit if the internal-memory rulebook requires encryption at rest.
  - **"Strict mode" (a token on `/api/v3`) is dropped** (user's decision, 2026-12-17): no
    vendor found protects `/api/v3` with anything but the network, and we add no step for the
    serviser. PURS question 12 is removed.
- **Order of work:**
  - First: the ESIR, working with third-party L-PFRs and the V-PFR.
  - Later: our own L-PFR, as a separate project. The ESIR needs no change, because the
    protocol is the same.

## Amendment 2026-12-17: L-PFR Monitor is required, and how the till reaches it

User's decisions, 2026-12-17. Sources:
[lpfr-status-display.md](../fiscalization-serbia/answers/lpfr-status-display.md),
[esir-lpfr-status-polling.md](../fiscalization-serbia/answers/esir-lpfr-status-polling.md).

- **The L-PFR must show its own status, so Monitor is part of the L-PFR product, not an
  extra.** Guide v1.17, questionnaire item 5: „Л-ПФР мора да приказује статус уређаја,
  информације везане за рад паметне картице и процесе које извршава“, by a LED, a screen,
  notifications in an application, or another solution; 10 П14 (its own user interface:
  functional or not), 16 П9 (errors, e.g. `1300`), 14 П4 (local audit start and end),
  12 П1–П3 and П5 (error log, export to USB or SD): all Обавезно. A headless service that only
  returns `/status` JSON does not meet „мора да приказује“. No ESIR item asks for a display of
  the PFR's status: the ESIR's mirror is our addition, never a replacement. Open with PURS:
  question 2 (Monitor's versions and the approval) and question 38 (an ESIR display instead
  of the L-PFR's own).
- **Android:** the L-PFR is a foreground service and has a permanent notification anyway. Its
  small icon changes with the state (green: works; yellow: warning; red: error, no receipts),
  its text says the state or the reason, and a tap opens the L-PFR's own screen. That is the
  guide's "notifications in an application" (item 5 П3). The screen stays inside the L-PFR
  APK (above). No floating icon drawn over the ESIR.
- **Windows and Linux:** Monitor with a tray icon in the same three colours (above).
- **The till shows the same state itself,** because the ESIR runs full screen on every
  platform and hides the tray and the status bar: the status button on Prodaja is that icon
  (green, yellow or red, from the `/status` polling, ADR-0011 amendment 2026-12-17) and opens
  the status dialog. No second icon next to Podešavanja and no L-PFR button in any header
  (ADR-0011, 2026-12-16).
- **`OTVORI L-PFR` in the status dialog,** only when the L-PFR is ours (`make` in `/status`):
  on Android it opens the L-PFR app's screen (an intent; the L-PFR package is on the kiosk
  allow-list), on Windows and Linux it opens Monitor. With a third-party L-PFR there is no
  button; the line „Pogledaj na njegovom ekranu“ (ADR-0011, F-04) stays.
- **No push channel from the L-PFR.** "Request/response only" above stands: the ESIR core
  polls (ADR-0011 amendment 2026-12-17).
- **Monitor stays as simple as it can** (user's wish): one screen, no tabs, 400×680 (a tray
  window on Windows and Linux, the whole screen on an Android phone). Boards: canvas page
  „L-PFR Monitor“ (`PC-Monitor.dc.html`, `S9-Monitor-*`).
  - **State strip:** a dot and a word, green `RADI`, yellow `UPOZORENJE`, red `NE RADI`; a
    `SANDBOX` chip in the sandbox; under it one reason line only when not green, the
    ADR-0011 banner text with the code at the end, e.g. `Kartica je zaključana zbog pogrešnih
    PIN-ova. Zatraži novu karticu od Poreske uprave. (2110)`; for `1500`: `Unesi PIN kartice
    da L-PFR izdaje račune. (1500)`.
  - **Card `Stanje`:** `Kartica` (JID, firm, PIB; second line `PIN unet` / `PIN potreban` /
    `zaključana` and `ističe <date>`), `Poreska uprava` (`povezan · 0 neposlatih` or `nije
    povezan · 7 neposlatih, najstariji pre 2 dana`; during a local audit `Izvoz računa na USB u
    toku…` with `7 paketa · ne vadi USB`, afterwards for the rest of the day `Računi
    izvezeni 14:05 · 7 paketa`, guide 14 П4), `Poslednji račun` (number, time), `Verzija`
    (L-PFR, protocol).
  - **Buttons:** `UNESI PIN` only in the `1500` state (ADR-0037 amendment 2026-12-17);
    `IZVEZI RAČUNE` (the local audit to USB, guide items 13–15; `IZVOZ…` and disabled while it
    runs; user's wording, 2026-12-17) and `IZVEZI DNEVNIK` (the error log to USB, guide 12 П3).
    Both pick the USB with the system folder picker; a single plugged-in USB is proposed and
    the last folder is remembered; then the buttons
    `LICENCA` and `AŽURIRANJE`, each opening its own small dialog (user's decision, 2026-12-17:
    buttons, not rows with a chevron; no `UPARIVANJE`, see the amendment below).
  - **A waiting new version is shown at first sight** (user's decision, 2026-12-17): in the
    `Stanje` card, under the state word, a line in the warning look `Nova verzija 1.4.0 je
    spremna. Prihvati ažuriranje.`, in every state, green included; `AŽURIRANJE` becomes the
    primary button while it waits; the tray icon and the Android notification stay green with
    a small dot and the text `Nova verzija L-PFR-a čeka`.
  - **Only `AŽURIRAJ`** (user's decision, 2026-12-17): the update dialog has `AŽURIRAJ` and
    `ZATVORI`, nothing else. "Tonight" and "Later" above are dropped: closing the dialog is
    "later", the line in `Stanje` and the daily reminder stay until the update is done.
    With it go the `scheduled` state, `when: tonight` on `apply`, and `INSTALL_WINDOW_MISSED`.
    `AŽURIRAJ` is still refused while a request is in progress (`BUSY`).
  - **Not on it:** error history (that is the exported log), settings (SUF sets the L-PFR
    up), tax rates (the ESIR shows them), anything about the ESIR.

## Amendment 2026-12-17: no pairing; `/mgmt/v1` on localhost only

User's decision, 2026-12-17. Source:
[lpfr-admin-channel-other-vendors.md](../fiscalization-serbia/answers/lpfr-admin-channel-other-vendors.md).

- **What others do:** no certified L-PFR found has a pairing code. `/api/v3` is open on the
  LAN at every vendor, limited at most by a firewall or an address allowlist (Boka). Service
  work is a local admin panel for people (LogiLL: a localhost web panel with a password and a
  tray icon). The rules ask for none of it.
- **The pairing code, the token and the pinned certificate are dropped.** `/mgmt/v1` listens
  only on `127.0.0.1`, so only what is installed on the same machine reaches it (on Android
  everything is on one device anyway). It stays HTTPS, and `apply`, `rollback`, `release` and
  `reset` still carry the manager's acceptance, which the L-PFR checks and logs.
- **An L-PFR on another machine of the shop (LAN mode):** `/mgmt/v1` then accepts calls from
  the shop's private network, with no list to keep (user's decision, 2026-12-17: no extra
  duties for the serviser; LogiLL does the same). The serviser only types the L-PFR's
  address on the till, as for receipts. It comes with the LAN mode, not now.
- **What goes:** `POST /mgmt/v1/pairing`, the `UNAUTHORIZED`, `PAIRING_*`, `LPFR_NOT_PAIRED` and
  `LPFR_CERT_MISMATCH` codes, the pairing token in the key store, the pairing code on
  Monitor and its dialog, the pairing step on the till's Fiskalni procesor tab, the `pairing`
  area of the problems list. The paired-ESIR hashes leave `fiscal.db`.
- **Third-party ESIRs lose nothing:** they only ever used `/api/v3`; service work is done on
  Monitor by a person, as before.
- **"Strict mode" on `/api/v3` is dropped too** (same day): `/api/v3` stays exactly the
  official, open protocol, as at every vendor found. PURS question 12 is removed.

## Amendment 2026-12-21: the till's Ažuriranja tab, same buttons for both parts

User's decision, 2026-12-21.

- **No "Tonight" and no "Later" on the till either.** The ESIR core's update, like the
  L-PFR's on Monitor (amendment 2026-12-17), has one button, `INSTALIRAJ`; leaving the tab
  is "later", the warning dot on the tab and the daily reminder stay until it is done.
  `update.apply` (ADR-0020) carries no `when`; `start_lpfr_update(version)` loses `Tonight`.
- **Rollback is kept, for both certified parts.** On Podešavanja → Ažuriranja the ESIR
  jezgro and the ECRS L-PFR each show the installed version, the new one when there is one,
  and the previous one, with `INSTALIRAJ` (only while a new version is ready) and
  `VRATI PRETHODNU` (only while a backup exists). The rollback needs the same manager's
  acceptance as an install and goes only one version back ("Manual rollback" above). The
  L-PFR block appears only with our own L-PFR.
- **One card per part, no scrolling** (same day): the tab is four cards, ESIR jezgro, ECRS L-PFR,
  Aplikacija (ekrani) and ESIR Plus (ADR-0019), each with installed, new and previous version
  as `dl` rows and its buttons at the bottom; the whole tab fits 1024×768 without a scroll
  (ecrs-screens rule 27). Aplikacija and ESIR Plus update automatically, so they have no
  buttons at all, neither `INSTALIRAJ` nor `VRATI PRETHODNU` (rollback is only for the two
  certified parts); ESIR Plus shows its plan from the licence, or `Nije u licenci`.
- Board: `S9-Podesavanja-Azuriranja` (`PC-Podesavanja.dc.html`, tab `azuriranja`).

## Consequences

- ESIR releases don't touch the L-PFR's approval, and the reverse. Business changes ship often.
- Tax rate changes are data (SUF commands), not a new L-PFR version.
- The ESIR can be approved and sold without our own L-PFR, because the guide requires
  L-PFR support, not our L-PFR.
- Costs:
  - two installers and two update channels on each device
  - localhost HTTP between them
  - our own L-PFR is a second project about the size of the ESIR (card communication,
    journal, audit, SUF commands, its own manual testing and approval)
- Hardware: an L-PFR on a tablet needs a smart-card reader (USB OTG CCID reader or a
  built-in slot).

## Alternatives considered

- **A private channel so only our ESIR can call the L-PFR:** Binder with a `signature`
  permission on Android, a Unix socket with caller checks on Linux, a named pipe with
  signature checks on Windows. Rejected for now. MDM already controls which apps exist on
  Android tablets, the official protocol doesn't require it, and it adds four transports
  plus an approval question for PURS. It can be added later without changing the
  messages.

- **ESIR and L-PFR integrated into one product:** one install, but one approval for both, so
  business changes risk fiscal re-approval.
- **L-PFR as a library inside the ESIR core:** fastest calls, but the same coupling, and it
  doesn't satisfy the L-PFR's own approval as a separate element.
- **Building both products from the start:** full control and no dependency on another vendor,
  but at least twice the work before the first approval.

## Amendment 2026-12-27: product file and serial number (decided 2026-12-23)

- **MRC:** its first two parts come from the signed product file of that L-PFR version
  (ADR-0020, "ЕСИР број and the product file"); the third is the device serial number.
- **Serial number:** `L-nnnnnn`, given by our licence server at activation (ADR-0018), once
  and never changed for that device, at most 32 characters. Before activation the Monitor
  shows `Nije aktivirano`.

## Amendment 2026-12-29: decided on 2026-12-24 and from the E-SDC pages, written now

Sources: [esdc-signing-audit-formats.md](../fiscalization-serbia/answers/esdc-signing-audit-formats.md),
[arp-file-error-format-log-android-pki.md](../fiscalization-serbia/answers/arp-file-error-format-log-android-pki.md).
The flow is in [LPFR.md](../fiscalization-serbia/LPFR.md).

- **`/api/v3` listens on the device and on its network address** (user's decision,
  2026-12-24; replaces "binds to `127.0.0.1` by default" above). The questionnaire asks for
  Wi-Fi or Ethernet (item 6), and PURS tests with its own ESIR over the network.
  - Port `7711` to start with, changed on Monitor (field `Port`). A taken port is an error;
    another one is never picked automatically.
  - `Dostupan na mreži` is on after the install. Monitor lists the addresses (`Na ovom
    uređaju`, `Na mreži`).
  - Our ESIR on the same device calls `127.0.0.1:7711`. `/mgmt/v1` stays on `127.0.0.1` only.
- **Audit packages are deleted only after the proof of audit** (user's decision, 2026-12-24;
  replaces "status 4 or proof of audit" in Retention and Reset above). Status 4 only marks a
  package as received. After End Audit succeeds on the card, the received packages are
  deleted at once. Questionnaire 10 П18, П21 and 15 П4; PURS question 13 stays as a
  confirmation.
- **`2400` on `/api/v3` also means "not activated" or "the license isn't valid"** (user's
  decision, 2026-12-24). The reason goes only through `/mgmt/v1`. No code of our own in `gsc`
  for now.
- **The clock** (questionnaire 11): NTP at every start and at least every 48 hours. A receipt
  is never signed with a time earlier than the last receipt's (11 П3); the L-PFR then signs
  nothing until the clock is corrected. Which `/api/v3` code it returns is open.
- **The key for audit packages comes from the card** (Export TaxCore Public Key APDU), not
  from `/api/v3/encryption-certificate`. AES-256-CBC with a new key and IV per package, each
  encrypted with that RSA key.
- **Local audit files:** the guide's layout (`\<JID>\Audit\ARP.bin`, packages beside it) is
  what we write. The layout of the manual-testing guide (`\<JID>\{UID}.arp`) is a
  configuration switch until PURS answers question 42. A `.commands` file is read from the
  `<JID>` folder and from the root, run before the export, and answered with `<JID>.results`.
- **The error log's format is ours** (PURS question 44 closed): TaxCore's *E-SDC Logging*
  lists only which events to record, in order, with an easy readable export. "The error log
  is plain files" above stands.
- **Errors to the ESIR** can be answered as `text/plain` or as JSON, by a configuration
  switch, until PURS answers question 43. Our `pfr-client` reads both. A wrong PIN is `2100`
  with HTTP 423.
- **The certificate for `sdc/token` without PKCS#11:** on Android the PKI applet (GIDS) is
  read with our own APDU code, and the same code can replace the system driver on Windows.
  To check on the PURS test card: the TLS version and signature the card supports.
