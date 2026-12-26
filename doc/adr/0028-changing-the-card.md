# ADR-0028: Changing the card (security element)

- Status: Accepted 2026-12-24
- Date: 2026-12-05
- Builds on: ADR-0006 (sync to our backend), ADR-0011 (PFRs, the journal), ADR-0015 (L-PFR,
  `fiscal.db`, audit packages), ADR-0018 (license), ADR-0020 (screens), ADR-0026 (PIN)

## Context

- **Every card is replaced at some point.**
  - Its certificate lasts at most 4 years. After that the card can't sign. A new card can be
    requested at most 30 days before the old one expires (guide *Обавезе обвезника
    фискализације*, Jan 2025, p. 18).
  - It is also replaced when it is lost, stolen, damaged, locked by wrong PINs (`2110`), when
    the PIN is forgotten, or when the shop moves to other premises (same guide, pp. 18–19).
    A lost, stolen or destroyed card must be reported to PURS within 3 days.
  - The V-PFR's `.pfx` file is a card too, with the same 4-year limit (ADR-0011).
- **What belongs to one card** (TaxCore docs, `sources/taxcore-en/`):
  - Its UID (JID). It is in every receipt number: `requestedBy-signedBy-counter`
    (*SDC Invoice Number*).
  - The receipt counters. They count receipts "issued with that combination of secure
    element UIDs" (*Invoice Counter*), so a new card starts again from 1.
  - The PIB, company name, premises name, address and municipality, read from the card
    (guide v1.17, 10 П8–П13). The card is personalized for one premises.
  - The amount limit. Proof of audit is written to this card only (End Audit APDU).
  - SUF's initialization commands (tax rates, verification URL, time server) are generated
    for each new card (*Get Initialization Commands*).
  - On a USB local audit, the files go into a folder named after the card's UID (guide 13 П6).
- **The guide requires** (v1.17, 10 П22, mandatory): "Променом паметне картице Л-ПФР не
  обуставља интернет или локално ишчитавање података из интерне меморије". So after a card
  change, our L-PFR must go on sending the old card's audit packages.
- **What of ours is tied to the card today:**

  | Our data | Tied to the card? | What a new card changes |
  |---|---|---|
  | `esir.db` `receipts.invoice_number`, `counter` | Yes, the UID is inside | New receipts get the new UID and a counter from 1. Old ones stay as they are |
  | `esir.db` journal: which card signed | Only inside `invoice_number` and `raw_response`; no column | Needs a column and a table (below) |
  | Refunds and copies of old receipts | Only by the reference string | Nothing: the reference is the old PFR number, the copy is the stored response |
  | Reports, cashier sessions | No | Nothing, they span both cards |
  | L-PFR `fiscal.db`: audit packages, commands, tax rates | Yes, per card | Kept per UID; the old card's packages keep going to SUF |
  | PIN | Yes | The new card's PIN, in RAM only (ADR-0026) |
  | License (ADR-0018) | No, on purpose: PIB + device | Nothing, if the PIB is the same |
  | Back office `devices` (ADR-0018) | Records the card JID | A history of cards per register |

## Decision

### The Kartica page

A tab of Podešavanja, **L-PFR**, for a manager (user's decision, 2026-12-17: no screen or menu
entry of its own; before that a page `Kartica`). It reads the L-PFR's `/status` and `/mgmt/v1`
(ADR-0015) through the ESIR core. The tab has three views, each fits the screen without
scrolling:

1. **Stanje** (opens first):
   - **The card in the reader:** PIB, company, premises name and address (from the card),
     UID, certificate valid until (with the days left), PIN entered or not, how much of the
     amount limit is used, and the last receipt number signed with it. With the V-PFR: the
     same from the `.pfx` certificate.
   - **Sent to PURS (SUF):** receipts sent and confirmed, receipts waiting, the oldest
     waiting one with the 5-day limit (Law čl. 8: "najstariji neposlat račun: pre 2 dana,
     rok 5 dana"), the last proof of audit.
   - The note to request a new card shows here only from 45 days before the expiry (the
     table below), with the first day it can be requested (expiry − 30 days).
2. **Zamena kartice:** the checklist (below), with **Pripremi zamenu kartice**.
3. **Ranije kartice:** UID, used from–to, receipts signed, and whether all their audit
   packages reached SUF.

What waits for our server (the outbox, ADR-0006) is not shown here: it does not belong to the
card, and the status dialog on Prodaja has it (`Sinhronizacija`).

### When the warnings start

| When | Where | Text |
|---|---|---|
| 45 days before expiry | Kartica page, problems list, back office | "Kartica ističe 14.01.2027. Nova se može tražiti od 15.12.2026." |
| 30 days before | also on the sale screen's status bar, once a day | "Zatražite novu karticu na portalu ePorezi (ESF)." |
| 7 days before | as above, red | "Kartica ističe za 7 dana. Bez nove kartice kasa ne može da izdaje račune." |
| Expired (`2809`) | blocks issuing | "Kartica je istekla. Ubacite novu karticu." |

The expiry date is read from the card's certificate by the L-PFR and pushed to our backend
with the status, so the back office warns the owner for every register too.

### Before changing the card (planned: expiry, moving premises)

The ESIR core runs these steps on **Pripremi zamenu kartice**. Each turns green on its own;
the page says "Možete izvaditi karticu" only when steps 1–2 are green. (Sending the outbox to
our server was step 3 until 2026-12-17: dropped, the outbox does not depend on the card.)

1. **Send everything to PURS.** The L-PFR sends every audit package of this card and waits
   for SUF to confirm them. Offline: a local audit to USB (ADR-0015).
2. **Finish the audit on the old card.** The proof of audit can only be written to the card
   that signed, so this is the last chance (End Audit APDU).
4. **Take out the old card, put in the new one, type its PIN.**
5. **Stay online until the new card is ready.** The L-PFR fetches the new card's
   initialization commands; until the tax rates arrive it answers `2400`, and the ESIR
   shows "Nova kartica čeka podešavanje od Poreske uprave. Proverite internet."
6. **The ESIR checks the new card:**
   - the PIB must be the same, else `LICENSE_WRONG_COMPANY` (ADR-0018);
   - another premises name or address: a warning the manager must confirm ("Nova kartica
     je za drugi prostor: …").
8. **A test is not needed:** the next receipt shows the new UID; the page shows "Prvi račun
   sa novom karticom: …".
9. **Reminder:** the old card goes back to PURS after it is revoked through ESF (guide
   *Обавезе*, p. 19). The page keeps the reminder until the manager ticks it.

### Unplanned (lost, stolen, broken, locked)

- The old card's unsent audit packages stay in `fiscal.db` under its UID and keep going to
  SUF with the new card's token (10 П22). Whether SUF accepts another card's packages with
  this token is PURS question 23; until it is answered, the fallback is the local audit to
  USB, uploaded through the portal.
- The old card's proof of audit can't be written any more. Our L-PFR deletes those packages
  when SUF reports them received (status 4, PURS question 13), not on a proof of audit.
- ~~The page shows the help text: report the lost card to PURS within 3 days, then request a
  new one.~~ Dropped 2026-12-17 (PFR audit F-09): reporting the card is the taxpayer's duty,
  not the till's; no help text.

### Data changes

- **`esir.db`:**
  - New table `secure_elements`: `uid` (PK), `kind` (card, pfx), `pib`, `company`,
    `premises`, `address`, `valid_until`, `first_receipt_at`, `last_receipt_at`, `replaced_at`,
    `returned_at`, `synced_at`.
  - `receipts.signed_by` (the UID that signed, FK → `secure_elements`), filled from the PFR
    response. Reports and the journal can filter by card.
- **L-PFR `fiscal.db`:** audit packages, commands and proof-of-audit state carry the card's UID;
  the uploader goes through every UID that has unconfirmed packages, not only the card in the
  reader.
- **Our backend:** `secure_elements` per register, synced like the rest; the back office shows
  the card history and the expiry dates of every register.
- **`esir-api`:** `card.status`, `card.prepare_change` (starts steps 1–2, returns each step's
  state), `card.history`. Errors: `CARD_CHANGE_PENDING` (packages still unsent),
  `CARD_OTHER_COMPANY`, `CARD_OTHER_PREMISES` (warning).

## Consequences

- A card change is planned weeks ahead, and the owner sees it on every register and in the
  back office.
- Nothing in the journal, the reports, refunds or copies depends on which card is in the
  reader; only new receipt numbers change.
- The L-PFR must handle several UIDs in `fiscal.db` at once. `lpfr-tester` gets a scenario:
  a card change with unsent packages, then the new card, then all packages of both reach SUF.
- The license survives a card change (ADR-0018 already chose PIB + device).

## Alternatives considered

- **Block the card change until every package is confirmed:** impossible for a lost or broken
  card, and 10 П22 says the L-PFR must go on sending anyway. So it is a checklist with
  warnings, not a lock.
- **No page, only warnings:** the manager couldn't see why the change isn't ready, or what
  still waits for PURS or for our server.
