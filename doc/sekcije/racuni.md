# Računi: what the section contains

- Status: decided and drawn, 2026-12-13 (ADR-0033, ADR-0025, ADR-0029, ADR-0030, ADR-0031, ADR-0032, ADR-0020 and ADR-0026 still Proposed; ADR-0011 Accepted)
- For: anyone reviewing the section, and the coding agent that implements it
- Canvas: "ECRS · Mali 1024×768 (15″)", page **Računi** (the small info icon before the page title opens this text, in Play mode); the predračun states are on the page **Predračun**

This is the point-by-point summary of the Računi section. Each point says what the user can do,
the rules, where it is decided, where it is drawn, and which issue builds it. The ADRs are the
source of truth: if this text and an ADR disagree, the ADR wins and this text is fixed.

To review: read point by point and write what is missing or wrong next to the point's number
(a comment on the canvas board, or in the chat). A change is decided first, then written into
the ADR, the canvas and this text together.

## 1. Opening Računi and the list

- **What the user can do:** open Računi from the main menu and find **one** receipt: to print a
  copy (point 6), to refund it (points 7 to 9), or to take the next step of an advance (point 11)
  or a predračun (point 10).
- Računi lists every fiscal document issued on this till: sales and refunds, advances, copies,
  predračuni and training receipts.
- **Računi is for finding a receipt; nothing on it adds up money.** No sums, no subtitle, no
  status row, no buyer filter. Totals are only in Izveštaji and the presek (ADR-0024); a buyer's
  advance chain is only in Avansi (ADR-0029), and Računi links to it (point 11).
- The screen: the title `Računi` with the kind tabs on the same line (point 2); under it one search
  field and the period button (point 3); the list (point 4); on the right the panel of the selected
  receipt (point 5).
- A tap on a row selects that receipt and shows it in the panel.
- **Who may:** the journal (search, copy) is open to the cashier and the manager; support only
  reads it. Every cashier may refund (point 9). The ESIR core checks the role on every
  command; the UI only hides what the user can't do.
- Decided: ADR-0033 "Decision", ADR-0020 "By role" (Journal). Drawn: boards
  **Računi · SVE · ПП izabran**, **PC-Racuni**. Built by: no issue yet.

## 2. The kind tabs

- **What the user can do:** show all receipts, or only one kind.
- The kinds are tabs in the header row, on the same line as `Računi`:
  `SVE · Promet · Refundacije · Avansi · Kopije · Predračuni · Obuka`.
- **One tab at a time.** `SVE` is the default and the only label in capitals, a little larger.
  A kind can't be combined with another (Promet + Refundacije); `SVE` covers that case.
- **Kind colours:**

| Kind | Colour |
|---|---|
| Promet | azure `#075985` |
| Refundacije | red `#B91C1C` |
| Avansi | green `#0F766E` |
| Kopije | grey `#4B5563` |
| Predračuni | dark yellow `#A16207` |
| Obuka | violet `#6D28D9` |

- An unselected tab shows its colour as a 5 px bar under the label. The selected tab is filled
  with that colour and has white text. Tabs have no side borders.
- Each document keeps its colour everywhere it appears: Račun azure, Avans green, Predračun dark
  yellow, Obuka violet.
- **The Predračuni tab carries the number of open predračuni** (open and not expired), as a
  reminder; with none open it shows no number. No other tab has a number. There is no separate
  Predračuni menu item.
- Decided: ADR-0033 "Kind: one tab at a time", "Decided the same day, recorded elsewhere",
  ADR-0031 "Four colours, few per screen", ADR-0032 "Where predračuni live". Drawn: boards
  **Računi · SVE · ПП izabran**, **Računi · tab Promet**, **Računi · tab Refundacije**,
  **Računi · tab Avansi · АП izabran**, **Računi · tab Kopije**, **Računi · tab Predračuni**,
  **Računi · tab Obuka**, **Računi, tab Predračuni · broj na tabu**. Built by: no issue yet.

## 3. Search and period

- **What the user can do:** find a receipt by what the buyer brings or says, or narrow the list
  to a period.
- **One field** above the list (`Broj računa, firma, PIB ili skeniraj QR`) finds a receipt by:
  - its number, or the full ПФР number `requestedBy-signedBy-counter`;
  - the buyer's firm name or PIB;
  - a **scanned QR** (the `verificationUrl` printed on the receipt, matched by its `vl=` part).
- The field can be typed into or scanned into; there is no separate Scan button and no separate
  number field.
- **A search looks through all dates**, so the period button shows `Svi datumi` while the field
  holds text. `×` clears the field.
- **The period button**, right of the field: `Sve` (default), `Danas`, `7 dana`, `30 dana`,
  `6 meseci`, `Godina`; each choice has a smaller second line (`poslednjih 7 dana`, …). Picking a
  period clears the search.
- Esc closes the period list, and so does a tap outside it. Esc closes only the topmost layer.
- No quick periods Juče or Ova nedelja, no Od–Do pair.
- Decided: ADR-0033 "One search field and a period button", "Alternatives considered", ADR-0025
  (a receipt found by number, PFR number or QR), ADR-0026 "Esc never throws work away". Drawn:
  boards **Računi · SVE · pretraga PIB-a**, **Računi · SVE · pretraga bez rezultata**,
  **Računi · SVE · lista perioda otvorena**. Built by: no issue yet.

## 4. The list

- **What the user can do:** see at a glance which receipt each row is.
- **First line:** a small chip at the very start with the receipt-kind code (`ПП`, `АП`, `РП`, …)
  in the kind's colour, white text, 11 px; then the date and time; then the kind in words
  (`Promet · prodaja`, `Promet · refundacija`, `Avans · prodaja`, `Kopija · prodaja`, …).
- **Second line:** the number and the cashier.
- **Middle column:** the buyer (`bez kupca` when there is none) and a note. For a predračun the
  note is its state and `važi do` (`Otvoren · važi do 04.01.`).
- **Right column:** the amount, with the payment type under it.
  - Copies, predračuni and training receipts show the amount in grey, because they move no money.
  - Negative amounts are red.
- Type: main text 16 px, secondary text 14 px, weight at least 500. The kind chip is the only
  exception to the 14 px floor.
- Decided: ADR-0033 "The list", ADR-0031 "Readable type, at least 14 px". Drawn: board
  **Računi · SVE · ПП izabran**. Built by: no issue yet.

## 5. The receipt panel

- **What the user can do:** see the selected receipt, follow its links, and act on it.
- **Top (fixed):** the kind code in its colour, the kind in words and the full ПФР number; then
  `Izdat` and `Kupac`, and for a predračun also `Važi do`, `Uplata` and `Poziv`; the last row is
  `Ukupno`, in the same type as the rest. The total is not repeated at the bottom.
- **Middle (the only part that scrolls):**
  - a white box with the items, then how it was paid; a note in green when the receipt was paid
    by advance;
  - under the box, `Veze`: links to the receipts this one refers to and those that refer to it
    (`Poziva se na …`, `Na njega se poziva …`, the original, the copies). A link selects that
    receipt and puts its number in the search;
  - a sale refunded once or more links to every ПР, and in its items box each returned line is
    marked `vraćeno · ПР <number>`, a link to that ПР;
  - for an advance, a green button leads to the whole chain in Avansi (point 11).
- **Bottom (fixed, always visible):** a short explanation when an action is not allowed, then the
  action buttons, in capitals:

| Receipt | Actions |
|---|---|
| ПП | `KOPIJA`, `POVRAĆAJ` (opens Povraćaj; disabled when every line is returned) |
| ПР | `KOPIJA` (КР), `OTVORI ORIGINAL` |
| КП, КР | `OTVORI ORIGINAL` |
| АП | `NOVA UPLATA` (АП), `ISPORUKA` (АР + ПП), `KOPIJA` |
| АР | `KOPIJA` |
| РП | by state (point 10): `→ RAČUN`, `→ AVANS`, `ŠTAMPAJ PONOVO`, `OTKAŽI` |

- Decided: ADR-0033 "The detail panel", ADR-0031 "Detail panels: total on top, buttons always
  reachable", "Action buttons in capitals", ADR-0025 "Afterwards", ADR-0029 "Finding a chain".
  Drawn: boards **Računi · SVE · ПП izabran**, **Računi · tab Promet**,
  **Računi · tab Refundacije**, **Računi · tab Kopije**, **Računi · tab Avansi · АП izabran**,
  **Računi · tab Avansi · АР izabran**, **Računi · tab Predračuni**. Built by: no issue yet.

## 6. Kopija

- **What the user can do:** give the buyer another paper of a receipt.
- **Kopija asks first:** every `KOPIJA` (on a ПП, ПР, АП or АР) opens the dialog
  `Štampati kopiju?` with the receipt (kind code, kind, ПФР number, date, amount) and
  `Kopija nije fiskalni račun. Izdaje se nova kopija (КП) i štampa.` (КР for a ПР or АР).
  - `OTKAŽI`, Esc and a tap outside close it; nothing is sent or printed.
  - `ŠTAMPAJ KOPIJU` issues one copy, a new document signed by the PFR that references the
    original, and prints it. It is disabled from the first tap, so a double tap gives one copy.
  - The panel then says `Kopija КП <number> odštampana`, and the copy appears under `Veze` and
    in the Kopije tab.
- Why it asks: every copy is a new PFR document; a mis-tap should not cost one. There is no limit
  on the number of copies; each one is confirmed.
- **The original's stored journal is never reprinted as a copy.** A buyer who asks for another
  paper always gets a КП or КР through the PFR.
- A receipt that did not print is given again the same way, as a copy through the PFR; the journal
  marks it `not printed` until its copy is printed.
- A КП or КР has only `OTVORI ORIGINAL`.
- Tests: `doc/testovi/racuni/` R-01 (the dialog), R-02 (the КП under the rules); rules K in
  `doc/testovi/propisi.md`.
- Decided: ADR-0033 "Kopija asks first", ADR-0020 "One paper per receipt", "When a receipt didn't
  print". Drawn: boards **Računi · tab Promet**, **Računi · Promet · KOPIJA: potvrda**,
  **Računi · tab Kopije**, **Računi · tab Refundacije**. Built by: no issue yet.

## 7. Povraćaj: opening it, the reason and the lines

- **What the user can do:** refund a receipt, all of it or some of its lines.
- **Povraćaj is part of Računi**, not an item in the side menu. It always starts from the original:
  Računi → a ПП → `POVRAĆAJ`. `NAZAD` goes back to Računi with the same receipt selected.
- Only receipts in this till's journal can be refunded (also those signed by a replaced PURS card
  of this till).
- **The cashier first picks the reason;** it decides what the core issues:

| Reason | The core issues | Buyer ID | Lines |
|---|---|---|---|
| `Vraćanje robe` (money back) | ПР with the reference | the buyer's document (point 8) | the chosen lines, each whole |
| `Zamena robe` (exchange) | ПР for the returned lines, then Prodaja for the new goods (a normal ПП) | as for a return | the chosen lines |
| `Greška na računu` (cancellation) | ПР with `10:<own PIB>`, then the correct receipt | own PIB, filled in and locked | all lines, locked |

- **Lines come only from the original receipt:** name, GTIN, unit price, discount and tax label
  exactly as on the original, never from today's catalog.
- **Partial returns by whole lines only.** A line goes back with all its quantity or not at all.
  A tap on a line (the whole row) chooses it, a second tap un-chooses it. There is no quantity to
  type, so Povraćaj has **no keypad**. `Vrati ceo račun` chooses every line not yet returned.
- **A receipt can be refunded several times**, each time other lines; a line is never refunded
  twice. An already returned line stays in the list, greyed and not choosable, with a link to its
  ПР.
- A receipt refunded in full still opens, but shows `Ceo račun je vraćen` and nothing can be
  chosen; `POVRAĆAJ` on it in Računi is disabled with that line as the reason.
- A buyer who returns 1 of 2 pieces on one line: `Zamena robe`, the whole line goes back and the
  piece kept is sold again on a new ПП.
- Decided: ADR-0025 "Decision", "Consequences". Drawn: board **Povraćaj · vraćanje robe**
  (**PC-Povracaj**). Built by: no issue yet.

## 8. Povraćaj: the buyer's ID and how the money goes back

- **What the user can do:** enter the buyer's document, and see where the money goes.
- **The buyer's ID:**
  - required when the money goes back in cash;
  - visible but optional when it goes back to a card or an account (PURS question 21);
  - a natural person is never identified by JMBG;
  - the type from the codebook (all 19 codes), the number checked by the core (PIB 9 digits with
    its check digit, JMBG 13 with its check digit, the others not empty; `BUYER_ID_INVALID`);
  - if the original had a buyer ID, it is filled in. Changing the type clears the number.
- **Money goes back only the way it came:** only to the payment types the original was paid with,
  and never more per type than is left in it. The UI never offers another type
  (`REFUND_PAYMENT_TYPE_NOT_PAID`).
  - One payment type: one read-only line, `Vraća se: Kartica 1.250,00`.
  - Several types and the refund doesn't need all of them: one row per first type, each showing
    the whole result (`Prvo gotovina`, `Prvo kartica`); the default is Gotovina when the original
    has cash. Nothing is typed, there is no free split.
  - When the refund needs every type in full, there is no choice: the payments mirror the original.
- **The exception `Drugi način plaćanja…`** (a small button under the rows), when the original way
  is impossible: first the warning `Novac se vraća kako je naplaćen …` with `Odustani` as the
  default (Enter, Esc), then the reason (`Kupac nema karticu`, `Kartica ugašena`,
  `Terminal odbija povraćaj`, `Drugo` + text), then the manager's 6-digit exception PIN if the
  setting asks for it, then the types the original was not paid with, Gotovina first.
  - The setting (Podešavanja → Povraćaj, manager only): `Uz PIN za izuzetke` (default),
    `Bez PIN-a`, `Zabranjeno` (no button).
  - Every exception goes to the audit log and to the presek
    (`Povraćaj drugim načinom: 1 · 700,00`).
- **Cash part:** the drawer opens and the КР for the buyer's signature prints right after the ПР.
  **Card part:** the cashier refunds on the terminal (`Vrati na terminalu: Kartica 100,00`); no КР
  when nothing goes back in cash.
- The amount always equals the chosen lines' total.
- Decided: ADR-0025 "The buyer's ID", "How the money goes back", ADR-0030. Drawn: board
  **Povraćaj · vraćanje robe** (**PC-Povracaj**). Built by: no issue yet.

## 9. Povraćaj: exchange, cancellation, who may, afterwards

- **Exchange:** the ПР is paid back as a return; then Prodaja opens with
  `Zamena: 1.250,00 RSD vraćeno` above the receipt, and the new goods are a normal ПП. The cashier
  takes or gives back only the difference.
- **Cancellation (`Greška na računu`):** only the whole receipt, lines and buyer ID locked. The
  screen shows the guide's rule: re-issuing with a buyer ID the original didn't have is allowed
  only right after the sale. After the ПР, Prodaja opens with the same lines for the correct
  receipt.
  - When the original carries a `10:` PIB, the result offers `Obaveštenje kupcu`: a printed or
    e-mailed notice with both receipt numbers, kept in the journal.
  - A wrong refund is cancelled the same way (another ПР with our PIB); manager only until PURS
    question 22 is answered.
- **Who may:** every cashier, with no permission and no manager's PIN (user, 2026-12-14,
  confirmed 2026-12-17; ADR-0020, ADR-0025). The ПР carries the logged-in cashier.
- **Which PFR:** the active one (PURS question 15).
- **Afterwards:** the result shows the ПР's PFR number and, for cash, that the КР is printed and the
  buyer signs it. In Računi the ПР links to its original and the original to every ПР (point 5).
  The goods go back to stock (ADR-0020); the refund counts on the day it is made (ADR-0024).
- Decided: ADR-0025 "Exchange", "Cancellation (Greška na računu)", "Who may", "Which PFR",
  "Afterwards", ADR-0020 (roles, stock). Drawn: board **Povraćaj · vraćanje robe**
  (**PC-Povracaj**). Built by: no issue yet.

## 10. Predračuni in Računi

- **What the user can do:** find a predračun, see its state, turn it into a receipt or an advance,
  print it again, or cancel it.
- The Predračuni tab has every predračun issued on this till, whatever its state; the state is
  written in the row (point 4). A predračun is seen and used only on the till that issued it.
- **States and actions:**

| State | Meaning | Actions |
|---|---|---|
| `Otvoren` | issued, nothing linked | `→ RAČUN`, `→ AVANS`, `ŠTAMPAJ PONOVO`, `OTKAŽI` |
| `Otvoren · istekao` | open, `važi do` has passed (shown, not stored) | as `Otvoren`; → Račun and → Avans after `Predračun je istekao 15.01. Nastaviti?` |
| `U avansu` | an АП was issued from it; followed in Avansi | `OTVORI AVANS`, `ŠTAMPAJ PONOVO`; `OTKAŽI` disabled, with the reason |
| `Realizovan` | the final ПП was issued | `ŠTAMPAJ PONOVO`; `OTKAŽI` disabled, with the reason |
| `Otkazan` | cancelled, with its РР | `ŠTAMPAJ PREDRAČUN`, `ŠTAMPAJ РР` |

- There is no legal expiry: a predračun stays open until it is used or cancelled.
- **`→ RAČUN`** loads the items and the buyer into Prodaja (header `RAČUN · po predračunu <counter>`);
  **`→ AVANS`** into + NOVI AVANS (only with the Advanced class). Any change to the items first asks
  `Izmena prekida vezu sa predračunom <counter>. Nastaviti?`; changing the buyer does not.
- **`OTKAŽI`**, only while nothing is linked, opens `Otkazati predračun?`:
  `Otkazati predračun <counter>? Poreskoj se šalje storno (РР).` with `OTKAŽI I ŠTAMPAJ`,
  `OTKAŽI BEZ ŠTAMPE` and `NAZAD`. Both first send an РР (same items and buyer ID, referencing the
  РП, no money, no tax); the first then prints it. The state becomes `Otkazan`. Cancelling only
  locally is not offered.
  - The dialog closes with `NAZAD`, Esc and a tap outside it; Esc closes the topmost layer first.
- **`ŠTAMPAJ PONOVO`:** the stored journal text again, with `ПОНОВЉЕНА ШТАМПА` below the end line.
  No new РП, and not a Копија.
- **`ŠTAMPAJ РР`** on a cancelled predračun, any time: the stored РР text; the first print carries
  `Predračun <counter> je otkazan.`, from the second on `ПОНОВЉЕНА ШТАМПА`.
- A predračun is in no sales, cash or tax total, and changes no stock.
- Tests: `doc/testovi/predracun.md`.
- Decided: ADR-0032 "Where predračuni live", "A predračun record", "Actions on an opened
  predračun", ADR-0033 "The detail panel", ADR-0029 (`Otvori avans` on Računi). Drawn: boards
  **Računi · tab Predračuni**, **Računi, tab Predračuni · broj na tabu**,
  **Predračun u avansu**, **Istekao predračun**, **Realizovan predračun**,
  **Otkaži predračun · potvrda**, **Otkazan predračun**, **→ Račun po predračunu K1-20**,
  **→ Avans po predračunu K1-20**. Built by: no issue yet.

## 11. Advances in Računi

- **What the user can do:** find an advance receipt, go on with its chain, or print a copy.
- An АП offers `NOVA UPLATA` (a new АП on the chain), `ISPORUKA` (АР + ПП) and `KOPIJA`; an АР only
  `KOPIJA` (point 5).
- `Veze` shows both directions: what the receipt refers to and what refers to it (several when an
  АР has both a ПП and a later АР), each opening that receipt.
- A green button (`Ceo avans K1-14 …`) opens the whole chain in Avansi. The chain itself, its
  articles and its sums are only in Avansi.
- A ПП paid by advance shows the advance note in green in its items box.
- **A wrong АП** (a cashier's mistake) is corrected from Računi, not from Avansi: an АР with
  `10:<own PIB>`, referencing the wrong АП, with all its items; allowed only while the wrong АП is
  the chain's tail. Where its button sits in Računi is not decided (point 12).
- Decided: ADR-0033 "The detail panel", ADR-0029 "Finding a chain (Avansi)", "Cancelling a wrong
  АП". Drawn: boards **Računi · tab Avansi · АП izabran**, **Računi · tab Avansi · АР izabran**.
  Built by: no issue yet.

## 12. Data and the core

- **Search:** the core searches across all of this till's receipts: number, ПФР number, buyer name,
  PIB and the verification URL, with an index in `esir.db`, not tied to the period.
- **The journal:** every receipt with its journal text and verification URL is kept in `esir.db`,
  searchable on the device, at least the last 30 days; reprints, refunds and reports use it. Issued
  receipts and the journal are never changed: a mistake is corrected with a refund or cancellation
  receipt.
- **`esir-api`:** `journal.search`, `receipt.copy`; `receipt.find { pfrNumber | verificationUrl }`,
  `receipt.refundable { receiptId }`, `receipt.refund { receiptId, reason, lines, buyerId,
  firstPaymentType? }`. Errors: `RECEIPT_NOT_FOUND`, `REFUND_LINE_ALREADY_REFUNDED`,
  `REFUND_PAYMENT_TYPE_NOT_PAID`, `BUYER_ID_REQUIRED`, `BUYER_ID_INVALID`, `NOT_ALLOWED`,
  `MANAGER_PIN_INVALID`.
- The core keeps, per original line, the ПР that returned it, and per original receipt the money
  already refunded per payment type.
- A predračun record keeps the signed РП, važi do, the payment details, the notes, the stored
  journal text and the links to the ПП / АП made from it.
- Copies, predračuni and training receipts are not sales and change no stock.
- Every receipt stores which PFR signed it; a refund or a copy references the original by its
  number.
- Decided: ADR-0033 "Consequences", ADR-0011 "The ESIR's electronic journal", ADR-0020 (journal,
  receipt types, `esir.db`), ADR-0025 "`esir-api`", ADR-0030 "One check in the ESIR core",
  ADR-0032 "A predračun record". Built by: no issue yet.

## 13. Not in this section, or later

| What | Where |
|---|---|
| Training mode (ОП, ОР): decided in ADR-0038 (a till mode for the first days; in Računi an ОП has POVRAĆAJ while training runs, nothing after) | ADR-0038 |
| Where the button for cancelling a wrong АП sits; how the chain continues after it | ADR-0029; PURS-QUESTIONS 27 |
| Refund of a receipt not in this till's journal (another till or ESIR, an old fiscal register) | PLANNING 36, 6 |
| A shop's return period, shown or enforced in Povraćaj | PLANNING 7 |
| Refund of a receipt issued before a tax-rate change | PLANNING 8, PURS-QUESTIONS 20 |
| Buyer ID on a refund to a card or account | PURS-QUESTIONS 21 |
| Exchange as ПР + ПП | PURS-QUESTIONS 19 |
| Cancelling a wrong refund | PURS-QUESTIONS 22 |
| A refund or copy on another PFR than the original's | PURS-QUESTIONS 15 |
| The reprint after a printer failure is a Копија | PURS-QUESTIONS 17; checking the printer before signing: PLANNING 25 |
| How long the journal stays on the till beyond 30 days | PLANNING 9 |
| Predračun: payment element on РП and РР, АП → РП reference, buyer ID on РР | PURS-QUESTIONS 29, 30, 31 |
| Predračun output beyond the receipt printer (`Štampaj na…`, PDF, e-mail) | PLANNING 27 |
| A predračun or an advance used on another till | PLANNING 28, 18 |
| Totals of a day or a period | Izveštaji and the presek (ADR-0024), not Računi |

## 14. Where everything is

| What | File |
|---|---|
| Računi: tabs, search, period, list, panel, actions, Kopija | `doc/adr/0033-racuni-finding-a-receipt.md` |
| Povraćaj: reasons, lines, buyer ID, money back, exchange, cancellation, `esir-api` | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| Money goes back the way it came, the exception and its setting | `doc/adr/0030-money-goes-back-the-way-it-came.md` |
| Predračuni: states, actions, Otkaži and РР | `doc/adr/0032-proforma.md` |
| Advances: the chain, links, a wrong АП | `doc/adr/0029-advances.md` |
| The journal, copies, roles, stock by receipt type | `doc/adr/0020-five-parts.md`, `doc/adr/0011-pfr-integration.md` |
| Totals and the presek | `doc/adr/0024-sales-reports-and-day-closing.md` |
| Esc and guarded input | `doc/adr/0026-guarded-input-and-plain-messages.md` |
| Screen rules (48 px, capitals, colours, detail panels, 14 px) | `doc/adr/0031-screen-sizes-and-scaling.md`, the `ecrs-screens` skill |
| What we have and what is missing | `doc/audit/2026-12-10-gap-audit.md` |
| Tests | `doc/testovi/racuni/` (R-01, R-02), `doc/testovi/predracun.md`, `doc/testovi/propisi.md`, `doc/testovi/avansi/` (cases 4, 7: КР) |
| The issues that build it | none yet (`doc/issues/README.md`) |
| Open items | `doc/PLANNING.md` (6, 7, 8, 9, 18, 25, 26, 27, 28, 36), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (15, 17, 19, 20, 21, 22, 27, 29, 30, 31) |
