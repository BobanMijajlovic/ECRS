# Avansi: what the section contains

- Status: decided and drawn, 2026-12-15 (ADR-0029, ADR-0025, ADR-0032, ADR-0033, ADR-0030 still Proposed)
- For: anyone reviewing the section, and the coding agent that implements it
- Canvas: "ECRS · Mali 1024×768 (15″)", page **Avans** (the Avansi menu and its example advances); Refundacija avansa and Poništavanje avansa are on the page **Prodaja**, the predračun question on the page **Predračun**

This is the point-by-point summary of the Avansi section. Each point says what the user can do,
the rules, where it is decided, where it is drawn, and which issue builds it. The ADRs are the
source of truth: if this text and an ADR disagree, the ADR wins and this text is fixed.

To review: read point by point and write what is missing or wrong next to the point's number
(a comment on the canvas board, or in the chat). A change is decided first, then written into
the ADR, the canvas and this text together.

## 1. The Avansi menu

- **What the user can do:** open Avansi from the side menu (right after Prodaja), find an
  advance, see its articles and its receipts, and start the next step on it.
- Shown only when the till is licensed for the Advanced ESIR class (АП and АР are required for
  that class, checklist П9, П10, П15, П20).
- Header: `Avansi`, under it `za novu uplatu, isporuku robe ili povraćaj novca`, and
  `+ NOVI AVANS` (point 6).
- Buttons, titles and messages say `avans`; the codes АП, АР, ПП appear only in the kind chips and
  on the printed receipts.
- **No own number:** an advance is named by the PFR number of its first АП (full in the chain
  view, the tail `…-20` in notes and dialogs). Nothing of our own is printed for it.
- **One till:** a till sees and uses only its own advances; the back office sees them through sync.
- Decided: ADR-0029 "The advance chain is a record in the ESIR core", "Issuing an advance (АП)",
  "Several tills". Drawn: boards **Avansi (meni)**, **PC-Avans**. Built by: no issue yet.

## 2. Finding an advance: search and list

- **Search:** `Skeniraj QR sa bilo kog računa avansa ili ukucaj`, placeholder
  `ПФР broj, ime, telefon ili PIB`. It finds the whole advance from the PFR number of any of its
  receipts (whole or part, or the scanned QR code), the buyer's name, phone or buyer ID. `×` clears it.
- **Filters:** `Otvoreni (n)` and `Svi`. A closed advance is shown under `Svi` but nothing can be
  linked to it.
- **A row:** the first АП's PFR number, the buyer, the articles, `N računa · poslednji dd.mm.`, the
  amount available and the state (`Otvoren`, `Zatvoren`); found by a receipt, the row adds
  `pronađen po АП2 …-34`.
- The list is newest first.
- Nothing is selected until the cashier taps a row; a search or scan with one hit selects it.
- **A scanned receipt that is not the last one:** the banner `Skeniran je АП1 …-20 od 24.11. To nije
  poslednji račun u avansu. Sledeći račun poziva se na poslednji: АП3 …-34 od 28.11.`; that receipt
  is marked `SKENIRAN` and the advance opens on its receipts.
- **Nothing to link:** `Račun …-18440 nije deo avansa` (a receipt that is not an advance), or
  `Nema avansa za „…“` with what to try.
- Decided: ADR-0029 "Finding a chain (Avansi)". Drawn: board **Avansi (meni)**. Built by: no issue yet.

## 3. The advance: header and balances

- **Header:** only the first АП's PFR number, in one row; under it the buyer line: name, phone,
  buyer ID and `po predračunu …-17` when the advance was made from a predračun.
- **Balances:** `Uplaćeno`, `Iskorišćeno`, `Vraćeno`, `Na raspolaganju`.
- **The row under the header:** on the left the red framed trash button (at least 56 px), which
  is Refundacija avansa (point 9), shown only while the advance is open and has money available;
  on the right `Uplaćeno: Gotovina · Kartica`, the payment types paid.
- No state pill: the state is in the list and, for a closed advance, in the banner `Avans …-15001
  je zatvoren 01.10. Na njega se ne može vezati novi račun. Za novu uplatu kupca izdaje se novi avans.`
- **On Mali (1024×768):** the articles and the receipts are two tabs, `Artikli · n` and
  `Računi · n`. The advance opens on Artikli, or on Računi when it was found by scanning a receipt.
  An advance without articles shows no article list.
- **Example advances on the boards**, each selected: `…-17902` one АП; `…-20` three АП; `…-150390`
  partly delivered (Ormar delivered, Krevet and Komoda wait, available 20.000,00); `…-150400`
  2 chairs, one delivered, available 200,00; `…-15001` closed, under `Svi`.
- Decided: ADR-0029 "Finding a chain (Avansi)", "Refundacija avansa in the Vrsta računa list".
  Drawn: boards **Avans samo kreiran**, **Avans sa doplatama**, **Delimično isporučen avans**,
  **Avans posle prve isporuke**, **Zatvoren avans**. Built by: no issue yet.

## 4. Artikli u avansu

- `n artikala · cene iz avansa`, then each line as on a receipt: the name, `quantity × price` (the
  price stored on the advance, not today's catalog price) and the amount. No tax label, no
  delivery column, no Ukloni.
- A delivered article gets one small line under it, `Isporučeno: 1` (only the delivered quantity,
  no "od"); nothing while it all waits.
- At the bottom: `Ukupno … · isporučeno …` and `Preostalo za uplatu …` (articles − paid + refunded).
- **The list never changes in an open advance:** it comes from the first АП; articles are never
  added and never removed. A buyer who no longer wants an article leaves it off at pickup in
  Račun po avansu (point 8), or takes the money back with Refundacija avansa (point 9).
- Decided: ADR-0029 "Finding a chain (Avansi)" (Artikli u avansu), "Articles are not added to an
  open chain", "Articles are not removed from an open chain". Drawn: boards **Delimično isporučen
  avans**, **Avans posle prve isporuke**. Built by: no issue yet.

## 5. Računi u avansu: the chain of receipts

- Every receipt from the first down: the kind chip, date and time, PFR number, payment type,
  amount (an АР in red, negative), and what it references (`poziva se na АП1 …-20`, the first one
  `prvi u avansu, bez veze`).
- The АП/АР line is drawn as a line of dots; a ПП hangs under the АР it references. АП and АР are
  green, a ПП is in the Račun azure `#075985`.
- The last receipt is marked `POSLEDNJI`; under it, while the advance is open, a dashed line
  `Sledeći račun poziva se na АП3 …-34 · 28.11. 10:12` and `Nova uplata, isporuka ili povraćaj.
  Kasa bira poslednji račun u avansu, kasir ne bira vezu.`
- A tap on a receipt opens it in Dokumenti.
- **The cashier never picks a reference:** every next receipt references the advance's last
  receipt, chosen by the core, so a receipt is never linked twice.
- Decided: ADR-0029 "Finding a chain (Avansi)", "Issuing an advance (АП)" (Next АП), ADR-0033
  "Decided the same day, recorded elsewhere" (each document keeps its colour). Drawn: boards
  **Avans sa doplatama**, **Delimično isporučen avans**, **Avans posle prve isporuke**.
  Built by: no issue yet.

## 6. Actions: each one leads to Prodaja

- `+ NOVI AVANS` opens Prodaja with `Vrsta računa` = Avans, empty cart, nothing else set.
- `NOVA UPLATA` (open advance) opens Prodaja with **Doplata avansa** on that advance (point 7).
- `RAČUN` (open advance) opens Prodaja with **Račun po avansu** on that advance (point 8).
- The trash button opens **Refundacija avansa** on that advance (point 9).
- The same screens are reached from the `Vrsta računa` list on Prodaja (`Iz postojećeg`:
  Doplata avansa, Račun po avansu, with the `Izaberi avans` picker; `Povraćaj` → `Avans`:
  Refundacija avansa, Poništavanje avansa). Both ways lead to the same screen.
- The app switches to the Prodaja menu; there is no NAZAD back to Avansi. After issuing, or after
  OČISTI (the trash button on Prodaja), Prodaja stays on Račun.
- No dialogs for these inside Avansi: no Nova uplata dialog, no Otkaži avans dialog.
- `ŠTAMPAJ KARTICU`: the Kartica avansa, every receipt of the advance with PFR number, date, amount
  per tax label and the verification URL as plain text, the buyer and the state, marked
  `OVO NIJE FISKALNI RAČUN`; its own title, no QR code, no `КРАЈ ФИСКАЛНОГ РАЧУНА` line; not
  fiscal, nothing goes to SUF. The wait dialog says `Štampa se kartica avansa…`.
- The Avans actions in `Vrsta računa` exist only with the Advanced class; the four `Iz postojećeg`
  actions and the Povraćaj ones are off on Naplata.
- Decided: ADR-0029 "Issuing an advance (АП)" (+ NOVI AVANS in Avansi opens Prodaja; Nova uplata
  and Isporuka also start from Prodaja), "Kartica avansa", ADR-0032 "Issuing: Prodaja and
  Naplata". Drawn: boards **Avansi (meni)**, **Prodaja · Novi avans**, **Prodaja · Doplata avansa …-20**,
  **Prodaja · Račun po avansu …-20**, **Prodaja · vrsta računa: lista otvorena**,
  **Prodaja · Račun po avansu: izbor avansa**, **Prodaja · izbor avansa: PREGLED avansa …-150455**.
  Built by: issue predracun 5 (the list itself; the Avans entries come with the advance issues).

## 7. A new advance and Doplata avansa (on Prodaja)

- **A new advance (first АП):** the cashier types only the amount received and pays as usual; all
  payment types. The articles are optional and only a proposal: they become the advance's
  article list and are printed on the АП (on by default, the cashier can turn it off).
- The core builds the `10:`–`13:` advance items itself, never typed: split over the tax labels in
  proportion to the articles (rounding to the label with the largest share; a tie Ђ, Е, Г, А);
  without articles one item at the label the cashier picks, default Ђ.
- An advance is issued for what was paid, also less than the articles: `ŠTAMPAJ AVANS` is on as
  soon as one payment is entered.
- On Naplata the Avans card (`UPLAĆENO`, `KUPAC`, `NAPOMENA`) opens `Podaci avansa`: `Uplaćeno
  dana`, the buyer document, the note (two lines, 500 characters, printed as `Напомена: …`).
- **Doplata avansa:** money only, on the chosen advance, never a new article. It goes at one tax
  label already on the advance (with several, the one with the largest article sum is
  preselected; without articles, the label of the first АП) and references the advance's last
  receipt.
- **Never more than what is left:** above `preostalo` the red line `Najviše <preostalo>` turns
  `ŠTAMPAJ AVANS` off. An advance without articles has no limit.
- **`Uplaćeno dana`** on every payment type: today back to 30 days, never later than today, never
  before the advance's last receipt. Past the deadline (the next working day after the payment) a
  yellow warning and one more confirmation; the presek counts `Avansi posle roka`.
- **Buyer ID:** given on the first АП, it goes on every later receipt of the advance, locked.
- Decided: ADR-0029 "Issuing an advance (АП)", "Payment date". Drawn: boards
  **Prodaja · Novi avans**, **Prodaja · Doplata avansa …-20**. Built by: no issue yet.

## 8. Račun po avansu: delivery (on Prodaja)

- Prodaja loads every article of the advance still waiting, at the price stored on the advance,
  with the source line `Avans <PFR number>`.
- **Items are locked:** a tap offers only `UKLONI STAVKU`; no quantity, price or discount change;
  a partial delivery is fewer items. Nothing can be added: Brzi izbor and Traži look plainly
  disabled (muted grey text, no fill, border or press); the `Stavke` tab keeps its green, drawn
  disabled like the disabled PLU key.
- **The last item stays:** with one item left a tap shows `Poslednja stavka ne može da se ukloni`
  / `Račun po avansu mora da ima bar jednu stavku.` and `OK`. A buyer who takes nothing gets
  Refundacija avansa.
- **Naplata:** a locked first row `Avans …` for the advance used (= the smaller of available and
  the receipt); the buyer pays only the rest.
- **`ŠTAMPAJ RAČUN` issues in one command** an АР for the advance used (per tax label from what
  the advance holds, referencing its last receipt, not given to the buyer) and the ПП with the
  goods, referencing that АР.
- **A receipt smaller than the money on the advance** asks `Na avansu ostaje …`:
  `Ostavi … na avansu · avans ostaje otvoren` (default while an article waits),
  `Vrati … kupcu · avans se zatvara` (default when nothing waits; an АР povraćaj first, buyer
  document, КР for cash), or `Nazad na račun`.
- **Partial delivery:** each delivery is one АР + ПП pair; the rest stays available, the articles
  not taken wait (`Isporučeno` in Avansi). The advance closes when nothing is available.
- **Interrupted after the АР:** the core resumes from the stored request IDs; Prodaja shows the
  advance as a problem with `Nastavi`; a manager may cancel the closing only when the ПП certainly
  does not exist.
- Decided: ADR-0029 "Using the advance: the final receipt", "Partial delivery", "Račun from the
  chain: the delivery screen", "Advance larger than the goods, and cancelled orders", "Several
  receipts in one command: recovery", ADR-0032 "Issuing: Prodaja and Naplata" (read-only modes).
  Drawn: boards **Prodaja · Račun po avansu …-20**,
  **Prodaja · račun po avansu …-18388: tap na stavku nudi samo UKLONI STAVKU**. Built by: no issue yet.

## 9. Refundacija avansa

- **What the user can do:** give the buyer back all or part of the money still on an advance,
  before or after a delivery.
- **Two ways in:** `Vrsta računa` → `Povraćaj` → `Avans` → `Refundacija avansa` → `Nađi avans`
  (open advances with money available; PFR number of any receipt, name or PIB, or the scanned QR);
  or the trash button in Avansi. Picking closes the picker and opens the screen; there is no way
  back to the picker (leave by `Vrsta računa` or the trash button on Prodaja).
- **The same flow and screens as Refundacija računa**, with `Avans` where it says `Račun`
  (`Refundacija avansa · …-150400`), in the refund red.
- **It opens on Isplata,** prefilled with everything available (the whole advance before a
  delivery, the rest after one). The payment rows only in the types paid, each up to what was paid
  in it and not yet returned (`Gotovina do 200,00`); the cashier types how much goes back in each,
  never more in total, no change. Another type only through ADR-0030's exception.
- **Kupac card:** the buyer document is required, prefilled from the advance and changeable;
  without one it shows `Potreban je dokument kupca`.
- **NAZAD / ◂ STAVKE** shows the advance's articles, read-only, receipt-style, with `Isporučeno: 1`
  under a delivered one; nothing to delete or change.
- **Less than available:** `Avans ostaje otvoren sa …`. **All of it:** `Avans se zatvara`, and the
  articles still waiting leave the advance.
- **`IZDAJ REFUNDACIJU`** issues one АР povraćaj for the total, referencing the advance's last АП,
  split over the tax labels in the proportion the advance still holds; a КР for the cash part.
  With no PFR it stays off with the reason, and a failed signature issues nothing.
- No trash on one payment, no "only before the first delivery".
- **Who:** every cashier, as for any refund.
- Vrati višak at the last delivery stays on Naplata of Račun po avansu (point 8).
- Decided: ADR-0029 "Refundacija avansa in the Vrsta računa list", ADR-0025 "Refundacija računa on
  Prodaja" (opens on the payout, the payout, the buyer's document, who may), ADR-0030, ADR-0026 rule 10.
  Drawn: boards **Prodaja · Vrsta računa · Refundacija avansa: Nađi avans**,
  **Prodaja · Refundacija avansa …-150400: prvi ekran Isplata**,
  **Prodaja · Refundacija avansa …-150400, ekran sa stavkama**,
  **Prodaja · Refundacija avansa · Isplata avansa …-150400**,
  **Prodaja · Refundacija avansa · Isplata avansa …-18388 pre isporuke**. Built by: no issue yet.

## 10. An advance from a predračun, returned in full

- After Refundacija avansa returns the whole of an advance made from a predračun, the cashier is
  asked `Predračun …-17: otkazati ga ili ostaviti otvoren?`
  - **Otkaži:** an РР without printing (`ŠTAMPAJ РР` later in Dokumenti), the predračun `Otkazan`.
  - **Ostavi otvoren:** the predračun `Otvoren` again, with the returned advance in its history.
- A partial refund asks nothing.
- Decided: ADR-0032 "Advance from a predračun returned in full". Drawn: board
  **Prodaja · Refundacija avansa …-18388 (iz predračuna …-17), ceo avans vraćen**.
  Built by: issue predracun 3.

## 11. Poništavanje avansa

- **What it is:** the shop's own mistake on an АП (amount, buyer, payment type). Money the buyer
  wants back is Refundacija avansa, not this.
- `Vrsta računa` → `Povraćaj` → `Avans` → `Poništavanje avansa` → `Nađi avans`, which lists only
  АП: a clean one (the last receipt of the advance, nothing linked after it) is enabled, any other
  disabled with its reason (`Prvo poništi kasniju uplatu …-34.`, `Avans ima račun …-41.`).
  Poništavanje računa lists no АП.
- **One screen,** as Poništavanje računa, in the refund red, nothing to change, and `PONIŠTI AVANS`.
  It issues an АР with `10:<own PIB>`, referencing the wrong АП, with all its items.
- **No result dialog:** Prodaja is empty afterwards; a new payment, if needed, is made from
  `Vrsta računa` (Avans, Doplata avansa). A company buyer gets `OBAVEŠTENJE KUPCU` from Dokumenti.
- **Backwards, one at a time:** after a cancellation the previous АП is the last receipt again.
  When the first АП is cancelled too, the advance has no money and is `Poništen`, with no actions;
  a predračun it was made from goes back to `Otvoren` (cancelling only a later payment leaves it
  `U avansu`).
- **Poništavanje računa of a ПП after an advance** gives the advance back what that delivery used;
  its articles wait again, and the new receipt is made with Račun po avansu, referencing the same
  АР (if the PFR refuses, without a reference; SANDBOX-TESTS 35).
- Which receipt the next АП or АР references after a cancelled АП is open (PURS 27, SANDBOX-TESTS 27).
- Decided: ADR-0029 "Cancelling a wrong АП", ADR-0025 "Poništavanje računa on Prodaja", ADR-0032
  "Refund or cancellation of a receipt made from a predračun". Drawn: boards
  **Prodaja · Vrsta računa · Poništavanje avansa**, **Prodaja · Poništavanje ПП posle avansa …-32**.
  Built by: no issue yet.

## 12. From Dokumenti to Avansi

- Dokumenti has no Avansi tab. АП and АР rows are only under `SVE` and in the search, with
  `KOPIJA` and the green link that opens the advance in Avansi.
- A receipt of an advance shows `Poziva se na …` and `Na njega se poziva …`, each opening that receipt.
- The state of an advance and its actions are only in Avansi.
- Decided: ADR-0033 "Kind: one tab at a time", "The detail panel". Drawn: on the page **Dokumenti**
  (its own description). Built by: no issue yet.

## 13. Data and the core

- `advance_chain` in `esir.db`, one per deal: the buyer (buyer ID optional; name and phone ours
  only, never sent), the article list (each АП keeps its own copy), received and used amounts per
  tax label (available = received − used), the money per payment type (received, refunded, used
  by closings), the last receipt (PFR number, time, payment date), the state (`open`, `closing`,
  `closed`).
- Every АП, АР and ПП of the advance points to it. The core owns every rule: references, items,
  splits, limits; the screens only send commands (`advance.issue`, `advance.find`,
  `advance.refund`, `cart.attach_advance`, `advance.resume`, `advance.print_card`).
- Never a ПП that references an АП, and never a ПП after an advance without an АР
  (`ADVANCE_NEEDS_REFUND`).
- Reports: an АП counts as money received, a closing АР reverses the turnover, an АР povraćaj is a
  refund, the ПП carries the goods; the presek has an Avansi block.
- Decided: ADR-0029 "The advance chain is a record in the ESIR core", "`esir-api`", "Reports and
  presek". Built by: no issue yet.

## 14. Not in this section, or later

| What | Where |
|---|---|
| Advances received before e-fiscalization | PLANNING 41 |
| An advance on another till | PLANNING 18 |
| What we print below the end line (АП/ПП block) | PLANNING 40 |
| Where Doplata avansa shows `Uplaćeno dana`, the tax label and `Artikli · uplaćeno · preostalo` | open in ADR-0029 |
| Payments on a closing АР and on a ПП fully paid by advance | PURS-QUESTIONS 24, SANDBOX-TESTS 24 |
| Buyer ID on a closing АР | PURS-QUESTIONS 25 |
| Reference of a second АР (partial delivery) | PURS-QUESTIONS 26 |
| References after a cancelled АП | PURS-QUESTIONS 27, SANDBOX-TESTS 27 |
| Advance at one rate, goods at another | PURS-QUESTIONS 28 |
| Refund of the rest after a delivery; tax labels of a partial refund | SANDBOX-TESTS 38, 39 |
| A new ПП on the same АР after a cancelled ПП | PURS-QUESTIONS 35, SANDBOX-TESTS 35 |
| Refund of a ПП that followed an advance | the Dokumenti and Prodaja sections, ADR-0025 |

## 15. Where everything is

| What | File |
|---|---|
| The advance, issuing, delivery, refund, cancellation, Kartica avansa | `doc/adr/0029-advances.md` |
| The refund and cancellation flow on Prodaja | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| The `Vrsta računa` list, read-only modes, the predračun question | `doc/adr/0032-proforma.md` |
| Money back only the way it came | `doc/adr/0030-money-goes-back-the-way-it-came.md` |
| Dokumenti (no Avansi tab, the link to Avansi) | `doc/adr/0033-racuni-finding-a-receipt.md` |
| Test scenarios | `doc/testovi/avansi.md`, `doc/testovi/avansi/` (cases), `doc/testovi/refundacija/rf-06-ponistavanje.md` |
| The issues that build it | none yet for the advance; `doc/issues/predracun/03`, `05` |
| Open items | `doc/PLANNING.md` (18, 40, 41), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (24–28, 35), `doc/fiscalization-serbia/SANDBOX-TESTS.md` (24, 27, 35, 38, 39) |
