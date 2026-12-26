# ADR-0025: Refunds, returns and exchanges (Povraćaj)

- Status: Accepted 2026-12-24
- Date: 2026-12-04
- Builds on: ADR-0008 (scanning our receipt's QR
  code), ADR-0011 (a refund references the original by its PFR number), ADR-0020 (roles,
  refund copy, stock), ADR-0021 (payment types), ADR-0024 (refunds in reports), ADR-0033
  (Računi)
- Changed: 2026-12-12 (user): Povraćaj is part of Računi, not a menu item; a receipt is
  refunded in parts only by whole lines, so the refund has no keypad
- Changed: 2026-12-14 (user): the refund moves to Prodaja as `Promet refundacija`; a line's
  quantity may be lowered (see "Refundacija računa on Prodaja")
- Changed: 2026-12-14 (user): Poništavanje računa is its own option under Refundacija on
  Prodaja (see "Poništavanje računa on Prodaja")
- Changed: 2026-12-15 (user): `Promet refundacija` is renamed `Refundacija računa`; the
  Povraćaj group of Vrsta računa also holds Refundacija avansa and Poništavanje avansa (ADR-0029)
- Changed: 2026-12-15 (user): the buyer's optional field (`buyerCostCenterId`, ADR-0021
  "Opciono polje kupca") on the payout's Kupac card and on Poništavanje računa
- Tests: `doc/testovi/refundacija/` (RF-01 to RF-05, slucaj-1: one ПП refunded three times);
  rules of the ПР: `doc/testovi/propisi.md` F

## Context

- **The law.** The Law on Fiscalization (čl. 5 st. 2) only requires a transaction type and a
  reference to another document on the receipt. The rules are in the *Pravilnik o vrstama
  fiskalnih računa, tipovima transakcija, načinima plaćanja, pozivanju na broj drugog
  dokumenta i pojedinostima ostalih elemenata fiskalnog računa* (Sl. glasnik RS 31/21, 99/21,
  10/22, 49/22, 50/22, 57/22; text in
  `fiscalization-serbia/sources/pravilnik-vrste-fiskalnih-racuna-31-21.pdf`):
  - **čl. 3 st. 1:** the transaction type is *prodaja* or *refundacija, odnosno poništavanje
    računa*.
  - **čl. 3 st. 3, refundacija:** *"повраћај уплате или дела уплате за промет на мало или
    повраћај целог или дела аванса … из било ког разлога, као и тип трансакције који
    подразумева враћање и замену добара испоручених купцу добара, из било ког разлога"*, and
    the VAT refund to a foreign traveller. So a return, a partial return and an **exchange**
    are all refunds.
  - **čl. 3 st. 4, poništavanje:** correcting an error in an issued receipt; it is not a
    refund in the sense of st. 3.
  - **čl. 11 st. 1 t. 1:** a refund receipt must reference the PFR number of the sale it
    refunds.
  - Amendment 80/2026 of the Law changes penalties only, not refunds.
- **The technical guide v1.17:**
  - §9.6: a refund (ПР, or АР for an advance) needs the **buyer's ID** (`20:` ID card or
    another document from the codebook) and the **reference** to the sale. If the sale was
    before fiscalization, the reference is that document. After a **cash** refund, a refund
    copy (КР) is issued at once; the buyer signs it and the cashier keeps it, instead of the
    old "Nalog za ispravku". Money back to a card or account: no КР.
  - §9.3: cancelling a wrong receipt is a ПР with `buyerId = 10:<the seller's own PIB>`,
    the reference, and **all** lines of the wrong receipt; then the correct receipt is
    issued. A receipt that should have had a buyer ID may be cancelled and re-issued with it
    only **right after** the sale.
- One receipt has one transaction type, so a sale and a refund can never be on one receipt.
- ADR-0020 already decides: refunds are a cashier permission, off by default; a ПР puts the
  goods back in stock; a cash refund prints a КР and opens the drawer. ADR-0024 counts refunds
  on the day they are made.
- The design is on the "ECRS Sale Screen Concepts" canvas: `S16-Povracaj`, `PC-Povracaj`,
  `S9-Povracaj` (Mali), the Srednji states `S11-Povracaj-Trazi`, `S11-Povracaj-Ponistavanje`,
  `S11-Povracaj-Gotovo`, `S11-Povracaj-Podeljeno` (split payment), `S11-Povracaj-Izuzetak` and
  `S11-Povracaj-PIN` (ADR-0030's exception), and the phone `M-Povracaj*`. Since 2026-12-14 the
  refund is designed on the Mali canvas, page Prodaja: `S9-Prodaja-NadjiRacun`,
  `S9-Prodaja-NadjiRacunPregled`, `S9-Prodaja-Refundacija`, `S9-Prodaja-RefundacijaIsplata`,
  `S9-Prodaja-RefundacijaIsplataKupac`, `S9-Prodaja-RefundacijaIzuzetak`; the old
  `S9-Povracaj*` boards are not deleted yet.

## Decision

- **Refundacija računa on Prodaja** (user, 2026-12-14; replaces the Povraćaj screen in Računi
  and "by whole lines only" below; on trial on the S9-Prodaja boards first):
  - **Where.** `Vrsta računa` (ADR-0032) gets **Refundacija računa**. Every refund is done on
    Prodaja; Računi no longer has a refund screen of its own.
  - **Finding the receipt: one picker on Prodaja** (user, 2026-12-14; replaces the same
    day's scan prompt with NAĐI RAČUN → Računi, too many screens). Picking Refundacija računa
    opens **Nađi račun**, the same kind of dialog as the avans and predračun pickers
    (ADR-0032): one search field (receipt number, PFR number, buyer's name or PIB, across all
    dates), the latest sale receipts of this till below it, newest first, PREGLED and IZABERI,
    NAZAD in the footer. Scanning the receipt's QR code while it is open picks that receipt
    at once. A receipt refunded in full stays in the list, disabled, with `Ceo račun je
    vraćen`. The second way in stays: Računi → a receipt → refund opens Prodaja the same
    way, no NAZAD (as → RAČUN, ADR-0032). The picker and its PREGLED are in the colour of
    the document picked, Račun azure `#075985` (title chip, receipt numbers, IZABERI); only
    NAZAD is red. The source line on Prodaja names the receipt in the same azure.
  - **What is shown and sent is only what is refunded** (guide v1.17 §9.6; fiscal answer
    `refund-and-cancellation-pp.md`). All lines still refundable are loaded, each with
    what is left; the cashier takes off what is not
    returned. The ПР carries only the lines left on the screen, with their quantities.
  - **A line** (user, 2026-12-14, second pass): a tap opens the same item dialog as on
    Prodaja; the quantity can go down and back up, but never above what is left on that line
    (original minus earlier refunds) and never 0. It is typed freely, decimals included for
    any unit (ADR-0036: no decimal limit per unit), e.g. 1 → 0,5; the + / − keys step by a
    whole 1 and − stops before 0 (user, 2026-12-14). Price, discount and tax label stay as on the original
    (the ПР refunds what was sold; our call, no rule found on refunding at another price).
    Each row has an **×** (48×48 hit area, between the name and the price) that removes the
    line at once, no question. No article can be added: Brzi izbor and Traži are disabled,
    as on Račun po avansu.
  - **What a row shows** (user, 2026-12-14, replaces `prodato 6 · vraćeno 2 · ostalo 4`):
    only `vraćeno 2` in red, 15 px (a bit bigger than before, smaller than the 16 px name),
    always on its own line under the name (the third line when the name takes two). What is
    left is the quantity itself. Only on a line that an earlier
    refund touched; a line never refunded shows nothing extra (no `vraćeno 0`). The same in
    the picker: `Vraćeno` only when something was refunded.
  - **A removed line never comes back.** A mistake is fixed with **OČISTI** and the refund
    starts again from Nađi račun. The last line cannot be removed: when one line is left
    it has no × (user, 2026-12-14), and its dialog has no UKLONI STAVKU; a tap still opens
    the item dialog to change the quantity. An empty refund does not exist.
  - **Several refunds of one receipt** (the case the user named): 6 chairs and 1 table are
    sold. First the buyer returns 2 chairs (ПР 1: 2 chairs, 4 left), later 1 more (ПР 2:
    1 chair, 3 left), at the end everything (ПР 3: 3 chairs and the table). The core keeps
    per original line what each ПР returned. The links are always visible: on Prodaja the
    plain source line `Račun <PFR number>` with `već vraćeno: ПР …` named under it (the
    earlier refunds, each tappable to view), and in Računi the original shows its ПР and
    each ПР its original. A receipt refunded in full cannot be picked again (`Ceo račun je
    vraćen`). Scanning a ПР of that receipt finds the original.
  - **It is clearly a refund.** The Vrsta računa trigger and the total card are in the
    refund colour, dark red `#B91C1C` (ADR-0031 "Four colours": red is
    for refunds), and **NAPLATI becomes ISPLATI**, in the same red. Naplata becomes the
    payout: money back only the way it came (ADR-0030, below), the buyer's document as
    below; after cash the КР is printed at once.
  - **It opens on the payout** (user, 2026-12-15; Refundacija računa and Refundacija avansa):
    after the pick the first screen is Isplata, prefilled with everything still refundable,
    because the cashier usually knows the goods and only wants to issue the refund. NAZAD on
    Isplata goes to the items, to look or (Refundacija računa) to lower a quantity.
  - **The payout** (user, 2026-12-14): the cashier may type an amount on the keypad and pick
    the type, or pick the type alone for the rest, as in Naplata. Any split among the types
    of the original is allowed (e.g. 200 cash and 200 card), each up to what was paid in it
    less earlier refunds. **No change:** an amount typed above what may go back (to be
    refunded, or left in that type) is taken only up to that, silently. Cash comes first:
    when the original had cash, GOTOVINA is the first offer, up to the cash paid. Another
    type only as ADR-0030's exception, with a reason and the manager's PIN, e.g. the card
    paid with has expired or the terminal refuses the refund, so the buyer gets cash.
  - **The payout is filled in already** (user, 2026-12-14): on opening, the rows are set by
    that rule, cash first up to the cash paid, then the other types of the original in their
    order, for the whole amount to refund, so the cashier usually only taps IZDAJ
    REFUNDACIJU. A row can be removed (×) and the split typed again. The note names each
    type with what may go back now, never more than this refund (`Gotovina do 159,98`, not
    the original 239,97). The end card reads `Preostalo za isplatu: 159,98`, no `RSD`.
  - **The buyer's document is always asked for** (user, 2026-12-14; replaces "optional for
    card or account" below): guide v1.17 §9.6 names `buyerId` as mandatory on a refund, and
    whether the PFR accepts a ПР without it is open (PURS question 21), so every refund
    carries it, whatever the payout type. The payout screen always shows a `Kupac` card
    (empty: `Potreban je dokument kupca`, tap opens Vrsta dokumenta + number + TRAŽI
    KLIJENTA; prefilled when the original had a buyer ID). IZDAJ REFUNDACIJU is on once
    everything is paid out; tapped without a document it opens that dialog first and issues
    right after POTVRDI. The buyer of the original receipt is set on the card from the
    start; a tap on the card changes it. So in Refundacija računa the Kupac button of the
    total card is not shown, on Prodaja nor on the payout (user, 2026-12-14).
  - **Opciono polje kupca on the refund** (user, 2026-12-15; ADR-0021): the Kupac card's dialog
    has the same OPCIONO POLJE row as the Kupac form. It starts with the original receipt's
    optional field, if it had one, and the cashier may change or remove it. The card shows it
    in its second line, like the buyer bar. A `50:` (corporate card) or `60:` field from the
    original is kept but cannot be changed here.
  - **Poništavanje** (an error on the receipt, čl. 3 st. 4) is a separate option: see
    "Poništavanje računa on Prodaja" below.
  - **After IZDAJ REFUNDACIJU: the result dialog** (user, 2026-12-14). The cashier still has
    work after a refund, so Prodaja shows a dialog instead of a short message:
    `Refundacija izdata`, the ПР's PFR number, `Vraćeno ukupno`, and one row per payout type:
    cash `iz fioke · КР odštampana, kupac potpisuje`, card `vrati na terminalu` (we don't
    drive the terminal; the cashier refunds that amount on the bank's terminal).
    - The КР is printed **only by ŠTAMPAJ ZA POTPIS** (user, 2026-12-14, replaces the
      automatic print of the same day): the dialog opens, the cashier taps it. **IZAĐI is
      always on** (user, 2026-12-14): a shop may give the buyer its own pre-printed form to
      sign instead, so printing our КР is offered, not forced.
    - **No bank account** is asked when money goes back by wire, here or anywhere (user,
      2026-12-14; no rule asks for it, the request has no such field: fiscal answer
      `payment-type-by-buyer.md`).
    - **ŠTAMPAJ ZA POTPIS** prints it again; each print is a new КР signed by the PFR (rules
      K5, K6: never a reprint of the journal). Once the КР is sent to the printer without an
      error, the dialog **closes by itself** to an empty Prodaja (user, 2026-12-14); on an
      error it stays open with the red line. **Only with a cash part** (user, 2026-12-14; a
      `ŠTAMPAJ KOPIJU` for card or wire was tried and dropped the same day): no signature is
      needed for card or wire (guide §9.6), so that dialog has IZAĐI alone. A copy of any ПР
      stays possible later in Računi (KOPIJA (KR)), as for every receipt.
    - Ways out: ŠTAMPAJ ZA POTPIS (closes after a good print) or **IZAĐI** (empty Prodaja,
      Vrsta računa `Račun`), always on; no tap outside, no Esc.
    - **A crash after the ПР, before its КР** (power, app): the core knows a cash ПР without a
      КР (ADR-0011 request rows) and on the next start opens this dialog again with
      ŠTAMPAJ ZA POTPIS.
    - **Looks like the Računi copy dialog** (user, 2026-12-14): title pill, info box with the
      `ПР` chip, number, time and amount, the payout rows and the КР line under it; footer
      IZAĐI (outlined, left) and ŠTAMPAJ ZA POTPIS (red `#B91C1C`, right). Card only: IZAĐI
      alone. **One dialog for both places** (user, 2026-12-14, replaces "green" of the same
      day): the Računi `Štampati KR za potpis?` dialog looks the same, white and red: red
      pill and frame, red-tint info box with the red `ПР` chip, OTKAŽI outlined, ŠTAMPAJ red.
      A copy dialog follows the document's colour: ПР/АР red, ПП azure.
    - **Latin codes in Latin text:** in UI sentences the codes are written `KR`, `KP`, `PR`;
      Cyrillic `КР` in Inter reads as "KP". Cyrillic only in the kind chips and on receipts.
    - **Later, in Računi:** every ПР with a cash part has **ŠTAMPAJ ZA POTPIS** (asks first,
      as KOPIJA, ADR-0033), which issues one more КР.
  - **Računi after a partial refund:** each line of the original lists every ПР that
    returned part of it, `vraćeno 2 · ПР …-41`, `vraćeno 1 · ПР …-57` (each a link), red 15 px under the
    name, no `ostalo`; a receipt refunded in full shows `Ceo račun je vraćen` and its refund action is
    off with that line as the reason.
  - **A ПП after an advance is refunded like any ПП** (user, 2026-12-14). Once the ПП is
    issued, the advance is settled by it (the closing АР) and the ПП lives on its own: a
    later ПР references the ПП, returns its goods at their full price, and never touches the
    advance. A partly delivered advance (6 chairs ordered, 2 delivered on a ПП, 4 waiting)
    keeps what is still open on it; a refund of that ПП changes nothing there. SUF nets out:
    АП + АР closing + ПП − ПР.
    - **The payout of such a ПР** (user, 2026-12-14): the buyer gets back the full value of
      the goods returned. The part paid on the ПП itself (the rest) goes back by the usual
      rule (its types, cash first, no change). The part the advance paid goes back **in any
      type the shop chooses** (cash, card, wire): no ADR-0030 exception, no PIN. Our
      assumption: the payout opens prefilled with the ПП's types first, then the advance's
      types as on the closing АР, and the cashier may change the advance part freely; the
      total never exceeds the value refunded.
    - **The advance is one more payment line** (user, 2026-12-14, simplified the same day):
      wherever the receipt's payments are listed (picker row, PREGLED, payout), the advance
      shows as one more line, `Iz avansa 300,00`, next to the receipt's own (`Gotovina
      700,00`). Nothing else: no separate card, no АП list. Same screen as any refund; only
      this line and the limits differ.
    - **A ПП paid entirely by the advance** (payment 0 on the ПП, ADR-0029; PURS 24): the whole
      refund is the advance's part, in any type; the only payment line is `Iz avansa 400,00`. Test:
      refundacija/slucaj-3 ПР1.
    - The documents say nothing about it (fiscal answer `refund-full-requirements.md`):
      PURS question 35.
  - **No reason to pick.** Refundacija računa has no `Vraćanje robe / Zamena robe` choice: an
    exchange is a refund followed by a normal sale.
  - **What the core checks again** (ADR-0020; the UI never offers these): a line not on the
    original (`REFUND_LINE_NOT_ON_RECEIPT`), a quantity above what is left
    (`REFUND_QTY_OVER_LEFT`), an empty refund (`REFUND_EMPTY`), a receipt with nothing left
    (`REFUND_NOTHING_LEFT`), a payout type not on the original or above what is left in it
    without the exception (`REFUND_PAYMENT_TYPE_NOT_PAID`), no buyer ID (`BUYER_ID_REQUIRED`).
  - **Every type of the original can be paid back** (user, 2026-12-14, from the SUF check):
    GOTOVINA and KARTICA are keys; OSTALO is on whenever the original was paid in any of its
    types (Prenos, Instant, Ček, Vaučer, Drugo), and inside it only those types are on. So an
    original paid only by wire or cheque is refunded as paid, with no exception.
  - **Tax labels from the original line** (see "Lines come only from the original receipt"):
    the ПР sends each line's label as on the original, with `referentDocumentDT`, so the PFR
    taxes it at the rate of the original's date (answers/refund-after-rate-change.md); a
    label changed in the catalog since then never reaches the ПР. A label no longer in
    today's group is PURS question 20.
  - **The original's number and time on the payout screen:** `Račun …-30 · 01.12.2026 11:00`.
  - **PFR down or signing failed:** IZDAJ REFUNDACIJU follows ADR-0026 rule 10 (disabled with
    the reason; on a failed signature `Refundacija nije izdata`, nothing issued, the refund
    stays open for POKUŠAJ PONOVO).

The bullets below describe the Povraćaj screen of 2026-12-12/13. Where they disagree with
"Refundacija računa on Prodaja" above, the section above wins; each such place is marked
*(replaced)*. The rest still holds: lines only from the original, the document codebook and
its checks, cancellation, receipts not in the journal, who may, which PFR, afterwards.

- *(Replaced: every refund is on Prodaja, Refundacija računa.)* **One screen, Povraćaj,** for every refund. It is **part of Računi**, not an item in the side
  menu (user's decision, 2026-12-12), and it always starts from the original receipt:
  - **Računi** → a receipt → **POVRAĆAJ**. The receipt is found there by its number, its PFR
    number (`requestedBy-signedBy-counter`) or its scanned QR code (ADR-0033, ADR-0008).
  - `NAZAD` goes back to Računi with the same receipt selected.
  - While the ПР is issued and printed, a full-screen loading overlay covers the screen (the
    shared one for every issue/print). After it, the result screen offers only `NOVI POVRAĆAJ`,
    which goes to Računi, tab Promet, to pick the next receipt, and `NOVA PRODAJA`, which
    opens Prodaja; no `ZATVORI` (2026-12-13).
  - The screen shows no cashier name; only Prodaja does (2026-12-13).
  - A receipt not in this till's journal can't be refunded in this version (below).
- *(Replaced for return and exchange: no reason to pick; Greška na računu = Poništavanje,
  place not decided.)* **The cashier first picks the reason.** It decides what the ESIR core issues:

  | Reason (UI) | Law | The ESIR core issues | Buyer ID | Lines | Stock |
  |---|---|---|---|---|---|
  | **Vraćanje robe** (money back) | čl. 3 st. 3 | ПР with the reference | the buyer's document: required for cash, optional for card or account (below) | the chosen lines, each whole | + |
  | **Zamena robe** (exchange) | čl. 3 st. 3 | ПР for the returned lines, then the sale screen opens for the new goods, which get a normal ПП | as for a return | the chosen lines | + then − |
  | **Greška na računu** (cancellation) | čl. 3 st. 4, guide §9.3 | ПР with `10:<own PIB>`, then the cashier issues the correct receipt | own PIB, filled in and locked | all lines, full quantities, locked | + (the sale didn't happen) |

- **Lines come only from the original receipt:**
  - Name, GTIN, unit price, discount and tax label exactly as on the original, never from
    today's catalog.
  - (Replaced 2026-12-14 by "Refundacija računa on Prodaja" above: a quantity may be lowered.)
    **Partial returns are allowed, by whole lines only** (user's decision, 2026-12-12). A line
    is returned with all its quantity or not at all: a line of 2 pieces can't be returned as
    1. A tap on a line's name chooses it, a second tap un-chooses it; the rest of the row
    only scrolls the list (2026-12-13). There is no
    quantity to type, so Povraćaj has **no keypad**. The toggle `IZABERI SVE STAVKE` /
    `OČISTI SVE STAVKE` (2026-12-13): when every line not yet returned is chosen it
    un-chooses them all, otherwise it chooses them all; `Izabrano: N od M` counts the chosen
    of the lines still returnable. Povraćaj has no search of its own: the receipt is always
    chosen in Računi first.
  - **A receipt can be refunded several times**, each time other lines. The ESIR core keeps,
    for each original line, the ПР that returned it, so a line is never refunded twice
    (`REFUND_LINE_ALREADY_REFUNDED`).
  - An already returned line stays in the list, greyed and not choosable, with a link to the
    ПР that returned it.
  - A receipt refunded in full can still be opened, but shows "Ceo račun je vraćen" and
    nothing can be chosen; `POVRAĆAJ` on it in Računi is disabled with that line as the reason.
- **The buyer's ID:**
  - *(Replaced: required on every refund, "The buyer's document is always asked for".)*
    **Required when the money goes back in cash** (guide §9.6, refund "на лицу места").
  - **Not required when it goes back to a card or an account.** PURS's guide *Обавезе
    обвезника фискализације* (Jan 2025, p. 31) says the ID document isn't asked for then,
    the account number is enough. Until PURS question 21 confirms what the PFR accepts,
    the field stays visible but optional for those payment types.
  - A natural person is never identified by JMBG (same guide, p. 31).
  - Type from the codebook of the guide v1.17, 9.8 (pp. 52-53), all 19 codes offered (user's
    decision, 2026-12-08): `10` PIB (domestic legal person), `11` JMBG of a sole trader, `12`
    PIB and JBKJS (a user of public funds; `12:PIB:JBKJS`), `13` pensioner card, `14` PIB of a
    farm (legal person), `15` JMBG of a farm (natural person), `16` BPG (farm number), `20` ID
    card, `21` refugee ID, `22` EBS (foreigner with registered residence), `23` domestic
    passport, `30` foreign passport, `31` diplomatic ID, `32`-`35` ID card of MKD, MNE, ALB, BIH,
    `36` EU/CH/NO/IS ID card, `40` foreign tax number (TIN). The guide fixes no number
    lengths beyond PIB 9, JMBG 13 and JBKJS 5; formats and the screen: ADR-0021.
  - **Entering a document, everywhere** (refunds, KUPAC in Naplata, advance cancels; user's
    decision, 2026-12-06; KUPAC in Naplata changed on 2026-12-08 to type buttons, OSTALO and
    our keypad, ADR-0021; **refunds changed on 2026-12-13**: one `Vrsta dokumenta` field that
    opens the modal with all 19 types (as on Klijenti), the number, and `TRAŽI KLIJENTA`
    beside them (Klijenti search, `Novi klijent` from it), so the native dropdown below no
    longer applies to them, ADR-0031; the screen is one page, the receipt's lines on the left
    and the reason, buyer and payment on the right): the type is picked from a dropdown (until 2026-12-12 a native one; since ADR-0031 rule 20
    our own, never a native `<select>`; audit K-11), then the number goes into a **native text field** with the
    system keyboard, because document numbers can have letters. Changing the type **clears
    the number**. The type starts with the document already known (the buyer set earlier, the
    advance's buyer ID), otherwise blank; a blank type or an invalid number keeps the confirm
    button off. Not our numeric keypad: it has no letters.
  - Checked by the ESIR core: PIB 9 digits with its check digit, JMBG 13 digits with its
    check digit, the others not empty (`BUYER_ID_INVALID`).
  - If the original had a buyer ID (a company with its PIB), it is filled in.
- **How the money goes back** (decided 2026-12-05; replaces "Gotovina by default, any of the
  seven types"):
  - **Only to the payment types the original was paid with** (the general rule, ADR-0030;
    another type only through its exception `Drugi način plaćanja…`, with a reason and, by
    default, the manager's exception PIN), and never more per type than
    was paid in it, less what earlier refunds of that receipt already returned in it. Paid by
    card → back only to the card; paid in cash → only in cash. The law and the guide don't
    require this; we do (user's decision), so a card payment never turns into cash from the
    drawer. The ESIR core enforces it (`REFUND_PAYMENT_TYPE_NOT_PAID`); the UI never offers
    another type.
  - The core keeps, per original receipt, the money already refunded per payment type, as it
    keeps which lines were returned.
  - *(Replaced by "The payout" and "The payout is filled in already": the rows are prefilled,
    any split of the original's types may be typed, no change. The two bullets on one or
    several types below no longer apply.)*
  - **One payment type on the original** (most receipts): nothing to choose. The refund card
    shows one read-only line, `Vraća se: Kartica 1.250,00`.
  - **Several payment types**, and the refund doesn't need all of them in full: the cashier
    picks **which type goes back first**. That type goes back up to what is left in it; the
    rest comes from the other types, in the order on the original. Each choice is one row that
    shows the whole result, so nothing is typed and there is no free split. The default is
    Gotovina when the original has cash, otherwise the first type on the original.
  - When the refund needs every type in full (the whole receipt), there is no choice: the
    payments mirror the original.

    ```
    Vraća se 600,00   (plaćeno: Kartica 500,00 · Gotovina 500,00)
    (•) Prvo gotovina   Gotovina 500,00 + Kartica 100,00
    ( ) Prvo kartica    Kartica 500,00 + Gotovina 100,00
    ```

  - *(Replaced: no reason, no refund card.)* The reason stays a dropdown at the top of the refund card (our own, not native; user's
    decision, 2026-12-13); the payment is no longer a
    dropdown, it is the line or the rows above **Vrati novac**.
  - **Cash part:** the drawer opens, and the КР for the buyer's signature is printed right
    after the ПР (ADR-0020).
  - **Card part:** the cashier refunds on the card terminal; we don't drive the terminal. The
    result screen says what to refund there (`Vrati na terminalu: Kartica 100,00`; not on the
    new boards yet). No КР when nothing goes back in cash.
  - The amount always equals the total of the lines on the screen, with their quantities.
- **Exchange:** *(not on the new boards: after Refundacija računa the cashier sells the new
  goods as a normal ПП; the `Zamena` line below is open)*
  - The ПР is paid back as for a return: only to the original's payment types.
  - The sale screen then opens with **"Zamena: 1.250,00 RSD vraćeno"** shown above the
    receipt. The new goods are a normal ПП; the cashier takes only the difference, or gives
    it back.
  - This is our reading of čl. 3; how the two payments must look is PURS question 19.
- **Poništavanje računa on Prodaja** (user, 2026-12-14; guide v1.17 §9.3 pp. 45-46, *Обавезе*
  pp. 26-27; answers/refund-and-cancellation-pp.md, answers/wrong-payment-type-correction.md):
  - **What it is:** the shop's own mistake on a receipt (wrong item, quantity, price, buyer,
    payment type). To SUF it is the same document as a refund of the whole receipt, a ПР
    (invoiceType 0, transactionType 1) with the original's PFR number and time. It differs
    in whom it is for: the buyer ID is always **our own PIB** (`10:<own PIB>`), so no money
    goes to the buyer, and no КР is printed. When money really goes back to the buyer, it is
    a refund of the whole receipt (Refundacija računa, the buyer's ID, a КР for cash), not a
    cancellation.
  - **Optional field** (2026-12-15): the cancelling ПР has no optional field, because its buyer
    is our own PIB, not the original's buyer. Whether SUF wants the original's optional field
    repeated is open: SANDBOX-TESTS 47.
  - **Where:** its own option `Poništavanje računa` in the Vrsta računa list, right under
    Refundacija (user, 2026-12-14). It uses the same `Nađi račun` picker (search, QR), and
    Računi has a button on a ПП that opens it with that receipt. It is its own option, not a
    switch inside the refund, because the cashier's job differs ("the buyer returns it all"
    vs "we made a mistake") and the two need a different buyer ID on the ПР.
  - **A wrong АП has its own option, `Poništavanje avansa`**, right under Poništavanje
    računa (user, 2026-12-15): its picker lists only АП (a clean tail enabled, the others
    disabled with their reason, ADR-0029), and Poništavanje računa lists no АП.
  - **Its colour is the refund red** (`#B91C1C`, a ПР), with the title `Poništavanje računa`
    instead of `Refundacija računa`.
  - **The whole receipt as it is, one screen only** (user, 2026-12-14): after the pick the
    cashier sees only the receipt to cancel: its number and time, the total, the payment
    rows and the buyer (our firm), nothing to change, and **PONIŠTI RAČUN**. The lines are
    not shown and there is no way back to an item list: the ПР carries every line with its
    full quantity, price, discount and tax label, built by the core. The only way out
    without cancelling is Vrsta računa or RESET (empty Prodaja).
  - **The payment as on the original, locked** (user, 2026-12-14): the ПР carries the
    original's payment types and amounts. So the day's totals per type match the drawer
    after the correction: a ПП wrongly entered as card, cancelled with card and re-issued in
    cash, leaves card 0 and cash +, as the money in the drawer. Whether the PFR accepts it,
    and whether a wrong payment type counts as a cancellable error (TaxCore's help says to
    cancel only when no payment was received), is PURS question 36 and is tried on the test
    card (SANDBOX-TESTS 36). Nothing goes back on the card terminal; if the card was really
    charged by mistake, that is reversed on the terminal, not on the receipt.
  - **One button `PONIŠTI RAČUN`** (red, the place of IZDAJ REFUNDACIJU), behind the wait
    screen (PC-Obrada) and ADR-0026 rule 10 (no PFR, nothing issued).
  - **No result dialog** (user, 2026-12-15; replaces the dialog with IZDAJ ISPRAVAN RAČUN /
    IZAĐI): PONIŠTI RAČUN issues the ПР and prints it, then Prodaja is empty, action Račun.
    We don't know where or why the receipt was wrong, so ECRS offers no "correct receipt": the
    cashier makes the new receipt as he wants, from `Vrsta računa` (Račun, Račun po avansu,
    Račun po predračunu). Nothing links the new ПП to the cancelled one (none is prescribed).
  - **Only a note about links** (user, 2026-12-15): when the receipt was made from an advance
    or a predračun, the Poništavanje screen warns in one line: `Poništavanjem se raskida veza
    sa avansom …-20.` / `… sa predračunom …-21.` That is all ECRS does; whether and how a new
    receipt is made is the cashier's decision (user, 2026-12-15). Whether the PFR accepts a
    new receipt linked again to the same advance or predračun is only checked on the sandbox
    (SANDBOX-TESTS 35, 37). A buyer
    added on the new receipt is the cashier's responsibility too (guide §9.3: only right
    after the sale); ECRS does not check it.
  - **A buyer the original didn't have** may be put on the correct receipt only right after
    the sale (guide §9.3): we allow it only when the cancelled receipt is the last one issued
    on this till; otherwise the Kupac button keeps the original's buyer (or none) and says
    why.
  - **A company or sole-trader buyer must be told** (*Обавезе* p. 27): when the original's
    buyer is a legal entity or an entrepreneur (PIB, JBKJS, or the entrepreneur's JMBG), the
    cancelled ПП in Računi offers **OBAVEŠTENJE KUPCU** (2026-12-15: there is no result dialog
    any more): a printed or e-mailed notice with the receipt numbers, kept in the journal as
    the proof. A natural person needs none.
  - **What may be cancelled:** a ПП of this till with no refund yet. A ПП already partly
    refunded can only be refunded further (user, 2026-12-14: a cancellation is the whole
    receipt as it is, and part of it is already returned). A wholly refunded ПП has nothing
    to cancel. A wrong ПР is not cancelled until the test card answers (PURS 22): the picker
    shows these disabled with the reason.
  - **A ПП after an advance may be cancelled** (user, 2026-12-14): it lives on its own, as
    for a refund. The cancelling ПР copies the ПП as issued: all lines at full price, the
    rest's payment types and amounts, and the advance's part as the `Iz avansa` line, all
    locked. No new АР is issued: the chain gets back what that delivery used, and its
    articles wait again, so the cashier can pick it in `Vrsta računa` → `Račun po avansu`
    (2026-12-15), with the advance part counted, and the buyer does not pay twice. Whether the PFR
    accepts the ПР, and a second ПП referencing the same АР, is tried on the test card
    (PURS 35, SANDBOX-TESTS 35). Until then (user, 2026-12-15) the core restores the chain
    and the new ПП references the same АР; if the PFR refuses, it goes without a reference,
    with `Последњи аванс: …` printed as usual. One place in the core decides it.
  - **A ПП made from a predračun may be cancelled** (user, 2026-12-15): the predračun goes
    back to `Otvoren` (after an advance, to `U avansu`); a new receipt on it is made from
    `Vrsta računa` → `Račun po predračunu`, as for any open predračun. A refund (ПР)
    of such a ПП does not touch the predračun. Details: ADR-0032 "Refund or cancellation of
    a receipt made from a predračun".
  - **Who:** every cashier, as for a refund (user, 2026-12-14).
  - **Računi:** on a ПП that may be cancelled the actions are KOPIJA and POVRAĆAJ in the
    first row and PONIŠTI alone in the second (the 320 px panel fits two; user, 2026-12-14).
    A cancelled ПП shows `Poništen · ПР …-NN` (red, 15 px, under the total) with a
    link to the ПР, and the ПР links to the correct ПП when one was issued from the dialog.
  - **Tests:** [refundacija/rf-06-ponistavanje.md](../testovi/refundacija/rf-06-ponistavanje.md), avansi H-02 and H-04, predracun P-42, P-43, P-45 (2026-12-15).

The cancellation bullets below are the Povraćaj screen of 2026-12-12; where they disagree with
"Poništavanje računa on Prodaja", that section wins.

- **Cancellation (Greška na računu):** *(replaced by "Poništavanje računa on Prodaja")*
  - Only the whole receipt; lines and buyer ID are locked.
  - The screen shows the guide's rule: re-issuing with a buyer ID the original didn't have is
    allowed only right after the sale.
  - After the ПР, the sale screen opens with the same lines, so the cashier corrects them and
    issues the right receipt.
  - **A company or sole-trader buyer must be told.** The shop needs proof that it informed
    the buyer of the wrong receipt and its cancellation (guide *Обавезе*, p. 27). When the
    original carries a `10:` PIB, the result screen offers **Obaveštenje kupcu**: a printed
    or e-mailed notice with both receipt numbers, kept in the journal.
  - **A wrong refund** is cancelled the same way, by another refund with our PIB that
    references it, then the correct refund (guide *Обавезе*, p. 26). It is unclear, so it
    waits for PURS question 22 and is manager only until then. *(Replaced 2026-12-14: not
    cancelled at all until the test card answers.)*
- **Receipt not in the journal** (from another till or ESIR, from before our ESIR, from an old
  fiscal register, older than the journal keeps): **not in this version** (user, 2026-12-12).
  Only receipts in this till's journal can be refunded. Later: PLANNING 36.
  - **A replaced PURS card is still this till** (user, 2026-12-12; ADR-0028): the journal keeps
    the receipts of every card it has had, and a ПР signed by the new card references the old
    receipt by its PFR number. The rules tie the reference to the receipt number only, not to
    the card (Pravilnik 31/21 čl. 11 st. 1; `doc/fiscalization-serbia/answers/refund-after-card-replacement.md`).
    Whether the PFR also checks it: PURS questions 15 and 23.
- **Who may:**
  - **Every cashier, always** (user, 2026-12-14; replaces "only if the manager allows it,
    otherwise the manager's PIN"). No permission, no PIN; the ПР carries the cashier, which is
    the tracking (ADR-0023). The manager's PIN stays only for ADR-0030's exception (another
    payout type).
  - The ПР carries the logged-in cashier, like every receipt.
- **Which PFR:** the active one (ADR-0011). Whether that may differ from the original's PFR is
  PURS question 15.
- **Afterwards:**
  - The result shows the ПР's PFR number and, for cash, "КР odštampana: kupac potpisuje".
  - In Računi the ПР links to its original. The original links to **every** ПР that refers to
    it (under `Veze`, ADR-0033), and in its items box each returned line is marked
    `vraćeno · ПР <number>`, a link to that ПР.
  - Stock: ADR-0020. Reports: ADR-0024; the refund lands on the day it is made, under its own
    payment type.
- **`esir-api`:**
  - `receipt.find { pfrNumber | verificationUrl }` returns the receipt from the journal.
  - `receipt.search { text }` (number, PFR number, buyer name or PIB, all dates) and the latest
    sale receipts for Nađi račun, each with what was refunded so far.
  - `receipt.refundable { receiptId }` returns its lines, each with the quantity sold, refunded
    (and by which ПР) and left; its payments with the amount left per type; its buyer ID; the
    ПР that refer to it.
  - `receipt.refund { receiptId, lines: [{ lineId, quantity }], payments: [{ type, amount }],
    buyerId, exception?: { reason, managerPin } }` issues the ПР (and the КР when a part is
    cash) and returns both (2026-12-14; replaces `reason`, `lines: [lineId]` and
    `firstPaymentType`).
  - `receipt.cancel { receiptId }` issues the cancelling ПР: all lines, the original's
    payments, `buyerId` `10:<own PIB>`, no КР; the core builds it all, the UI sends only the
    id (2026-12-14; replaces `reason: "cancel"`). Errors `CANCEL_ALREADY_REFUNDED`,
    `CANCEL_NOT_ALLOWED` (a ПР). The correct receipt is a normal
    `receipt.issue`.
  - Errors: `RECEIPT_NOT_FOUND`, `REFUND_LINE_NOT_ON_RECEIPT`, `REFUND_QTY_OVER_LEFT`,
    `REFUND_EMPTY`, `REFUND_NOTHING_LEFT`, `REFUND_PAYMENT_TYPE_NOT_PAID` (a type the original
    wasn't paid with, or more than is left in it), `BUYER_ID_REQUIRED`, `BUYER_ID_INVALID`,
    `NOT_ALLOWED`. (`REFUND_LINE_ALREADY_REFUNDED` of the whole-lines rule is gone.)
- **Not in this ADR:** refunding an advance (АР), with the advance screens; the VAT refund to
  foreign travellers; the corporate-card monthly ПР (guide §9.4).

## Consequences

- Every refund is tied to a real sale and its prices, so a cashier can't refund goods that
  were never sold, or at today's price.
- A return and an exchange are one flow on Prodaja (an exchange = a refund, then a sale);
  the cancellation is separate.
- An exchange is always two receipts (ПР + ПП). The cashier sees one action, the books see
  both.
- The ESIR core has to keep, per original line, how much each ПР returned, per payment type
  how much went back, and the journal link from a ПР to its original.
- A buyer who returns 1 of 2 pieces on one line gets a ПР for 1 piece (since 2026-12-14).
- Every refund carries a buyer ID, also to a card; if PURS question 21 says the PFR accepts a
  ПР without it, the card case could skip it.
- A receipt from another till, another ESIR or an old fiscal register can't be refunded in
  this version (PLANNING 36).
- Open: how long the journal keeps receipts for refunds (ADR-0011: at least 30 days); a shop's own
  return period; a receipt from before a tax-rate change (PLANNING.md).

## Alternatives considered

- **Negative lines on the sale screen,** like old fiscal registers: rejected. A ПР must
  reference one sale and use its prices, and one receipt can't hold both a sale and a refund.
- **Returning part of a line's quantity** (the keypad on Povraćaj): dropped 2026-12-12 (user),
  **taken back 2026-12-14** (user): a buyer returning 2 of 6 chairs must get a ПР for 2.
- **Whole lines only, with an exchange for the rest:** two receipts for a simple return;
  dropped 2026-12-14.
- **A scan prompt with NAĐI RAČUN → Računi and back:** too many screens; replaced the same day
  (2026-12-14) by one picker on Prodaja, as for advances and proformas.
- **A fixed split of the payout** (`Prvo gotovina` / `Prvo kartica`, nothing typed): replaced
  2026-12-14 by a prefilled payout the cashier may change.
- **Povraćaj as its own item in the side menu:** dropped 2026-12-12 (user). Then (2026-12-14)
  the refund moved to Prodaja, which already has Vrsta računa and the payout.
- **A separate screen for cancellations:** it is the same ПР; only the buyer ID and the lines
  differ, so one screen with a reason is simpler. *(Reversed 2026-12-14 by the user: its own
  option under Refundacija, because the cashier's job and the buyer ID differ.)*
- **The cancelling ПР in cash, as the guide's sample:** rejected for now; with the original's
  types the day's totals per type match the drawer (PURS 36 open).
- **An exchange as one receipt with the difference only:** not possible; one receipt has one
  transaction type.
