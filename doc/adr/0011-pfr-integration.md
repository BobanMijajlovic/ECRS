# ADR-0011: PFR integration: the L-PFR and the V-PFR, both supported

- Status: Accepted. Amended 2026-11-30 (both PFRs in the same ESIR), 2026-12-01 (the ESIR's
  electronic journal), 2026-12-06 (sending a document: one row per attempt),
  2026-12-16 (PFR setup on the Fiskalni procesor tab, L-PFR error lock),
  2026-12-17 (switch per PFR, removing the certificate, the PFR history; polling only,
  timeouts, `blocked` rows, the pulled card), 2026-12-29 (`pfr-sim` in place of Prism)
- Date: 2026-11-29

## Context

Serbian rules require an ESIR to support the L-PFR (local, works offline). The V-PFR is a
cloud service that needs internet. See `doc/fiscalization-serbia/FLOW.md`.

## Decision

- `pfr-client` (Rust) supports both modes: HTTP to the L-PFR and HTTPS with a client
  certificate + PAC to the V-PFR.
- Calls go through Rust (`reqwest`), never through a WebView, so plain HTTP to the L-PFR works.
- Every attempt gets a `RequestId` that is **persisted before the request is sent**. On a
  timeout, the client recovers through `GET /api/v3/invoices/{RequestId}` and never re-sends
  blindly (the states: "Amendment 2026-12-06" below).
- Tax rates come only from `/status` (`currentTaxRates`) and are never hardcoded.
- The raw PFR response is stored unchanged and printed exactly as returned.
- **The ESIR's electronic journal:** every receipt, with its journal text and verification
  URL, is kept in `esir.db` and can be searched on the device, for at least the last 30
  days (guide 10 П16, required). Reprints, refunds and reports use this copy. How long it
  is kept beyond 30 days is decided with the `esir.db` design.
- The L-PFR keeps the same result only for recovery by `RequestId`, for 30 days (ADR-0015).
- During development: a Prism mock built from `fiscalization-api.openapi.yaml`, then the
  sandbox Dev E-SDC and V-SDC.

### Both PFRs in the same ESIR

- **The ESIR core works with the L-PFR and with the V-PFR from its first certified release.**
  Our application to PURS lists both, so the approval covers both.
  - L-PFR: ours or a third-party one, over HTTP on the LAN or on the same device.
  - V-PFR: PURS's cloud, over HTTPS with the client certificate and the PAC.
- **Setup (the PFR connection screen, ADR-0020):** one or both, and one of them is the
  default.

  | Setup | Used for |
  |---|---|
  | Only the L-PFR | A shop, works offline |
  | Only the V-PFR | Online-only sales, or no card (Art. 6 below) |
  | Both, the L-PFR as the default | A shop that switches to the V-PFR when the L-PFR is broken |
  | Both, the V-PFR as the default | Mostly online, with the L-PFR when there is no internet |

- **Switching:**
  - The ESIR never switches on its own and never offers to (user's decision, 2026-12-17,
    F-03; until then it offered "L-PFR not reachable. Issue on the V-PFR?"). Most shops keep
    to one PFR and few have both set up.
  - Only a manager switches, with the switch on the Fiskalni procesor tab, at any time.
  - **A receipt whose request is unresolved stays on its PFR.** It is checked with
    `GET /api/v3/invoices/{RequestId}` on that PFR, never sent to the other one, so it is
    never fiscalized twice. Only new receipts go to the other PFR.
  - The switch waits until the current receipt is finished, never in the middle of one.
- **Every receipt stores which PFR signed it** (type, UID, address) with the PFR's response.
  The journal shows it, and a copy is always the stored response, whichever PFR is active.
- **A refund or a copy references the original receipt by its number,** and can be issued on
  either PFR (assumption, check with PURS).
- **Tax rates come from the active PFR's `/status`.** Both get them from SUF, so they match.
  If they differ, the ESIR shows a problem and uses the active PFR's rates.
- **Status:** the ESIR asks both PFRs' `/status` and shows both in the problems list, for
  example "V-PFR: certificate expires in 20 days".
- **The V-PFR's certificate:**
  - First, a `.pfx` file, imported once with its password and the PAC (below).
  - A smart card in a reader on the ESIR's device, for the V-PFR, is later: it needs the
    card's certificate through the OS (CNG on Windows, PKCS#11 on Linux), and Android is
    harder. Open.
- **Testing:** every scenario test runs against both: `suf-sim` and our L-PFR in stage A,
  the sandbox Dev E-SDC and the sandbox V-SDC after that (ADR-0017).

### Amendment 2026-12-06: sending a document, one row per attempt

A request can reach the PFR and be signed while its response never comes back (timeout,
dropped connection, crash, power cut). The ESIR then does not know whether the receipt
exists, and sending it again could fiscalize it twice. So the database, not memory, holds
every attempt (user's decision). This applies to every document the ESIR sends: ПП, ПР, КП,
КР, АП, АР, РП, РР, ОП, ОР.

- **One row in `pfr_requests` per attempt**, written and committed **before** the request is
  sent: a new `RequestId`, the PFR it goes to and the exact body. The PFR's response is stored
  in the same transaction that writes the receipt to the journal.

  | Status | Meaning | What the core does |
  |---|---|---|
  | `pending` | sent, or maybe sent; no answer yet | checks `GET /api/v3/invoices/{RequestId}` on **that** PFR until it answers |
  | `signed` | the PFR's response is stored | the receipt is in the journal; it is printed once |
  | `not_sent` | the connection failed before the request went out (connection refused, DNS, TLS handshake) | the receipt certainly does not exist; may be sent again |
  | `not_found` | the PFR answered that it has no such `RequestId` | the receipt does not exist; may be sent again |
  | `failed` | the PFR refused it with its error code (4xx with a PFR code) | never retried; the code is stored and shown |

- **Only a response decides.** A timeout, a dropped connection, HTTP 5xx or a crash leaves the
  row `pending`; it is never treated as "not signed".
- **Checking is retried, sending is not.** The core, in the background, checks every
  `pending` row at 5 s, 15 s, 1 min, then every minute, and at once when the connection comes
  back, at app start and on **Nastavi**. There is no time limit (the L-PFR keeps the result by
  `RequestId` for 30 days, ADR-0015; for the V-PFR, to check on the sandbox).
- **Sending again** (after `not_sent` or `not_found`) is a new row with a new `RequestId`; the
  old row stays as history (provisional: whether the PFR recognizes a repeated `RequestId`,
  to check on the sandbox).
- **While a row is `pending`,** its cart stays `issuing` and locked, the sale screen shows the
  problem ("Račun nije završen, čeka se odgovor ПФР-a") with **Nastavi**, and nothing that
  depends on that receipt (a refund of it, the next step of a chain) is sent. A `pending` row
  is never sent to the other PFR (above).
- **Printed only from a stored response**, once. A receipt found later by its `RequestId` is
  printed then; a second print is a copy.
- Tests: [testovi/slanje.md](../testovi/slanje.md); several receipts in one command:
  ADR-0029 "Several receipts in one command: recovery".

### Amendment 2026-12-16: PFR setup on the Fiskalni procesor tab

User's decisions, 2026-12-16. Sources: [vpfr-items-storage-setup.md](../fiscalization-serbia/answers/vpfr-items-storage-setup.md),
[pfr-mode-lpfr-vs-vpfr.md](../fiscalization-serbia/answers/pfr-mode-lpfr-vs-vpfr.md).

- **No setup dialog. The PFR is set up only on the Podešavanja → `Fiskalni procesor` tab,**
  for the Menadžer only. There is no PFR button in any header.
  - On the first start the app opens on that tab, usually for the serviser. Every other
    section is disabled until a PFR works, and settings are never blocked.
- **One rule for both PFRs** (user's decision, 2026-12-17): when the active PFR, L-PFR or
  V-PFR, has an error that stops receipts, the till is blocked until it is put right on
  this tab. The blocks below (L-PFR errors, the V-PFR's certificate) are this one rule.
  - **Noticed** at every start of the app, while it runs, and before every document; never
    only when a receipt is tried. A card pulled out blocks the till at once.
  - **How it is noticed while running:** the ESIR core asks the PFR for its status over and
    over and hands every change to the UI as an event (ADR-0015, ADR-0020
    `pfr.status_changed`). Open (PLANNING 50): how often it asks, and whether our own L-PFR
    gets a channel that reports a change by itself.
  - **Nothing but Podešavanja can be used:** the side menu is disabled and the open screen
    shows the banner in place of its content, from the first screen after the start.
- **When the L-PFR is chosen and reports an error other than "PIN required":**
  - "PIN required" (`1500`) opens the blocking PIN dialog (ADR-0037).
  - Any other error blocks every section except Podešavanja: no connection, the L-PFR doesn't
    see the card (`1300`), the card is locked (`2110`), and so on.
    - The side-menu items are disabled.
    - The open screen shows a banner instead of its content: it can't be used, why (one
      reason per error), and `PODEŠAVANJE PFR`, which opens the tab.
    - **The banner also has `POKUŠAJ PONOVO`, for L-PFR errors** (and since the V-PFR error table
      below, for two V-PFR rows) (user's decision,
      2026-12-17): such an error is often an accident (the card or the reader's cable was
      knocked out), so the cashier puts it right and goes on without the settings.
      - It runs the check again with the settings as they are: L-PFR answers → card →
        status. While it runs the button reads `Proveravam vezu…` and takes no tap.
      - Passed: the banner goes and the screen is back as it was; if the card asks for the
        PIN, the PIN dialog opens first (ADR-0037).
      - Failed: the banner stays, with the reason found now.
      - The banner goes by itself too when the next status check finds the error gone.
      - The V-PFR's reasons have only `PODEŠAVANJE PFR`, except the two rows of the V-PFR
        error table below that have `POKUŠAJ PONOVO`.
  - **The L-PFR errors and their texts** (completed 2026-12-17). The same text is on the
    tab's error box and on the banner; the code is never shown, except for an unknown
    one (last row).

    | Error | Text |
    |---|---|
    | No answer | `Nema veze sa L-PFR-om. Proveri da li je L-PFR uključen i da li je adresa tačna.` (the address field is marked) |
    | `1300` no card | `L-PFR ne vidi karticu. Ubaci bezbednosnu karticu u čitač.` |
    | `2110` locked by wrong PINs | `Kartica je zaključana zbog pogrešnih PIN-ova. Zatraži novu karticu od Poreske uprave.` |
    | `2210` limit reached | `Limit kartice je dostignut. Računi se ne izdaju dok L-PFR ne pošalje sve račune Poreskoj upravi. Poveži L-PFR na internet.` |
    | `2400` not set up by SUF | `L-PFR čeka podešavanje od Poreske uprave. Proveri internet na L-PFR-u i pokušaj ponovo za nekoliko minuta.` |
    | `2809` card expired | `Kartica je istekla i više ne može da izdaje račune. Ubaci novu karticu.` |
    | `2220` the L-PFR can't reach the card's applet | `L-PFR ne može da pročita karticu. Izvadi karticu i ubaci je ponovo.` |
    | Any other code (also `2230`, and a card stopped by SUF, which has no code in the documents) | `L-PFR je prijavio grešku 2230 i ne izdaje račune. Pozovi servis.` The number is in the text; until 2026-12-17 (evening) it was behind `Detalji` (audit F-02, F-01) |

    - A wrong PIN (`2100`) is not on this list: it is answered in the PIN dialog (ADR-0037).
    - `1400` (75% of the limit) is not an error: the check passes, with the line `Limit
      kartice je iskorišćen preko 75%` in the warning look.
- **The choice is `L-PFR (kartica) | V-PFR (sertifikat)`, L-PFR preselected.**
  - Both can be set up. The choice says which one the till works with, and switching later
    is on the same tab. The other one's setup stays.
  - "Only the V-PFR" is allowed. Having a working L-PFR in a shop (Art. 6 st. 4, below) is
    the taxpayer's duty: the tab neither blocks it nor mentions it.
- **L-PFR:**
  - The address, then `PROVERI VEZU`: L-PFR answers → card in the reader → status OK.
  - **The address is not typed on the tab** (user's decision, 2026-12-17), so it is never
    changed by a stray tap or by a cashier.
    - The tab shows it as text, with `IZMENI` next to it. `IZMENI` opens a dialog with the
      one field, `ODUSTANI` and `POTVRDI`.
    - It is the whole address (`http://127.0.0.1:7200` filled in from the start), not only
      the port: the L-PFR may be another machine in the shop or a third-party device
      (ADR-0015).
    - `POTVRDI` takes only a well-formed address and never an empty one: once set, the
      address can be changed but not deleted.
    - A confirmed address is only a proposal, shown as `nije proverena`. The till goes on
      with the old one until `PROVERI VEZU` passes with the new one; a failed check keeps
      the old one.
  - **Who may do what on the tab** (user's decision, 2026-12-17): a Kasir may open it and
    press `PROVERI VEZU` (and `POKUŠAJ PONOVO` on the banner). Only a Menadžer changes
    anything: the address, the certificate, the password, the PAK, the switches, `UKLONI
    SERTIFIKAT`. For a Kasir those are disabled, with `Samo menadžer.`
  - Then the PIN dialog asks for the PIN the first time (ADR-0037).
- **V-PFR:**
  - The `.pfx` gets into ECRS in one of two ways, and ECRS copies it into its own storage, so
    the USB stick can be taken out:
    - `IZABERI FAJL`: the system file picker, usually a USB stick.
    - The download link from PURS's notice, pasted or typed, then `PREUZMI`. The link works
      once and for 7 days.
  - Then its password (8 characters) and the PAK (6 characters). Both come in the same PURS
    notice, both are required, and the fields take only their format, in capitals. The PAK
    is not in the `.pfx`, so it is always typed. Source:
    [vpfr-pac-and-pfx-password.md](../fiscalization-serbia/answers/vpfr-pac-and-pfx-password.md).
  - `PROVERI VEZU` checks the V-PFR and shows what the certificate says: firm, PIB, expiry.
  - The password and the PAC are stored once, in the OS key store, and never asked again. No
    rule forbids it: the store-only-in-RAM rule (guide 18 П4) is for the L-PFR PIN.
- **No `SAČUVAJ`; each PFR has its own switch** (user's decision, 2026-12-17; before that one
  `SAČUVAJ`, enabled after a successful check of the chosen PFR).
  - The `L-PFR (kartica) | V-PFR (sertifikat)` choice only picks which one's setup is shown.
  - **A successful `PROVERI VEZU` stores that PFR's settings** (the L-PFR's address; the
    V-PFR's `.pfx`, password and PAK). A failed check stores nothing.
    - **A wrong value never replaces a good one** (user's decision, 2026-12-17): a wrong
      password or PAK typed over a working setup is thrown away, and the till goes on with
      the password and the PAK that last passed. The same holds for the L-PFR's address.
  - **The switch `Koristi L-PFR` / `Koristi V-PFR`** says which PFR the till works with.
    Turning one on turns the other off. The on switch can't be turned off by itself: the
    till always has one, once one works.
  - The switch is disabled until `PROVERI VEZU` has passed, with the hint `Pre uključivanja
    proveri vezu.` A passed check counts for 10 minutes; after that the switch is disabled
    again.
  - **The V-PFR's file is checked twice** (user's decision, 2026-12-17):
    - **When it is picked or downloaded, without the password:** only that it is a
      certificate package (a well-formed `.pfx`). Anything else is refused at once:
      `Fajl nije ispravan sertifikat.` Whose it is can't be seen yet: the content is locked
      by the password. A good file shows `Fajl je učitan. Upiši lozinku i PAK, pa proveri
      vezu.`, and the V-PFR stays `nije podešen` until the check passes.
    - **On `PROVERI VEZU`,** in this order, naming the first thing that fails: the file is
      there, the password opens it, the certificate is this firm's (PIB), the PAK is typed,
      the V-PFR answers.
  - **Wrong tries are counted; after 5 the V-PFR setup locks** (user's decision, 2026-12-17),
    so nobody can try passwords and PAKs without end.
    - Counted: a check that fails because the password does not open the file, or because
      the V-PFR refuses the PAK. Not counted: no internet, no answer, a file that is not a
      certificate, another firm's certificate.
    - The count is kept in `esir.db`, survives a restart, and is not reset by picking
      another file or by `UKLONI SERTIFIKAT`. A passed check sets it back to 0.
    - After each wrong try the message says how many are left: `Lozinka sertifikata nije
      tačna. Još 2 pokušaja, posle toga se podešavanje V-PFR-a zaključava.`
    - **Locked:** the V-PFR form takes no input and shows `Podešavanje V-PFR-a je zaključano
      posle 5 pogrešnih pokušaja. Pozovi servis da ga otključa.` Only the setup is locked:
      a PFR that already works goes on, and the L-PFR view is not touched.
    - **Unlocked only from our web** (back office), by the serviser; the till gets it with
      the next sync. How it is done there comes with the web work.
    - Each wrong try, the lock and the unlock are rows of `pfr_events` (below).
  - **Turning the switch on runs the same check again** in the background.
    - Passed: the PFR becomes the active one and the tab says `Od sada kasa radi sa
      L-PFR-om.` (or `V-PFR-om`).
    - Failed: nothing changes, the switch goes back to off, and the tab says why, e.g.
      `L-PFR nije uključen: veza ne radi. Proveri vezu i pokušaj ponovo.`
  - As before, the change waits until the current receipt is finished.
- **A V-PFR that is set up shows only a summary:** firm, PIB, expiry, "saved" and the connection
  status, with one button, `ZAMENI SERTIFIKAT`. No form and no `PROVERI VEZU`, because the core
  checks the status itself. If the PAK was changed in ESF, only the PAK field comes back. If
  the certificate expired, only `ZAMENI SERTIFIKAT`.
- **The active V-PFR's certificate is checked before it is used** (user's decision,
  2026-12-17). It can vanish outside ECRS: someone deletes the file, or a system program
  does.
  - **When:** at every start of the app, and again before every document is sent (a receipt
    or any other). **What:** the certificate is there and the stored password opens it. No
    document is sent without a passed check.
  - **When it fails:**
    - Nothing was sent, so nothing is fiscalized and nothing can be doubled. A cart being
      issued stays open with its items.
    - The V-PFR becomes `nije podešen` and the till has no active PFR. It never switches to
      the L-PFR by itself.
    - Every section except Podešavanja is blocked with the banner, as with an L-PFR error
      (above): `Sertifikat V-PFR-a nedostaje na ovoj kasi. Učitaj ga ponovo ili uključi
      L-PFR.` and `PODEŠAVANJE PFR`, which opens the tab on the V-PFR view. When the file is
      there but the password does not open it: `Sertifikat V-PFR-a ne može da se otvori.
      Učitaj ga ponovo ili uključi L-PFR.`
    - On the tab the V-PFR view shows the same reason above its empty form. The manager
      loads the certificate again, or turns the L-PFR on.
    - It is a row of `pfr_events` (below).
  - Open: where the certificate is kept (a file of ours, or a table of `esir.db` that never
    goes to the server, so there is no loose file to delete).
- **Replacing and removing the certificate** (user's decision, 2026-12-17):
  - **`ZAMENI SERTIFIKAT`:** the old certificate, password and PAK are deleted only when the
    new one has passed `PROVERI VEZU`. Until then the till goes on with the old one. A
    certificate of another PIB is refused (as `CARD_OTHER_COMPANY`, ADR-0028).
  - **`UKLONI SERTIFIKAT`**, next to it, red: deletes the `.pfx`, the password and the PAK
    from the device. Why: the certificate with its stored password and PAK lets whoever
    holds the till issue receipts in the firm's name (the till is sold or goes to service),
    or a wrong firm's file was loaded, or the firm stops using the V-PFR.
    - It asks first, in a dialog, so it is never done by one stray tap.
    - **Never disabled, only warned** (user's decision, 2026-12-17). A block would trap the
      owner: the card is already returned, so the L-PFR can't be turned on, and the V-PFR
      could then be neither replaced by another PFR nor removed. The dialog warns instead:
      - the V-PFR is the active PFR: after removal the till can't issue receipts until a PFR
        is turned on;
      - a receipt sent to the V-PFR is unresolved: after removal it can't be checked any more.
    - Afterwards the V-PFR is `nije podešen` and its empty form is back. If it was the active
      one, the till has no active PFR and is blocked as on the first start: every section
      except Podešavanja is disabled until a PFR is turned on.
    - Issued receipts don't need it: a copy is the stored response.
  - There is no separate "disable": a V-PFR that is not the active one is not used.
- The "Setup" table above stays as what the core supports. The tab sets which PFR is
  active; there is no offer to switch when the active one doesn't answer (F-03, below).

### Amendment 2026-12-17: from the PFR audit

User's decisions, 2026-12-17, on [the audit](../audit/2026-12-17-pfr-audit.md) (F-02, F-05 to
F-08, F-10). F-02 is in the error table above.

- **The L-PFR is asked before every call (F-10).** `GET /attention` goes before every receipt
  and every PIN (TaxCore *Attention*); the next command is sent only after a valid answer.
  The L-PFR sets its own errors; the ESIR's job is to read them in time. A card pulled out
  while a receipt is being made is not worked out here: the row stays `pending` and is
  checked as above.
- **The status dialog on Prodaja shows the active PFR first (F-05).**
  - First row: the active PFR, `L-PFR` or `V-PFR`, with `povezan` / `nije povezan` (V-PFR: `ne
    odgovara`).
  - With the V-PFR active and an L-PFR set up, the L-PFR keeps its rows: `L-PFR`, `Neposlati
    računi`, `Limit kartice`. Its receipts still have to reach PURS, and its card still has a
    limit. With no L-PFR set up those rows are not shown.
- **The 5-day limit has its own steps (F-06),** on top of the 12-hour one. The till never
  blocks the sale for it. SUF may stop the card when data is late (Uredba čl. 4, R28).

  | The oldest unsent receipt | Row `Neposlati računi` | Title of the dialog |
  |---|---|---|
  | older than 4 days | `7 · najstariji pre 4 dana · rok ističe sutra` | `Sutra ističe rok od 5 dana za slanje računa Poreskoj upravi. Poveži L-PFR na internet ili uradi lokalno iščitavanje.` |
  | older than 5 days | `7 · najstariji pre 6 dana · rok je prošao` | `Rok od 5 dana za slanje računa Poreskoj upravi je prošao. Odmah poveži L-PFR na internet ili uradi lokalno iščitavanje.` |

  From the fourth day the dialog opens by itself at the start of the app and once a day, and
  the cashier closes it. The `L-PFR` tab, view Stanje, shows the same text in red.
- **`1100`, the L-PFR's audit memory 90% full, is a warning (F-07)** like `1400`: receipts go
  on, the status button is red, the dialog says `Memorija L-PFR-a za račune je 90% puna.
  Poveži L-PFR na internet da se računi pošalju.`, and the `L-PFR` tab shows it in Stanje.
- **Local audit (F-08):** it is the L-PFR's function (guide, L-PFR items 13–15), done on the
  L-PFR's own screen. While receipts are unsent, the `L-PFR` tab, view Stanje, has one line:
  `Bez interneta: uradi lokalno iščitavanje na USB na ekranu L-PFR-a.` A button of ours comes
  only with our own L-PFR.
- **No offer to switch (F-03).** When the active PFR doesn't work the till is blocked and
  says why; it never proposes the other PFR. The manager turns the other switch on himself.
- **An L-PFR that is not ours (F-04).** Our own L-PFR is the expected one. Another maker's
  works too, as far as it follows the standard API (`/status`, `/attention`, `/pin`,
  invoices); the till asks it for nothing else.
  - What only our L-PFR gives (the count and age of unsent receipts, the last proof of
    audit, the card's expiry date, the steps of changing the card, earlier cards) is not
    shown: no row `Neposlati računi` in the status dialog, and on the `L-PFR` tab only what
    `/status` gives, with one line `Ovaj L-PFR ne daje podatke o neposlatim računima i
    kartici. Pogledaj ih na njegovom ekranu.`
  - The codes of the standard (`1100`, `1300`, `1400`, `1500`, `2100`–`2809`) work the same.
- **The V-PFR's errors while it works (F-01): confirmed by the user, 2026-12-17.** The V-PFR documents only `0000`, `2310` and `2800`–`2808`, and its `/status` has
  no codes; what it answers to a wrong PAK or a certificate it no longer accepts is not in
  the documents (SANDBOX-TESTS S13, S14). So the rows are what the till can tell by itself.

  | State | How the till knows | Text on the banner and the tab | Buttons |
  |---|---|---|---|
  | The V-PFR doesn't answer, or no internet | no answer in time | `V-PFR ne odgovara. Proveri internet na kasi i pokušaj ponovo.` | `POKUŠAJ PONOVO`, `PODEŠAVANJE PFR` |
  | The certificate has expired | the date in the certificate, read at every start and before every document | `Sertifikat V-PFR-a je istekao. Učitaj novi sertifikat ili uključi L-PFR.` | `PODEŠAVANJE PFR` |
  | The V-PFR refuses the certificate (revoked, replaced) | the secure connection is refused | `V-PFR ne prihvata sertifikat ove kase. Učitaj novi sertifikat ili uključi L-PFR.` | `PODEŠAVANJE PFR` |
  | The V-PFR refuses the PAK | its answer (S13) | `V-PFR ne prihvata PAK. Upiši PAK ponovo u podešavanjima.` | `PODEŠAVANJE PFR` |
  | The certificate is missing or can't be opened | as decided above | as decided above | `PODEŠAVANJE PFR` |
  | Any other answer (a code or an HTTP status we don't know) | its answer | `V-PFR je vratio grešku 503 i ne izdaje račune. Pozovi servis.` | `POKUŠAJ PONOVO`, `PODEŠAVANJE PFR` |

  - **An unknown error shows its number in the text** (user's wish, 2026-12-17): we can't
    describe what we don't know, so the number is what the service needs. The same
    for the L-PFR's "any other code": `L-PFR je prijavio grešku 2230 i ne izdaje račune.
    Pozovi servis.`, instead of the code behind `Detalji`. An exception to ADR-0026 §8.
  - Every unknown code goes to `pfr_events`; when we learn what it means it gets its own row
    and text here.
  - `2310` and `2800`–`2808` are errors of one request, on either PFR: that document fails
    with the failed-signature dialog, the till is not blocked.
  - `POKUŠAJ PONOVO` on the two V-PFR rows above is new: until now it was for L-PFR errors
    only.
- **Not taken:** F-09 (help for a lost or stolen card) and F-11 (a note that a shop with the
  V-PFR needs an L-PFR too): both are the taxpayer's duty, not the till's.

### Amendment 2026-12-17: the PFR history

User's decision, 2026-12-17: the server must show how each till has worked: on which PFR, when
it was switched, and every problem a PFR had. The till itself need not show it.

- **A table `pfr_events` in `esir.db`,** append-only: a row is never changed or deleted on
  the till. It goes to our server like the till's other own data (ADR-0006: `synced_at`,
  the outbox).
- **What makes a row:**

  | Kind | When | What is kept |
  |---|---|---|
  | The active PFR changed | The switch on the tab (manager only, F-03); the active V-PFR's certificate was removed | from, to, how, who |
  | The setup changed | The L-PFR's address; a certificate loaded, replaced or removed | what changed; the certificate's firm, PIB and end date |
  | A check | Every `PROVERI VEZU` and every check a switch runs | which PFR, passed or the step that failed |
  | A request failed | Any request to a PFR that ends in an error or without an answer (a receipt, a PIN, a status) | the PFR's code and text, our error code, the receipt's `RequestId` if there is one |
  | A state began or ended | What the status shows changed: no connection, no card (`1300`), audit needed (`1400`), PIN needed (`1500`), card locked (`2110`), limit reached (`2210`), not set up by SUF (`2400`), card expired (`2809`); receipts unsent for more than 12 hours; the certificate about to expire | the state, began or ended |

- **Every row has:** the time, which PFR (L-PFR or V-PFR), its UID and address, the logged-in
  cashier if any, and the versions of the ESIR and of the L-PFR.
- **A state is written when it begins and when it ends, not on every status poll,** so the
  table is a history, not a copy of the polling. A failed request is written every time.
- **Never in a row:** the PIN, the certificate's password, the PAK, the `.pfx`.
- **The back office** shows it per till: the PFR in use over time, and the problems with
  their duration. Its screens come with the web work.
- **The till** shows none of it for now; the status dialog and the `L-PFR` tab show only
  what holds at the moment.

### Amendment 2026-12-17: how the till learns of a PFR problem (polling only)

User's decisions, 2026-12-17 (PLANNING 50, the interval part). Source:
[esir-lpfr-status-polling.md](../fiscalization-serbia/answers/esir-lpfr-status-polling.md).

- **What the rules say:** no polling interval, no periodic status read and no timeout is
  prescribed anywhere (guide v1.17, the law, TaxCore). The only rule is `GET /attention`
  before Create Invoice and before Send PIN, the next command only after a valid answer. The
  ESIR's only duty on a PFR error is to issue nothing without PFR data (9 П1); showing the
  status and the errors is the L-PFR's duty (5, 10 П14, 16 П9). No public manual of another
  ESIR gives an interval.
- **Polling only, for every PFR.** The POS–SDC protocol is request and response: no PFR pushes
  events, so every ESIR must ask. We add no push channel to our own L-PFR: one code path, the
  same behaviour with our L-PFR, a third-party one and the V-PFR, and PURS's tests see only
  the standard. Polling decides only how soon the banner shows; the receipt is protected by
  `/attention` and the PFR's answer whatever the interval. A channel on `/mgmt/v1` can be added
  later without touching the fiscal protocol.
- **When the core asks `/status`:** every **3 s** while the app runs; at once at the start,
  after every document, on `POKUŠAJ PONOVO` and on `PROVERI VEZU`. Not below 3 s: a
  third-party L-PFR may touch the card on each `/status`. Each change becomes
  `pfr.status_changed`; `pfr_events` records a state's begin and end (above), never each poll.
- **Timeouts (our choice, nothing is prescribed):** `/status` and `/attention` 3 s; a document
  on the L-PFR 10 s; a document on the V-PFR 30 s. A timeout never means "not signed": the row
  stays `pending` (amendment 2026-12-06).
- **A PFR-state error is not a document error.** `failed` is only for a code that refuses the
  document itself (`2310`, `2800`–`2808`): never retried, the failed-signature dialog. A code
  that says the PFR can't work now (`1300`, `1500`, `2210`, `2400`, `2809`, `2220`, …) is a
  new row status **`blocked`**: the PFR answered without signing, so the receipt certainly
  does not exist; the cart stays open with its items, the till is blocked with the banner
  (amendment 2026-12-16), and when the state passes the cashier issues again: a new row, a new
  `RequestId`. The `blocked` row stays as history.
- **Our own L-PFR and a pulled card:** it watches the reader through PC/SC status change, so it
  knows at once; it drops the PIN from RAM and puts `1300` into `gsc`; after the card is back
  it reports `1500` / `isPinRequired` until `/pin`. `/status` answers from the cached state and
  never touches the card. Signing is atomic: a card pulled during the APDU exchange leaves no
  stored result, `GET /invoices/{RequestId}` answers 404 and the ESIR may send again. The exact
  `1300` → `1500` order after re-insertion: SANDBOX-TESTS 41.
- **Still open (PLANNING 50):** where the V-PFR's certificate is kept.

## Consequences

- Working offline for days on mobile requires an L-PFR the device can reach (on the device
  or a portable unit). The choice of L-PFR is answered in ADR-0015.
- Changes that affect receipt content are labeled `fiscal-impact` and tested on the sandbox.
- **The V-PFR alone is not enough for a physical shop.**
  - The Law on Fiscalization, Art. 6 st. 4 (verified 2026-12-05 in the consolidated text,
    `sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt`): whoever uses a
    V-PFR device must "у сваком свом пословном простору … обезбеди несметан рад и најмање
    један електронски фискални уређај" with its own PFR, one that issues receipts even
    without internet.
  - The exceptions are online-only trade and the sale of a business's own used assets
    ("сопствених коришћених покретних материјалних средстава", added by 138/2022).
  - The penalty is 300,000–2,000,000 RSD for a company (Art. 15 st. 1 t. 4).
  - The ESIR doesn't warn about this: it is the taxpayer's duty (amendment 2026-12-16).
- **No card at all means the V-PFR:**
  - The ESIR imports the `.pfx` once, with its password and the PAC.
  - It keeps them in the OS key store.
  - Rust uses them for client-certificate HTTPS, with the `PAC` header.

## Amendment 2026-12-27: decided on 2026-12-22, written now (audit N-C, N-D, N-J)

- **`messages` of the PFR's answer** is shown, not printed: it is not part of the journal. A
  plain success (empty, `Success`, `Успешно`) goes with the short message after issuing; any
  other text opens the window `Račun izdat` (ADR-0021, "Amendment 2026-12-27: after issuing").
  The text is stored with the receipt.
- **At most 250 lines on a receipt** (the E-SDC guarantees 250). The core refuses the 251st
  before sending (`RECEIPT_TOO_MANY_LINES`); on the screen the adding is disabled with a
  message, by "prevent, don't refuse" (ADR-0026).
- **Field lengths the core checks before sending** (TaxCore, Create Invoice): item `name`
  2048, `cashier` 50, `buyerId` 20, `buyerCostCenterId` 50, `invoiceNumber` 60,
  `referentDocumentNumber` 50, `RequestId` 32. The cashier's name on the receipt is at most 16
  (ADR-0023). The article name is at most 48 on the form (ADR-0034).
- **`Accept-Language`** is `sr-Cyrl-RS;sr-Latn-RS;en-US`. It decides the script of the journal.
  It is set in the configuration only, never per receipt.

## Amendment 2026-12-29: `pfr-sim` in place of the Prism mock

- During development the ESIR runs against **`pfr-sim`**, our fake PFR (ADR-0041), not
  against a Prism mock: Prism returns the same example every time, with no tax calculation
  and no state.
- After it, as before: our L-PFR in stage A, then the sandbox Dev E-SDC and V-SDC.
