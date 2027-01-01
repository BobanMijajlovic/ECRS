# ADR-0033: Računi: a screen for finding a receipt

- Status: Accepted 2026-12-24
- Date: 2026-12-10. Amended 2026-12-14: `K1-…` advance numbers are gone (ADR-0029); read them
  as the first АП's PFR number. Amended 2026-12-15 (user): a receipt shows its predračun
  (row note, `Veze`, search). Amended 2026-12-15 (user): the screen and its menu item are
  named **Dokumenti** (it holds receipts, predračuni, copies and training documents); read
  "Računi" as Dokumenti in this ADR and the others. No Avansi tab (below). Amended 2026-12-29
  (search by the exact counter; when the field searches).
- Builds on: ADR-0024 (totals in reports), ADR-0025 (Povraćaj starts from a receipt in Računi), ADR-0029 (advances, the
  chain in Avansi), ADR-0031 (screen rules 3, 9, 15, 17, 19), ADR-0032 (the Predračuni tab)
- Design: canvas "ECRS · Mali 1024×768 (15″)", boards **Računi**, **Računi, tab Predračuni**
  and the Predračun state boards (Vezan, Otkaži, Otkazan, Istekao, Realizovan), 2026-12-10

## Context

Računi lists every fiscal document issued on this till: sales and refunds, advances, copies,
predračuni and training receipts. The cashier opens it to find **one** receipt: for a copy,
a refund (ADR-0025), the next step of an advance (ADR-0029) or of a predračun (ADR-0032).

The first design read like a report: a period row (Danas, Juče, Ova nedelja, Od–Do), a
Kupac filter with the buyer's advance chain, a strip with sums, a Status row and multi-select
kind chips. On a 1024×768 screen that left little room for the list. Totals already live in
Izveštaji and the presek (ADR-0024), and an advance chain in Avansi (ADR-0029).

## Decision

Računi is for **finding a receipt**. It offers what it takes to find one: kind, one search
field and a period. Nothing on it adds up money.

### Kind: one tab at a time

- The kinds are tabs in the header row, on the same line as the title `Računi`:
  `SVE · Promet · Refundacije · Kopije · Predračuni · Obuka`. **No Avansi tab** (user,
  2026-12-15): advances live in the Avansi menu (ADR-0029); АП and АР rows are only under
  `SVE` and in the search, with KOPIJA and the green link to the advance in Avansi.
- **One tab at a time.** Someone looking for a receipt picks one kind or all of them.
  `SVE` is the default and is the only label in capitals, a little larger.
- **Kind colours:**

  | Kind | Colour |
  |---|---|
  | Promet | azure `#075985` |
  | Refundacije | red `#B91C1C` |
  | Kopije | grey `#4B5563` |
  | Predračuni | dark yellow `#A16207` |
  | Obuka | violet `#6D28D9` |

- An unselected tab shows its colour as a 5 px bar under the label. The selected tab is
  filled with that colour and has white text. Tabs have no side borders.
- **The Predračuni tab carries the number of open predračuni** (open and not expired),
  as a reminder. No other tab has a number (ADR-0032).

### One search field and a period button

- One field above the list finds a receipt by:
  - its number, or the full ПФР number `requestedBy-signedBy-counter`;
  - the buyer's firm name or PIB;
  - a **scanned QR** (the `verificationUrl` printed on the receipt, matched by its `vl=` part);
  - **a predračun's number or QR** (user, 2026-12-15): besides the predračun itself, it finds
    the ПП and АП made from it, so the cashier finds what a predračun became;
  - **an РР's number or QR** finds and selects the cancelled predračun: the РР is not a row of
    its own (user, 2026-12-15, ADR-0032).
- The field can be typed into or scanned into; there is no separate Scan button.
- A search looks through **all dates**, so the period button shows `Svi datumi` while the
  field holds text. `×` clears the field.
- **Period button**, to the right of the field:
  - choices: `Sve` (default), `Danas`, `7 dana`, `30 dana`, `6 meseci`, `Godina`;
  - each choice has a smaller second line (`poslednjih 7 dana`, …);
  - picking a period clears the search.
- **Closing:** Esc closes the period list, and so does a tap outside it (rule 9).

### The list

- **First line:**
  - a small chip at the very start, with the receipt-kind code (`ПП`, `АП`, `РП`, …) in the
    kind's colour, white text, 11 px. This is the only exception to the 14 px floor (rule 3);
  - then the date and time;
  - then the kind in words.
- **Second line:** the number and the cashier.
- **Middle column:** the buyer (`bez kupca` when there is none) and a note. For a
  predračun the note is its state and `važi do`.
- **Right column:** the amount, with the payment type under it.
  - Copies, predračuni and training receipts show the amount in grey, because they move no money.
  - Negative amounts are red.
- Type: main text 16 px, secondary text 14 px, weight at least 500.

### The detail panel (rule 19)

- **Top:**
  - the kind code in its colour, the kind in words and the full ПФР number;
  - then the key data: Izdat, Kupac, and for a predračun also Važi do, Uplata and Poziv;
  - the last row is `Ukupno`, in the same type as the rest.
- **Middle (scrolls):**
  - a white box with the items, then how it was paid; an advance note in green when the
    receipt was paid by advance;
  - under the box, `Veze`: links to the receipts this one refers to and those that refer to it.
    A link selects that receipt and puts its number in the search; the link to the original
    of a ПР, КП or КР works like OTVORI ORIGINAL instead (below);
  - a sale refunded once or more (by whole lines, ADR-0025) links to every ПР, and in its
    items box each returned line is marked `vraćeno · ПР <number>`, a link to that ПР;
  - for an advance, a green button leads to the whole chain in Avansi; it names the row's own
    chain (number · buyer · na raspolaganju).
  - **A receipt made from a predračun** (user, 2026-12-15): `Veze` has `Predračun …-20 ·
    09.12.2026`, which opens that predračun in the Predračuni tab. The final ПП after an
    advance from a predračun shows both the АР and the predračun (the PFR reference is the
    АР; the link to the predračun is kept in `esir.db`, ADR-0032). The other way, a
    predračun's `Račun: ПП …` and `Avans: АП …` are links that open that receipt (Promet,
    or SVE for an АП), as is a cancelled ПП and its ПР in its history.
- **In the list, a ПП or АП made from a predračun** carries the small note `po predračunu
  …-20` in the middle column, as `ref. …-N` does (user, 2026-12-15).
- *(Withdrawn 2026-12-15, user: the Avansi tab is gone; an advance's state and its actions
  are only in the Avansi menu.)* The open-advance marks in the list (Otvoren, Nastavljen,
  Zatvoren, Otkazan) and the NOVA UPLATA / ISPORUKA / OTKAŽI AVANS buttons on an АП are gone.
- **Bottom (fixed, always visible):** a short explanation when an action is not allowed, then
  the action buttons in capitals:

  | Receipt | Actions |
  |---|---|
  | ПП | KOPIJA, POVRAĆAJ (opens Povraćaj, part of Računi; disabled when every line is returned) |
  | ПР | KOPIJA (КР), OTVORI ORIGINAL |
  | КП, КР | OTVORI ORIGINAL |
  | АП, АР | KOPIJA; the green link opens the advance in Avansi (user, 2026-12-15) |
  | РП | by state (ADR-0032): → RAČUN, → AVANS, ŠTAMPAJ PONOVO, OTKAŽI; a cancelled one only ŠTAMPAJ РР |

  A refund with a cash part, ПР or АР, has `ŠTAMPAJ ZA POTPIS` in place of KOPIJA: the КР
  with the buyer's signature line (guide §9.6, ADR-0025; АР added by user, 2026-12-23).

  (2026-12-14, user) → RAČUN / → AVANS open Prodaja with `Vrsta računa` = Račun po
  predračunu / Avans po predračunu (ADR-0032).

- **Kopija asks first** (2026-12-13): every KOPIJA (on a ПП, ПР, АП or АР) opens the
  dialog `Štampati kopiju?` with the receipt (kind code, kind, ПФР number, date, amount) and
  `Kopija nije fiskalni račun. Izdaje se nova kopija (КП) i štampa.` (КР for a ПР or АР).
  - `OTKAŽI`, Esc and a tap outside close it; nothing is sent or printed.
  - `ŠTAMPAJ KOPIJU` issues one copy (a new document signed by the PFR, referencing the
    original) and prints it; it is disabled from the first tap, so a double tap gives one copy.
    While the PFR signs and the printer prints, the same wait dialog as everywhere a receipt
    is printed is shown, with its own text (`Izdaje se kopija КП…`, then `Štampa se…`).
    The panel then says `Kopija КП <number> odštampana` and the copy appears under `Veze`.
  - **Also from Prodaja** (user, 2026-12-23): `Vrsta računa` has a group **Kopija**
    below Povraćaj, with three actions: **Kopija računa** (ПП), **Kopija avansa** (АП) and
    **Kopija refundacije** (ПР and АР, issued as КР). Each opens the **Nađi račun** picker (ADR-0025) with only its own receipts of
    this till, newest first; a receipt refunded in full can be picked too. The pick opens
    this same dialog. There is no copy of a predračun (Pravilnik čl. 2: a copy is of a ПП or
    АП); it has ŠTAMPAJ PONOVO (ADR-0032). After it, or after OTKAŽI, the cashier is back on Prodaja: the cart and the
    chosen kind don't change. Kopija računa and Kopija refundacije exist in the Basic and the Advanced class (КП and
    КР are required in both, guide §7.2.3), Kopija avansa only where advances exist. All three are off on Naplata and in training. KOPIJA in
    Dokumenti stays.
  - **The receipt is shown as a receipt** (user, 2026-12-23): in the three copy actions on
    Prodaja, the chosen document is shown the way it was printed, on a white paper strip
    (`receipt.render`, ADR-0020; the UI never builds it itself), before ŠTAMPAJ KOPIJU. No
    `Stavke`, `Plaćeno`, `Avans` or `Već vraćeno` blocks: earlier refunds don't matter for a
    copy. A long receipt scrolls inside the paper; the title and the buttons stay in place.
    The preview is the original, since the copy exists only after the PFR signs it. The
    refund picker keeps its own preview, where `Vraćeno` matters.
  - Why: every copy is a new PFR document; a mis-tap should not cost one. There is no limit
    on the number of copies (none in the rules); each one is confirmed.
  - The original's stored journal is never reprinted as a copy.
  - Tests: `doc/testovi/racuni/` R-01, R-02; rules K in `doc/testovi/propisi.md`.
- **Otvori original stays in place** (2026-12-13): OTVORI ORIGINAL on a ПР, КП or КР shows
  the original in the panel; the tab, the search and the list stay as they are, and the ПР
  (or copy) stays marked in the list.
  - The panel shows the original as usual (items, payment, `vraćeno · ПР <number>` marks)
    with `← NAZAD na ПР <number>` (КП/КР for a copy) at the top; NAZAD and Esc return to it.
  - The bottom buttons are the original's own (KOPIJA, POVRAĆAJ while lines are left), so
    a second refund can start from there.
  - Why: the original is usually on another tab (one tab at a time); switching tabs would
    lose the refund list and need its own way back.
- **Povraćaj is part of Računi** (2026-12-13): POVRAĆAJ on a ПП opens the Povraćaj screen;
  on the canvas its board is on the Računi page, next to Promet and the Kopija dialog.
- **Closing the cancel dialog:** the „Otkazati predračun?“ dialog closes with NAZAD, with Esc
  and with a tap outside it. Esc closes the topmost layer first.

### Decided the same day, recorded elsewhere

- **Each document keeps its colour everywhere it appears:** Račun azure, Avans green,
  Predračun dark yellow. This covers the switch, the cards, the dialogs, the buyer form and
  Traži klijenta. Obuka is violet. This is ADR-0031 rule 17.
- **On Prodaja (Mali)** the first view tab is `Stavke`, not `Račun`
  (`Stavke · Brzi izbor · Traži`, no count). An advance and a predračun have items too, and
  `Račun` is already the name of a document on the switch.

## Consequences

- The list gets the height that the period row, the Kupac row and the sums strip used to take.
- Totals are only in Izveštaji and the presek. Someone who wants a day's sum does not
  find it in Računi.
- A buyer's advance chain is only in Avansi. Računi links to it from an advance.
- The core needs a search across all of this till's receipts: number, ПФР number, buyer name,
  PIB, the verification URL and the predračun a receipt was made from. It needs an index in `esir.db` and must not depend on the period.
- A receipt kind can't be combined with another, for example Promet + Refundacije. `SVE`
  covers that case.

## Alternatives considered

- **Multi-select kind chips:** replaced by tabs. Nobody looks for two kinds at once.
- **Quick periods Juče and Ova nedelja, and an Od–Do pair:** dropped. The period button
  covers the useful ranges, and the search ignores dates anyway.
- **A separate Scan button and a separate number field:** merged into one search field.
- **A Kupac filter with the buyer's advance chain (Niz avansa):** moved to Avansi, where the
  chain lives (ADR-0029).
- **A sums strip, a subtitle and a Status row:** removed. They are report information.
- **A `Predračuni (n)` menu item:** dropped. The tab's number is the reminder (ADR-0032).
- **Obuka in grey:** rejected, it looked like Kopije. **In dark yellow:** rejected, it looked
  like Predračuni.

## Amendment 2026-12-29: search by number is the exact counter

- A typed number finds the receipts whose **total counter** (the last part of the ПФР number,
  `…-234`) is exactly that number, or the one receipt with the full ПФР number
  `requestedBy-signedBy-counter`. It does not find numbers that only contain the digits
  (`1234`, `2340`).
- More than one row may come back: after a card change the counter starts again, so two
  receipts of one till can share a counter. The list shows them with their dates.
- Why: the cashier looks for the one receipt on the paper, and a "contains" search can't use
  an index on a table of up to 600 000 receipts (`doc/DATABASE.md`).
- In `esir.db` the counter is a number in its own indexed column, not a part of a text.

### When the field searches, and what for (user, 2026-12-29)

- **It searches on Enter** (the search key of the on-screen keyboard), **or when typing has
  stopped for more than a second.** A scanned QR is recognised and searched at once.
- **What is typed decides what is searched:**

  | Typed | Searched |
  |---|---|
  | A scanned QR (the verification URL) | the ПФР number read out of it |
  | Only digits | the receipt with that exact counter; with 9 digits also the buyer with that PIB |
  | Letters | clients by name; then the receipts of the clients found |

- **A buyer without the paper receipt** is found by name or PIB, so this path must be as fast
  as the others: the client is found first (a small table), then their receipts through an
  index on the buyer.
- A typed full ПФР number (`requestedBy-signedBy-counter`) finds that one receipt.
- **The buyer's number is not copied to the receipt for the search** (user, 2026-12-29). A
  typed PIB or name finds the client in `customers` (the PIB has its own index), and the
  client's receipts come from the index on (`customer_id`, `receipt_id`) of `receipt_buyers`
  (`doc/DATABASE.md` §6), newest first. Why: a copy would repeat about 13 bytes on every
  receipt with a buyer and could differ from the client; both steps already use an index.
- The same search serves every kind of document on the screen (a receipt, an advance, a
  refund, a copy): they are rows of one table, and the kind is a filter.
- A buyer who is not a client (JMBG, kinds 11 and 15) is found only by the receipt: its QR
  or its counter. The typed number is not searched in `receipt_buyers`.
