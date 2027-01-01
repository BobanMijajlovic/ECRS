# ADR-0029: Advances (Avans): the chain, issuing, closing and partial delivery

- Status: Accepted 2026-12-24
- Date: 2026-12-05. Amended 2026-12-14 (no own advance number), 2026-12-15 (the buyer's
  optional field on the chain, user), 2026-12-21 (audit K-04, K-08, K-11: no `Аванс бр.` line,
  no switch offer, no native dropdown), 2026-12-26 (no buyer change on a Doplata; the advance screens work as the Račun screens, see "Amendment 2026-12-26")
- Builds on: ADR-0005 (`esir.db`), ADR-0006 (sync), ADR-0011 (PFR, `RequestId` recovery),
  ADR-0012 (money and tax), ADR-0020 (roles, stock, `esir-api`), ADR-0021 (payment screen),
  ADR-0024 (reports and presek), ADR-0025 (refunds, cancellation, buyer ID)

## Context

A customer pays for goods before getting them, sometimes in several payments, and takes the
goods later, sometimes in parts. Example used below: one article for 1.000 (Ђ 20%), three
advances of 200, 200 and 300, then the customer takes the article and pays the last 300.

**The rules** (texts in `fiscalization-serbia/sources/`):

- **Law** čl. 3, 4 st. 2, 5, 6: a received advance for future retail is fiscalized when it
  is received. A receipt has a kind (*промет* or *аванс*) and a transaction type (*продаја*
  or *рефундација*). čl. 5 t. 5: the buyer's PIB is required when the buyer is a company or
  sole trader, also for advances. čl. 5 t. 11: the receipt shows the total to pay "уз напомену
  ако је плаћање извршено путем аванса". čl. 12, 15: an unrecorded advance is punished like
  unrecorded turnover (ban 15 days to 1 year; 300.000–2.000.000 din for a company).
- **Pravilnik 31/21** čl. 2: kind "аванс" records an advance received for future retail.
  čl. 3 st. 3: returning all or part of an advance is a refund. čl. 11 st. 1 t. 2: a sale
  paid wholly or partly by advance references one or more advance receipts.
- **Technical guide v1.17 §9.1** (and PURS guide *Обавезе*, Jan 2025, pp. 20–22):
  - Advance items are codebook names, quantity always 1, price = the gross amount paid:
    `10: Аванс (Ђ)` 20%, `11: Аванс (Е)` 10%, `12: Аванс (Г)` 0% exempt, `13: Аванс (А)` not
    in VAT. The cashier must be able to change their price.
  - Each next АП references the previous АП.
  - Before the final ПП an **АР** is issued, referencing the last АП. **The АР is not given to
    the buyer.** The final ПП references the АР.
  - The advert field (below the end line) is **mandatory on the final ПП**: the number and date
    of the last АП. On an АП, the articles the advance is for go there at the buyer's request.
    The advert field is **not sent to the PFR** (marked red in the guide).
  - Example §9.1.3: АР 55.000 Ђ (sum of all advances) → ПП 60.000 Ђ "плаћено авансно 55.000,
    за уплату 5.000".
  - p. 42: "У случају делимичне реализације аванса, могуће је више пута евидентирати рачун …
    Рефундација са позивом на исти рачун Аванс Продаја."
  - §9.1.2: an advance received before e-fiscalization is referenced as
    `XXXXXXXX-XXXXXXXX-<document no>`.
  - §9.2 and *Обавезе* p. 21: the АП is issued **at the latest the next working day** after the
    payment. When the money came by wire on an earlier day, the АП carries the payment date in
    `dateAndTimeOfIssue` ("ЕСИР време", may be printed as "Uplaćeno dana").
  - Checklist П9, П10, П15, П20: АП and АР (with and without buyer ID) are required for the
    **Advanced** ESIR class.
- **PURS help, "Референтни број":** every receipt of an advance transaction except the first
  references the receipt issued just before it in that transaction ("издато истом купцу, за
  исти производ/услугу"). Cases: `АП1 < АП2 < АР < ПП`; `АП1 < АП2 < АР1 < АП3 < АР2 < ПП`;
  `АП < АР1 < АР2 < ПП`. ID kupca is mandatory on refunds.
- **TaxCore:** `invoiceType: Advance` (4) with `transactionType` Sale/Refund. There is **no
  "advance" payment type** and no field for "paid by advance"; payment types are 0–6 only.
  A receipt needs at least one payment; no documented error compares payments with the total.
- **Other ESIRs** (Softek, Teron, Program IN): the final ПП takes a payment only for the
  remainder; Program IN prints "Плаћено авансом" and "ПДВ на аванс" on the final receipt.

**Why the АР is needed** (asked in the discussion): SUF adds up every receipt by kind and type;
a reference never reduces anything. Without the АР, advances 700 + ПП 1.000 = 1.700 of
turnover and VAT on 1.700. The АР takes the 700 back (at the rates it was received), the ПП
carries the real goods at their real rates, and the total is 1.000. The АР is not money going
back; the 700 stays received. It also gives the ПП one number to reference, since a receipt
has only one reference field.

## Decision

### The advance chain is a record in the ESIR core

- **No own advance number** (user, 2026-12-14; replaces the `K1-12` number below). No rule asks
  for an ESIR's own advance number; the law, the Pravilnik and the guide know only the PFR
  number of each receipt (`doc/fiscalization-serbia/answers/advance-own-number.md`). Screens
  name an advance by the **PFR number of its first АП** (`Avans: Y9ANWU3Y-Y9ANWU3Y-20`), with
  the buyer; search and QR still find it by any receipt of the chain, and the core still links
  to the tail. **Nothing of our own is printed for it**: no `Avans K1-12` in the advert field,
  no `Аванс бр.` line. The printed block below the end line is to be reviewed against the same
  principle (print only what the rules ask), PLANNING. `K1-…` in the examples of this ADR
  predates this decision; read it as the first АП's PFR number.
- `esir.db` gets an **advance chain** (`advance_chain`): one per deal (one buyer, one order).
  It holds:
  - ~~a number for people: `<till code>-<sequence>`, e.g. **Avans K1-12**~~ (dropped 2026-12-14,
    above)
  - the buyer: buyer ID (codebook, optional), name and phone (optional, ours only, never sent
    to the PFR; same retention as the journal, PLANNING.md 9)
  - the **article list** (catalog item, name, quantity, unit price, tax label), the latest one;
    every АП keeps its own copy, so the history stays
  - **received** and **used** amounts **per tax label**; *available* = received − used
  - the money **per payment type**: received on each АП, refunded, and used by closings, so
    the closing АР knows what is left in cash, on card and so on (decided 2026-12-05)
  - the **tail**: the PFR number and PFR time of the last receipt in the chain, and its payment
    date when it is an АП (the ЕСИР време date, or the PFR date when it had none)
  - the state: `open`, `closing` (a multi-receipt step is under way), `closed`, `cancelled`
    (every АП cancelled by Poništavanje avansa, shown as `Poništen`)
- Every АП, АР and ПП of the chain points to it. A ПП paid partly by advance belongs to the
  chain too.
- The chain is **owned by the ESIR core**, because its rules decide what is sent to the PFR
  (ADR-0020: anything that touches a receipt, tax or the journal is the core's).

### Issuing an advance (АП)

- **Words on the screen** (user's decision, 2026-12-06): cashiers do not know the codes АП,
  АР, ПП. Buttons, titles and messages say `avans`: `ŠTAMPAJ AVANS`, `Nova uplata`,
  `Avans nije izdat`, the report line `Avansi posle roka`. The codes stay on the printed
  receipts (the PFR prints them) and in these documents.
- **Advances have their own menu, Avansi** (user's decision, 2026-12-06): in the left rail on
  the PC after Prodaja, in the bottom bar on the phone; always shown (the class belongs to
  the approved ESIR, not to a till or a plan; user, 2026-12-21, audit K-17). It is the one place where advances are issued: the list of chains,
  the chain with its receipts, **+ NOVI AVANS** (a new chain), **Nova uplata** on an existing
  chain, delivery and money back. The sale screen has no `Promet | Avans` switch any more; its
  has no **Pozovi avans** either (removed; user's decision, 2026-12-07): a payment or a
  pickup on an existing chain starts from the chain picked in Avansi (**Nova uplata**,
  **Račun**), and so does `Otvori avans` on Računi.
- **Payment types on an advance: all of them** (user's decision, 2026-12-06). In **Nova
  uplata** the four used most are buttons, **Prenos na račun** first and preselected (advances
  are paid by wire more often than anything else), then Platna kartica, Ček, Gotovina; Instant
  plaćanje, Vaučer and Drugo bezgotovinsko are under **Ostalo ▾**. Every
  payment type has `Uplaćeno dana` (user's decision, 2026-12-07; see Payment date).
  **Naplata of an advance** (sale screen, Avans on) offers the same payment choice as ordinary
  Naplata: KARTICA and GOTOVINA on the right, INSTANT, ČEK, PRENOS, VAUČER, DRUGO (no KORP. KARTICA, no BEZ NAKNADE)
  (user's decision, 2026-12-07; it replaces the same day's Gotovina plus a dropdown).
  Design: `PC-Avans`, `S16-Avans`, `S9-Avans`, `M-Avans` (the Avansi menu, with the item in
  the menus of `Main`, `M-Prodaja`, `M-Racuni`); `S11-Avans-Prodaja`, `M-Avans-Prodaja` (+ NOVI
  AVANS: the amount of the advance, the cart only a proposal); `S11-Avans-Naplata`, `M-Avans-Naplata` (the payment
  types, the Avans card, `ŠTAMPAJ AVANS`).
- **RESET, OČISTI and the trash button are one button** (user, 2026-12-15; named OČISTI in the
  docs, 2026-12-14: cashiers don't know "reset"). It has **no label, only the trash icon**,
  right of NAPLATI (Prodaja) and of the key on Naplata. Confirm `Očistiti račun?` with NAZAD /
  OČISTI. Wherever these ADRs say RESET, they mean this button.
- **RESET replaces Obriši račun** (user, 2026-12-13): the trash button on Prodaja and Naplata,
  in every mode (sale, po predračunu, Isporuka, Avans, Nova uplata), becomes RESET, in the same
  place and size: white, red border, red trash icon. It is the only such button. It
  resets anything to an empty ordinary Račun (items, payments, buyer, note, the link); nothing
  is issued and the predračun or the chain stay as they were. It **always asks first**:
  `Resetovati na prazan račun?`, with what goes (and `Veza sa predračunom … se prekida,
  predračun ostaje otvoren.` / `Avans … ostaje kakav je.` when linked); NAZAD and RESET.
- **No Parkiraj anywhere for now** (user, 2026-12-14; replaces "no Parkiraj on Naplata of an
  advance" of 2026-12-13): the key bar keeps NAPLATI (◂ Stavke on Naplata) and RESET, 2 : 1
  wide, 24 px apart; RESET shows only its trash icon.
- **Nova uplata and Isporuka also start from Prodaja** (user, 2026-12-14): the `Vrsta računa`
  list (ADR-0032) offers Doplata avansa and Račun po avansu with a picker of open chains; Avansi
  stays the other way in. **Both ways lead to the same screen** (user, 2026-12-14): **Nova
  uplata** in Avansi (and NOVA UPLATA on an open АП in Računi) opens Prodaja with `Vrsta
  računa` set to **Doplata avansa** on that chain; **Račun** / ISPORUKA opens Prodaja with
  **Račun po avansu** on that chain, its waiting items loaded (locked, remove only), as if the
  chain had been picked in the Prodaja list. This replaces the separate `Nova uplata avansa`
  screen (`S9-Racuni-Avans-NovaUplata`) and the `ISPORUKA · …` header below; what those
  screens showed (Uplaćeno dana, the tax label of the payment, Artikli · uplaćeno ·
  preostalo) must have a place on Prodaja/Naplata in Doplata avansa (open).
  The app switches to the Prodaja menu (Prodaja highlighted); no NAZAD back to Avansi or
  Računi, no `Nazad na …`; after issuing or OČISTI it stays on Prodaja with Račun. This
  replaces the return-to-origin rule of 2026-12-13.
- **+ NOVI AVANS in Avansi opens Prodaja** (user, 2026-12-14): the app switches to the Prodaja
  menu with `Vrsta računa` = **Avans** (a new chain), empty cart, nothing else set; the same as
  picking Avans in the Prodaja list. It replaces the separate new-advance screen
  (`S11-Avans-Prodaja`). In the chain view the actions are written in capitals (ADR-0031):
  **NOVA UPLATA** opens Doplata avansa, **RAČUN** opens Račun po avansu (above).
- **Items of Račun po avansu are locked** (user, 2026-12-14; quantity amended 2026-12-15):
  tapping an item offers UKLONI STAVKU and a **lower quantity** (user, 2026-12-15: "u računu
  može, ali ne u avansu": a partial delivery such as 1 of 2 chairs is lowered on the receipt,
  the advance's own article list never changes, its articles are only information, user and
  guide §9.1.1); the quantity may go down, above 0, never
  above what waits; no price or discount change. The law asks only that the ПП shows what is
  delivered (Zakon čl. 6; fiscalization-serbia/answers/advance-items-partial-delivery-edit.md).
  No item
  can be added: Brzi izbor and Traži stay in place, disabled (ADR-0032). On trial on the
  S9-Prodaja boards (`S9-Prodaja-IsporukaStavka`).
- **The last item is never removed** (user, 2026-12-14): a Račun po avansu without items
  cannot exist, so at least one item always stays. Flow:
  1. The cashier taps an item. With two or more items left, the remove dialog opens as above;
     UKLONI STAVKU takes the item off and the totals follow.
  2. With only one item left and quantity 1, the tap opens a warning instead, no remove
     dialog (one item left with a larger quantity: the dialog offers only the lower quantity,
     my assumption): `Poslednja
     stavka ne može da se ukloni` / `Račun po avansu mora da ima bar jednu stavku.`, one `OK`
     button that closes it. The item stays, nothing else changes.
  3. It is only a warning: no choice, no way around it. A buyer who takes none of the goods is
     not a Račun po avansu; that money goes back through **Refundacija avansa** (also from
     its button in Avansi; below).
  The rule is checked by the core (ADR-0020); the screen only shows the warning. A deliberate
  exception to "prevent, don't refuse" (ADR-0026 §1): the item stays tappable so the cashier
  learns why it cannot go.
- **The articles are optional and only a proposal.** If the cart has articles, they become the
  chain's article list and are printed in the advert field of the АП (on by default, the
  cashier can turn printing off: "по захтеву купца"). Later АП do not change the list
  (articles are not added to an open chain, below); the goods change at pickup.
- **An advance is issued for what was paid, also less than the amount entered** (user's
  decision, 2026-12-08). The articles and the entered amount are only information:
  `ŠTAMPAJ AVANS` turns on as soon as one payment is entered (and the date is valid), with
  `Preostalo` still shown, and the АП is for the sum of the payments. The rest is paid later
  with **Nova uplata** on the same chain. This is not so for a receipt (ПП): `ŠTAMPAJ RAČUN`
  stays off until it is paid in full (ADR-0021).
- **The Avans card** (user's decision, 2026-12-07; look of 2026-12-08): on Naplata of an
  advance one card in our green (white, a 2 px #0F766E border, an `AVANS` chip
  on the top border on the left and `IZMENI ▸` on the right) shows what belongs to the
  advance, on every screen size. Its three parts have no border of their own: a small green
  chip, `UPLAĆENO`, `KUPAC` and `NAPOMENA`, and the value below it. `KUPAC` reads like the buyer bar, `(10) PIB: 108765434`
  and in small type below `Gradnja Plus d.o.o. · domaće pravno lice` (`+ Dodaj dokument`
  when there is none), so the document's type and number are always visible on Naplata.
  The note shows `bez napomene`, then its start. It sits on top of the payment column, where
  the buyer bar is on a receipt, above the payment buttons (user's decision, 2026-12-08); it
  takes one row and keeps the payment buttons free.
  The whole card is one button: a tap anywhere opens the dialog. The **KUPAC** button is
  green (#0F766E). Since 2026-12-07 this green is the
  main colour of every screen (user's decision): side menu, selections, confirm buttons,
  calendar, info messages. Blue stays only where it carries a meaning of its own: Ček, the
  `Račun` half of the switch (#075985), the Promet tag, cashier colours, the colour palette in
  Brzi izbor.
  - **A tap on the card opens the form `Podaci avansa`** (user's decision, 2026-12-08; it
    replaces the dialog of 2026-12-07). It is the Kupac form of ADR-0021, in the same place and
    the same way: it takes the payment column, and nothing of the payment shows while it is
    open; **NAZAD** and **POTVRDI** go back to the payment. If the Kupac form is open and the
    cashier switches to Avans, it turns into `Podaci avansa` (user's decision, 2026-12-09); on an
    advance there is no KUPAC button. Added to it: `Uplaćeno dana` in the
    top line, left of **TRAŽI KLIJENTA** (the calendar; phone: the system date picker), and the
    note at the bottom (two lines, 500 characters, the system keyboard). The form shows no
    message about the date; that comes when the advance is issued (user's decision,
    2026-12-08). The document is the same: types as buttons with
    **OSTALO**, **TRAŽI KLIJENTA**, the number typed on our keypad (**ABC** for the system
    keyboard), the client's name when found. The type starts on `PIB`; an empty number means no
    document and **POTVRDI** stays on; only a wrong number (`PIB ima 9 cifara.`) turns it off.
    **NAZAD** leaves the document as it was. There is no **Ukloni kupca** here: clearing the
    number with **C** and **POTVRDI** takes the document off.
  - The document is the **same buyer** as the KUPAC key: one value on the receipt, the same
    types and checks; it stays optional. Ordinary Naplata has no card.
  - **The Račun/Avans switch is always shown and usable, Naplata too** (user's decision,
    2026-12-08; it replaces "no switch on Naplata" of 2026-12-07). A switch in Naplata keeps
    the payments already entered (a card may already be charged on the terminal) and only
    changes the document; the rest follows the kind as on Prodaja.
    It sits at the right of the UKUPNO RSD card, after KUPAC in Naplata (user's decision,
    2026-12-08; it was in the header).
  - Design: `S11-Prodaja-Avans-Naplata` (Srednji),
    `S11-Prodaja-Avans-Podaci` (the form open), `M-Avans-Naplata` (phone); spec
    `doc/superpowers/specs/2026-12-07-kartica-avans-naplata-design.md`.
- **Note on the advance** (user's request, 2026-12-06): on Naplata of an advance the cashier
  may write a free note before issuing (`Napomena na avansu`: a text field of two visible lines,
  at most 500 characters, no phrase chips; user's decision, 2026-12-07). It is printed in the advert field as
  `Напомена: …`, at the end of the details below the end line, and is not sent to the PFR. The law (Zakon o
  fiskalizaciji, art. 5) and *Обавезе* (p. 7) allow "друге податке у текстуалном формату од
  значаја за обвезника и/или купца" on the receipt; the guide v1.17 (p. 253) puts the
  buyer-requested data of an АП in the advert field. The fiscal part, including the item
  name `10: Аванс (Ђ)`, is never changed. The note is stored with the advance and printed
  again on a copy. Design: `S11-Avans-Naplata`, `M-Avans-Naplata`; test P-21 in
  [doc/testovi/prodaja/](../testovi/prodaja/p-21-napomena-na-avansu.md).
- **The cashier types only the amount received**, then pays as usual (ADR-0021). The ESIR core
  builds the advance items itself; `10–13` items are never typed by hand:
  - A payment taken with articles on the sale screen (the first АП): the amount is split over the tax labels **in proportion to the article list**.
    Rounding to the para goes to the label with the largest share; a tie goes in the order
    Ђ, Е, Г, А (my call).
  - Without articles: one item, at the label the cashier picks; default Ђ.
  - **Nova uplata** on an existing chain: one item, at the rule below.
- **Payment larger than what is left is not allowed** (user's decision, 2026-12-13; replaces
  the warning of 2026-12-06 below): Nova uplata shows `Artikli · uplaćeno · preostalo`, the
  amount is typed on the keypad at the right, and above `preostalo` a red line `Najviše
  <preostalo>` turns `ŠTAMPAJ AVANS` off. A chain without articles has no limit. Design:
  `S9-Prodaja-Doplata` (15″; `S9-Racuni-Avans-NovaUplata` deleted 2026-12-14).
- *Replaced 2026-12-13:* **Payment larger than what is left** (user's decision, 2026-12-06): the dialog shows what is
  left from the chain's article list (`Artikli · uplaćeno · preostalo`). A larger amount is
  allowed: a yellow warning under the amount, and on **Štampaj avans** one question,
  `Uplati <preostalo>` (default) or `Ipak uplati <iznos>`. The cashier decides; no manager step.
  The core never refuses the amount; only the screen asks. The excess stays on the chain and
  goes back at delivery (below), or covers an article added later. The АП prints `Више
  уплаћено` instead of `Остаје за уплату`. A chain without articles has nothing to compare
  with and is not checked. Design: `S11-Avans-Uplata-Preko`, `M-Avans-Uplata-Preko`.
- **One more payment** on an open chain (menu Avansi → Nova uplata) is money only (user's
  decision, 2026-12-07):
  - It is opened only from a selected chain and always adds to that chain; the dialog shows
    the chain and the receipt it references, with no way to pick another chain or a new one.
  - The money goes at **one tax label already on the chain**, never a new one. The chain's
    articles (removed ones left out) give the labels. With one label there is nothing to pick.
    With several, a dropdown to the right of the amount, in the same row, lists them with
    their article sums; the label with the largest sum is preselected (a tie in the order
    Ђ, Е, Г, А). A chain without articles keeps the label of its first АП.
  - The payment type is picked below, as before.
  - **Look on 15″** (user, 2026-12-13): a screen `Nova uplata avansa` inside the app, the left
    menu always visible, NAZAD at the far right of the header. Left: the advance info,
    `Uplaćeno dana` as one field (a tap opens the calendar), `ŠTAMPAJ AVANS` at the bottom.
    Right: the same keypad and payment buttons as Naplata (GOTOVINA, KARTICA by the keypad,
    INSTANT, ČEK, PRENOS, VAUČER, DRUGO). Board `S9-Racuni-Avans-NovaUplata` (deleted
    2026-12-14, replaced by Doplata avansa on Prodaja, `S9-Prodaja-Doplata`).
  - **Left column order** (user, 2026-12-13): the Kupac card (read-only, as the KUPAC bar, in
    the Avans green), `Uplaćeno dana`, the advance card (Artikli · Uplaćeno · Preostalo, the
    article list, which alone scrolls, `Poziva se na`), the payment rows, `ŠTAMPAJ AVANS`;
    every card stays in view on 1024×768.
  - **RESET** (user, 2026-12-13): the key bar holds only the RESET button, at its far right
    (below).
    NAZAD, Esc and the result go back where the screen was opened (Računi or Avansi).
  - **Risk, open:** one label for a chain with articles at several rates puts the whole payment
    at that rate, where the proportional split (above) follows the goods. The bookkeeper
    should confirm.
  - Design: `S11-Avans-Uplata`, `M-Avans-Uplata`.
- **Articles are not added to an open chain** (user's decision, 2026-12-07; replaces the
  decision of 2026-12-06 to add them on the advance's sale screen). The article list comes
  from the first АП. More money goes through **Nova uplata**; other or extra goods are settled
  at pickup in **Račun**, where the receipt is changed freely. The chain view's
  actions are **Nova uplata**, **Račun** and **Štampaj karticu** (`Dodaj artikle`,
  later `Poveži sa prethodnim`, removed). Withdrawn with it: the added article in A-11,
  [case 9](../testovi/avansi/slucaj-9/README.md), UI test
  [P-22](../testovi/prodaja/p-22-artikli-na-postojeci-avans.md) and the boards
  `S11-Avans-Dodaj`, `M-Avans-Dodaj`, `S11-Avans-Dodaj-Ukloni`, `M-Avans-Dodaj-Ukloni`.
- **Articles are not removed from an open chain** (user's decision, 2026-12-15; withdraws
  "Removing an article from the list" of 2026-12-06): the chain view has no **Ukloni**. A buyer
  who no longer wants an article settles it at pickup in **Račun** (the line is left off; money
  over goes back as Vrati višak), or at any time with **Refundacija avansa**.
  Withdrawn with it: test A-12, UI test [P-23](../testovi/prodaja/p-23-ukloni-artikal-sa-avansa.md),
  the boards `S11-Avans-Ukloni`, `M-Avans-Ukloni` and **Ukloni** in `PC-Avans`, `M-Avans`.
- **First АП:** no reference; a new chain is created.
- **Next АП:** the cashier finds the chain in Avansi (below) and presses **Nova uplata**. The АП references
  the chain's **tail**, never a receipt the cashier picked. That is how "never linked twice" is
  enforced: the cashier picks a chain, the core picks the reference.
- **Buyer ID:** entered on the first АП, on the Avans card or with KUPAC. If the chain has one, every later receipt of the chain carries the same one,
  locked (a PIB goes to SEF, Law čl. 10а; it must not appear on some receipts of the deal and
  not on others). A company buyer's PIB is required by the law; for a person it is optional.
  **Confirmed 2026-12-26 (user): the buyer is not changed on a Doplata.** Both Doplata
  screens (from Avansi, and Doplata avansa chosen in the Vrsta računa selector) show the
  chain's buyer read-only and offer no way to add or change it. The lock is our design, not a
  rule: no rule asks for the same buyer ID on the receipts of a chain
  (`answers/advance-chain-buyer-id.md`). The rules ask for a buyer ID on every АР and for the
  PIB on every receipt whose buyer is a firm (Law čl. 5 st. 2 t. 5).
- **Opciono polje kupca** (user, 2026-12-15; ADR-0021):
  - `Podaci avansa` has the same OPCIONO POLJE row as the Kupac form, under the buyer's
    document. It is entered on the first АП, with the buyer ID.
  - It is stored on the chain (`advance_chain`), beside the buyer ID.
  - Every later receipt of the chain carries it, locked like the buyer ID: further АП, the
    closing АР, the final ПП, and Refundacija and Poništavanje avansa.
  - The Avans card's `KUPAC` value shows it in its second line.
  - A chain without a buyer ID has no optional field.
- **Payment date** (user's decisions, 2026-12-06 and 2026-12-07): the field `Uplaćeno dana`
  for **every payment type**, on Nova uplata and on Naplata of the sale screen in Avans mode
  (the first advance too). Until 2026-12-07 it was only for Prenos na račun; the user wants
  the first advance, and any advance, to carry the day the money was received, whatever the
  payment type. First a large **Danas** button (`Danas · pon 07.12.`),
  then **Drugi datum ▾** for any other day. On Android it opens the system DatePickerDialog in
  the app's locale (Serbian). On the PC it opens **our own month calendar in Serbian**: the
  webview's `<input type="date">` follows the system language, not `lang="sr"` (user's
  decision). Month names and `Po Ut Sr Če Pe Su Ne`, cells of 44 px for touch, days outside
  the range greyed and not clickable, weekends and holidays in red, today with a green
  frame, ‹ › only within the range, Odustani. No "previous working day" button (user's
  decision: extra work for little gain; the deadline is still checked below). The same range
  and deadline checks hold for every payment type.
  - **Risk, open:** Law čl. 7 has a receipt issued "у тренутку" of a cash, card or instant
    payment, so an earlier date on those means the receipt was late. The till allows it
    (user's decision) and the deadline check, the confirmation and the "Avansi posle roka"
    report still apply; the bookkeeper should confirm this practice.
  - **What the rules say:** the АП is issued at the latest the next working day after the
    payment; when a wire was not seen the same day, the АП carries the payment date in ЕСИР
    време, which may be printed as "уплаћено дана" (*Обавезе обвезника фискализације*,
    Feb 2026, p. 21; PURS help "Евидентирање вирманске уплате која је старија од издавања
    рачуна Аванс Продаја"; guide v1.17, change 5 and П5).
  - **What the PFR and SUF check:** nothing about the age of the date. TaxCore takes any
    `dateAndTimeOfIssue` from 1900 to 9999 and has no error code for a date far from ПФР
    време; a malformed one is set to null in the audit package. A late АП goes through; the
    deadline is checked by the tax inspector, not by the system. Not yet confirmed by sending
    one to the sandbox (case 8).
  - **The range on the till:** today back to **30 days** (user's decision). Future days and
    older ones are greyed out in the picker; the core refuses them anyway
    (`ADVANCE_PAYMENT_DATE_OUT_OF_RANGE`), so nothing reaches the PFR.
  - **No warning** for today, the previous working day and the days between them (user's
    decision; the days between, e.g. a Saturday seen on Monday, are my call: such a payment
    is on time). Examples: Tuesday → Monday; Monday → Friday, Saturday, Sunday; Monday
    04.01.2027 → Thursday 31.12.2026 (1–3 Jan are holidays and Sunday).
  - **Older, within 30 days: a warning, the cashier decides** (user's decision). The dialog
    shows in yellow `Uplata od 03.12.2026 je trebalo da se evidentira najkasnije 04.12.2026
    (sledeći radni dan). Rok je prošao; pre izdavanja tražiće se potvrda.`; `Štampaj avans` then
    asks once more, with `Odustani` as the default (Enter, Esc), and `Ipak izdaj sa ovim
    datumom`. No manager and no PIN. The audit log keeps the payment date, the deadline and the
    cashier; the presek shows `Avansi posle roka: 1 · 300,00` (ADR-0024).
  - **Why the calendar only warns:** the state often declares extra non-working days, so the
    till's calendar can be wrong; a blocking check would then refuse a lawful receipt.
    Working days skip Saturdays, Sundays and public holidays: 1–2 Jan, 7 Jan, 15–16 Feb,
    1–2 May, 11 Nov, Orthodox Good Friday to Easter Monday, and the Monday after 1 Jan, 15 Feb,
    1 May or 11 Nov when it falls on a Sunday. The till gets the calendar from our server
    (updated when the state declares a day), keeps the last one offline, and computes it when
    it has none (my call).
  - **Never earlier than the previous receipt of the chain** (user's decision, 2026-12-06): a
    later АП of a chain may not carry a payment date before the receipt it references.
    Otherwise АП2 could say the money came before АП1's money, and the chain would read out of
    order. The earliest date allowed is the tail's date:
    - the tail is an АП: its payment date (its ЕСИР време date, or its PFR date if it had
      none). The same day is allowed: two wires can arrive the same day.
    - the tail is an АР (after a delivery or a refund): its PFR date (my call: the same rule
      for whatever the new АП references).
    - The picker greys out the earlier days and the core refuses them when it sends
      (`ADVANCE_PAYMENT_DATE_BEFORE_CHAIN`), whoever calls it. The 30-day limit still applies;
      the later of the two limits wins.
    - On the screen, in red: `Datum uplate ne može biti pre 28.11.2026, dana uplate na АП2
      …-34 (prethodni račun ovog avansa).` (an АР tail: `…, datuma АР2 …-18430 (…)`).
    - **Both orders** (user's decision): the date may be entered before the chain is linked, or
      the cashier may change the linked chain (or switch to a new chain) after the date. The
      rule is checked again on every change of the date or of the chain. The date the cashier
      entered is kept, never moved by the till: a fiscal date is not changed behind the
      cashier's back (my call). After a change of the chain the red line adds
      `Povezani avans je promenjen, a datum je ostao 03.12.2026; izaberi 04.12.2026 ili
      kasniji dan.`
    - **Checked again when issuing** (user's decision): `Štampaj avans` and `Ipak izdaj sa ovim
      datumom` check once more, and the core checks when it sends. A date before the chain is
      never issued; the dialog shows a red panel instead, with `Promeni datum` as the default:
      ```
      ⛔ Avans nije izdat: datum uplate je pre povezanog avansa
      Uplata od 03.12.2026 ne može da se veže za Avans K1-14: račun АР2 …-18430 je od
      04.12.2026, a datumi u avansu moraju da idu redom. Ništa nije poslato PFR-u.
      Izaberi 04.12.2026 ili kasniji dan, ili poveži drugi avans.
      ```
      For an АП tail the middle reads `uplata na АП2 …-34 je od 28.11.2026`. The core's
      refusal `ADVANCE_PAYMENT_DATE_BEFORE_CHAIN` carries the payment date, the earliest date
      and the tail's number, so any client shows the same text.
    - Several wires seen on the same day are issued oldest first. Once a newer wire is
      issued, an older one can only take the previous АП's date or a later one (my call: the
      screen says so; nothing more is done).
    - The first АП of a chain has no such limit.
    - The PFR accepts an АП2 whose ЕСИР време is before the PFR time of the АП it references
      (АП1 issued late on the same day): our reading, to be checked on the sandbox (Open,
      below).
  - **Never later than today** (user's decision): the picker has no later day, a typed one is
    refused on the screen, and the core refuses it again when it sends, whoever calls it.
    "Today" is the till's local date (Europe/Belgrade), which the core keeps within 15 minutes
    of SUF time (ADR-0015).
  - **Sent:** today, no `dateAndTimeOfIssue`. An earlier day: that date with the time of issue
    (my call), local time, printed as "Uplaćeno dana: dd.mm.yyyy". The core checks the date
    again at sending: a dialog left open past midnight sends the date as it is then.
  - Tests: H-01, H-01a, H-01b, H-01c, H-01d in [doc/testovi/avansi.md](../testovi/avansi.md), case 8.
  - Design: `S11-Avans-Uplata` (Friday on Monday, no warning), `S11-Avans-Uplata-Rok`
    (Thursday on Monday: warning and confirmation), `M-Avans-Uplata` ("Nova uplata" on
    the Avansi screen), `S11-Avans-Uplata-Lanac` and `M-Avans-Uplata-Lanac` (the date
    entered, then the chain changed: red line, `Štampaj avans` off), `S11-Avans-Uplata-Odbijen`
    (the refusal panel).
- What the screen shows when a chain is called (sketch):
  ```
  Avans K1-12 · Petar P. · 064…
  АП1 01.12. 200,00 · АП2 02.12. 200,00 · АП3 04.12. 300,00
  Uplaćeno 700,00 · Iskorišćeno 0,00 · Na raspolaganju 700,00
  Artikli: Artikal 1.000,00
  ```

### The Avansi menu as drawn (user, 2026-12-15)

- **List:** filter chips `Otvoreni (n)` (the default) and `Svi` (closed and cancelled chains
  too, marked `Zatvoren` / `Poništen`, nothing can be linked). A search or scan with one hit
  selects that advance.
- **Header of a selected advance:** only the first АП's PFR number (smaller type, one row), the
  buyer line, and the balances `Uplaćeno`, `Iskorišćeno`, `Vraćeno`, `Na raspolaganju`; no
  state pill (the state is in the list and in the closed/cancelled banner).
- **Under it one row:** the framed red Refundacija avansa button on the left, `Uplaćeno:
  <payment types>` (no amounts) on the right.
- **Artikli u avansu:** receipt-style lines (above); **Računi u avansu:** the chain, a ПП node
  in the Račun colour azure (ADR-0031 "Four colours").
- **Actions:** + NOVI AVANS, NOVA UPLATA, RAČUN and Refundacija avansa all lead to Prodaja set
  up for them; no dialog for them inside Avansi. ŠTAMPAJ KARTICU prints the card with the wait
  text `Štampa se kartica avansa…`.

### Finding a chain (Avansi)

- One search screen, the Avansi menu, opened from the menu (and later from Računi,
  PLANNING.md 5):
  - the **PFR number of any receipt in the chain** (typed on the keypad or scanned from the QR
    code of the customer's АП, ADR-0008)
  - the buyer: name, phone, buyer ID
  - a list of **open chains**, newest first
- **The Prodaja picker `Izaberi avans`** (user, 2026-12-14): one field takes the PFR number of
  any receipt of the chain (whole or part, or its scanned QR), a PIB or another buyer document
  number, or a firm or person name. A name or PIB finds the buyer first, then lists that buyer's
  open chains. The list is always newest first, by the date the chain was opened (the date shown
  in the row). The same for `Izaberi predračun`, by the date issued.
- Any receipt of a chain finds the whole chain. A closed chain is shown but cannot be picked
  ("Avans je zatvoren").
- **Easy to find the previous receipt** (user's request, 2026-12-05). The cashier never looks
  for the receipt to link to; the screen shows the whole chain and the core links to the tail:
  - **Scan any receipt.** The customer usually keeps the first АП. Scanning it opens the chain
    and says so: `Skeniran je АП1 …-20 od 20.11. To nije poslednji račun u avansu. Sledeći
    račun poziva se na poslednji: АП2 …-34 od 28.11.`
  - **The chain view** lists every receipt from the first down, each with its PFR number,
    date, amount, payment type and what it references (`poziva se na АП1 …-20`). The АП/АР
    line is drawn as a line of dots; a ПП hangs under the АР it references. The tail is marked
    `POSLEDNJI`, and below it a dashed line `Sledeći račun poziva se na АП2 …-34`. Every receipt
    opens in Računi.
  - **Artikli u avansu**, above the receipts (user's request, 2026-12-06): the chain's
    article list, each line as on a receipt (user, 2026-12-15): the article name, `quantity ×
    price` (the price stored on the chain, D-02) and the amount, nothing else (no tax label, no
    delivery column, no Ukloni); only when some of it is delivered, one small line under it,
    `Isporučeno: 1`, only the delivered quantity, no unit, no "od" (nothing while it all waits);
    below it `Ukupno · isporučeno` and `Preostalo za uplatu` (articles − paid + refunded).
    A chain without articles shows no list. On Mali (1024×768) the articles
    and the receipts are two tabs, `Artikli · 3` and `Računi · 5` (user's request,
    2026-12-06); the chain opens on Artikli, or on Računi when it was found by scanning a
    receipt. On Srednji both are shown, one above the other.
  - **In Računi** a receipt shows both directions as buttons: `Poziva se na …` and
    `Na njega se poziva …` (several, when an АР has both a ПП and a later АР), each opening that
    receipt, plus `Ceo avans K1-14`, which opens the chain view.
  - The search says why nothing can be linked: a closed chain, or a scanned receipt that is
    not an advance
    (`Račun …-18440 nije deo avansa`).
  - Design: `PC-Avans`, `S16-Avans`, `S9-Avans`, `S11-Avans-Skener`, `S11-Avans-Zatvoren`,
    `S11-Avans-Nema`, `M-Avans`, `M-Avans-Skener` on the "ECRS Sale
    Screen Concepts" canvas; the links in `PC-Racuni` and `M-Racuni`.

### Using the advance: the final receipt

- The cashier picks the chain in Avansi and presses **Račun** (below). The chain's article list is
  added to the cart, except articles already in it, **at the price stored on the chain** (the
  price agreed when the advance was taken; my call). *(Amended 2026-12-14/15: the price is
  locked and no article is added; the cashier only deletes lines or lowers a quantity, see
  "Items of Račun po avansu are locked".)*
- Payment (ADR-0021) gets one locked row above the payment types:
  ```
  Za uplatu            1.000,00
  Avans K1-12           −700,00   (locked)
  Gotovina               300,00
  Preostalo / Kusur        0,00
  ```
  The advance used = **min(available, cart total)**. The cashier pays only the rest.
- **ŠTAMPAJ RAČUN issues, in one command of the ESIR core:**
  1. **АР** for the advance used, items per tax label taken from the chain's available amounts,
     referencing the chain's tail. Not printed for the buyer.
  2. **ПП** with the real goods, referencing that АР, with only the remainder as payment.
- **Which labels an АР takes** when it uses only part of the advance: first the label of the
  goods, then the others in the order Ђ, Е, Г, А (my call; any order gives the right tax,
  because the АР reverses each label and the ПП charges the real ones).
- **Printed on the ПП**, below the end line (not sent), in the order of "What is printed below
  the end line" below:
  ```
  Последњи аванс:
    <PFR number of the last АП>  <date>
  Плаћено авансом:              700,00
  ПДВ на аванс:                 116,67
  За уплату:                    300,00
  ```

### What is printed below the end line

User's decision, 2026-12-06.

- The guide v1.17 (p. 28) lets the ESIR add its own text only above `ФИСКАЛНИ РАЧУН` and below
  `КРАЈ ФИСКАЛНОГ РАЧУНА`. Nothing is added between them, not even next to the payment lines:
  that part is the PFR's.
- Directly below the end line, before the shop's footer (`receipt.footer`, ADR-0020), every
  receipt of a chain prints, in this order:
  1. ~~`Аванс бр.: K1-12`, with `(затворен)` once the chain is closed~~ (dropped 2026-12-14,
     no own number; written here 2026-12-21, audit K-04);
  2. what the receipt is linked to:
     - on an АП, `Веза: …-34  28.11.2026` (the receipt it references; none on the first АП);
     - on the ПП, `Последњи аванс:` and the last АП's full number and date (mandatory);
  3. `Уплаћено дана`, when the payment date is earlier;
  4. the sums:
     - on an АП, `Укупно артикли`, `Уплаћено авансом`, and `Остаје за уплату` or
       `Више уплаћено`;
     - on the ПП, `Плаћено авансом`, `ПДВ на аванс`, `За уплату`, and `Преостало на авансу`
       after a partial delivery;
  5. a line, then the details:
     - on an АП, `Аванс за:` with the articles (an article added on this АП gets
       `додато <date>` under it), then every payment on the chain (`Аванси:`), then the
       `Напомена`;
     - on the ПП, the payments, what was returned, and what still waits (`Чека се:`).
- The articles are printed on the buyer's request: on by default, and the cashier can turn
  them off. The chain number and the sums are always printed.
- The АР povraćaj keeps its own order: the title (`Повраћај вишка аванса`) first, because it
  is a refund.
- Examples: `*-stampa.txt` in [doc/testovi/avansi/](../testovi/avansi/).
- **Never a ПП that references an АП, and never a ПП after an advance without an АР.** The core
  refuses both (`ADVANCE_NEEDS_REFUND`): the advance would be taxed twice and the receipt would
  be wrong under Law čl. 15 t. 2.

### Partial delivery

- Required, not optional: when part of the goods is taken, the receipt for that part is issued
  then (Law čl. 6), so it is in the first version.
- Each delivery is one **АР + ПП** pair. The АР takes only the advance used for that delivery;
  the rest stays available, with no new АП. Example: advance 700 for a table 500 and chairs
  500. Table today: АР1 500, ПП1 500, pays 0, available 200. Chairs in ten days: АР2 200,
  ПП2 500, pays 300, available 0, chain closed.
- All the chain's articles still waiting go into the cart (**Račun** from the chain, below); the cashier
  deletes what is not taken today. An article not on the receipt, or a smaller quantity, stays
  on the chain's list as waiting (`Isporučeno: 40`).
- **Reference of a later АР:** the chain's tail (АР2 → АР1), as in PURS help case 4. The guide
  says "на исти рачун Аванс Продаја" instead; PURS question 26.
- A new АП may follow an АР in the same chain (case 3), when the customer brings more money.
- The chain closes when the available amount is 0 and the cashier confirms nothing more will be
  delivered, or automatically when available reaches 0 (my call: automatically).

### Račun from the chain: the delivery screen

User's decision, 2026-12-06.

- **Račun** in the chain view (named `Isporuka robe` until 2026-12-07; renamed, user's
  decision) opens the sale screen as a receipt of that chain:
  - the header `ISPORUKA · K1-15 · Jelena Simić`;
  - in the cart, every article of the chain still waiting, at the price stored on the chain,
    tagged `iz avansa`;
  - the line `Račun 1.000,00 · uplaćeno na avansu 700,00 · za doplatu 300,00` (or
    `· na avansu ostaje 100,00`), what still waits (`Čeka isporuku: Stolica 4 kom`) and
    `Veza: <tail>`.
- **Only the chain's articles** (user's rule, 2026-12-13; replaces "the cashier changes the
  receipt freely" of 2026-12-06): the receipt holds only articles of the first АП. The cashier
  may delete lines and lower a quantity down to what still waits (a partial delivery), never
  add an article or raise a quantity above what waits. PLU, barcode, search and Brzi izbor
  refuse it: `Na računu po avansu su samo artikli iz avansa. Ostalo se prodaje posebnim
  računom.` Anything else is a separate ordinary Račun, or the link is dropped (below). The price
  is locked (2026-12-14, "Items of Račun po avansu are locked").
  - **A chain without articles** (my assumption, open): there is no list to keep to, so the
    cashier adds the articles taken, up to the chain's money or with a doplata.
- **The link can be dropped** (user, 2026-12-13): the green strip `ISPORUKA · …` has ✕ at its
  far right. It asks `Prekinuti vezu sa avansom K1-12?` (`Račun više neće biti povezan sa
  avansom. Avans K1-12 ostaje otvoren, ništa se ne izdaje.`), NAZAD / PREKINI VEZU. After it the
  strip, the balance line, the `iz avansa` tags and the locked advance row go; the items stay
  and it is an ordinary Račun. **No Parkiraj on Isporuka**, on Prodaja nor on its Naplata.
- **The receipt is never empty** (the general rule for every receipt). With no lines, Naplati
  says `Račun je prazan. Ako kupac ne uzima ništa, avans se otkazuje u Avansima.`
- **The screen cannot become an advance.** The sale screen has no Promet/Avans switch, so the
  chain's articles are never added to the chain a second time. More money goes through Nova
  uplata; new articles never join the chain.
- **Naplata:** the first payment row is `Avans K1-15 700,00`, locked. The buyer pays only the
  rest. Issuing is the АР + ПП pair above: the ПП references the АР, and the АР the chain's
  tail.
- **A receipt smaller than the money on the chain** gets one question on Naplati:
  `Na avansu ostaje 100,00`. It shows `Račun`, `Uplaćeno na avansu`, `Avans pokriva račun`,
  `Ostaje`, and what still waits. The choices:
  - `Ostavi 100,00 na avansu · avans ostaje otvoren`: the default while an article still waits
    (a partial delivery). Also allowed when nothing waits: the chain stays open with money
    only, like an advance without articles.
  - `Vrati 100,00 kupcu · avans se zatvara`: the default when nothing waits. This is Vrati
    višak (below): an АР povraćaj, then the АР + ПП. Also allowed while articles wait: they
    leave the chain.
  - `Nazad na račun`.
  Naplata then says what happens: `Na avansu K1-15 ostaje 100,00 i avans ostaje otvoren.` or
  `Kupcu se vraća 100,00 (Gotovina, kako je uplaćeno) · ID kupca … · za gotovinu КР sa
  potpisom kupca.`
- **A receipt that uses all the money while articles still wait** (my call): the chain closes,
  because available is 0. Naplata says
  `Avans K1-15 se troši ceo (700,00) i zatvara se. Ostatak (…) kasnije se prodaje običnim računom.`
- **Design:** `S11-Avans-Isporuka`, `S11-Avans-Isporuka-Visak`, `S11-Avans-Isporuka-Naplata`,
  and `M-Avans-Isporuka`, `M-Avans-Isporuka-Visak`, `M-Avans-Isporuka-Naplata`. **Isporuka
  robe** in `PC-Avans` and `M-Avans` opens them. The mock always opens `K1-15`.
- **UI test:** [P-24](../testovi/prodaja/p-24-isporuka-robe.md).

### Advance larger than the goods, and cancelled orders

- At the last delivery, when the available amount is larger than the goods (`Vrati` in the
  question above): the excess goes **back to the customer** first, as a money refund, then the closing pair:
  1. **АР (povraćaj)** for the excess, referencing the tail: a real refund, as in ADR-0025:
     buyer ID required for cash, a **КР** with the buyer's signature for cash, money out of
     the drawer. Every cashier may do it (user, 2026-12-14 and 2026-12-17; ADR-0025).
     **How the money goes back** (decided 2026-12-05, the general rule of ADR-0030): **only to
     the payment types the chain received**, never more per type than is left in it. An
     advance paid by card goes back only to the card. The law doesn't require it; we do, and
     the core enforces it (`REFUND_PAYMENT_TYPE_NOT_PAID`), so the UI never offers another
     type except through ADR-0030's exception (reason + exception PIN, per the setting). The screen shows how the customer paid on the chain (e.g. `Kartica 500,00 (АП1) ·
     Gotovina 500,00 (АП2)`):
     - one type on the chain: no choice, one read-only line `Vraća se: Kartica 300,00`;
     - several types: the cashier picks **which type goes back first**, Gotovina by default
       when the chain has cash. That type goes back up to what is left in it; the rest comes
       from the other types, latest received first. Each choice is one row showing the whole
       result; nothing is typed, **no free split**. E.g. 600 back of Kartica 500 + Gotovina
       500: either `Gotovina 500 + Kartica 100` (Kartica 400 stays) or `Kartica 500 +
       Gotovina 100` (Gotovina 400 stays).

     One АР carries all the payment types. Any cash part needs the buyer ID and a КР. The card
     part is refunded by the cashier on the terminal; no КР when nothing goes back in cash.
  2. **АР** for the rest, then **ПП**, as above, paying 0.
- **The order is cancelled** (no goods at all): one АР (povraćaj) for the whole available
  amount, money back, chain closed with no ПП.
- *(Replaced 2026-12-15 by "Refundacija avansa" below: any amount up to what is available
  may go back; the trash icon on one payment is gone.)* **Otkaži avans, and nothing smaller** (user's decision, 2026-12-06, to keep it simple): the
  chain view has one money-back button for the whole advance: a **trash icon in the header**,
  between the chain's name and the balances (label `Otkaži ceo avans · 1.000,00`), the same
  icon as on each АП card, not among the bottom actions (user's decision, 2026-12-06). It returns the **whole** advance and
  closes the chain, and it is allowed **only before the first delivery** (the chain has only
  АП). The cashier never picks which АП: the dialog lists every payment of the chain, and the
  core issues **one АР for the sum**, referencing the chain's tail (as a closing АР; test
  E-01a). The dialog shows every АП of the chain with its label and link (`АП2 · vezan za АП1`),
  so the cashier sees that the linked payments go too; one already returned by the trash is
  shown greyed (`već vraćeno ranije`) and not counted. The amount is not typed. Each payment type goes back in full, so the cashier has
  nothing to choose: `Vraća se: Kartica 500,00 · Gotovina 500,00`. Cash needs the buyer's
  document and a КР; card goes back on the terminal. There is no free partial refund (no
  amount typed).
- *(Withdrawn 2026-12-15, user: one payment back is now Refundacija avansa with that amount.)*
  **One payment back: the trash icon** (user's decision, 2026-12-06): in the chain view every
  АП that has not gone back has a trash button. It opens `Otkaži uplatu АП1 od 20.11.` with
  that payment only (`20.11. · Kartica 500,00`), and the advance stays open with the rest
  (`Avans ostaje otvoren sa 500,00`); on the last remaining payment it closes the chain. The
  core issues one АР povraćaj that **repeats that АП in full**: the same items per tax label,
  the same payment type and the whole amount, so nothing is chosen or typed. It **references
  that АП** (checked 2026-12-06): *Обавезе обвезника фискализације* (2025-01, p. 25) says a
  refund transaction references the PFR number of the sale receipt "на који се односи
  повраћај ... целог или дела аванса", and PURS help "Референтни број" says the reference
  "идентификује који се претходно издати фискални рачун рефундира". In the chain view the
  refund hangs under its АП like a ПП under its АР, and the **tail does not move**: the next АП
  and the closing АР still reference the last АП (guide v1.17 §9.1.1). It is a customer
  refund, not the error cancellation of §9.3 (own PIB, for a cashier's mistake). Buyer ID
  (*Обавезе* p. 27, guide §9.6, which names "одустајање од куповине у случају претходно
  плаћеног аванса"): cash needs the buyer's document (codebook, never a JMBG) and a КР; for
  card or another non-cash type the rules ask no document, but our screen still asks for one
  (below). No bank account number is asked for a wire back (user, 2026-12-14; no rule asks
  for it, fiscal answer `payment-type-by-buyer.md`: the request has no such field; the bank
  order is the shop's own business). The АП is marked
  `VRAĆENO` in the chain.
- **Buyer ID on Otkaži avans and on the trash icon** (user's decision, 2026-12-06; checked the
  same day): one document picker in every cancel dialog, **prefilled with the chain's buyer ID
  when it has one, and the cashier may change it**, e.g. when someone else takes the money.
  The rules don't require the refund to carry the same ID as the advance: guide v1.17 §9.6 asks
  only for "број личне карте или други документ у складу са шифрарником" and the reference;
  the error cancellation (§9.3) carries the seller's own PIB, a different ID than the
  original; *Обавезе* (2025-01, p. 27) asks no document for a card or account refund; TaxCore
  *Create Invoice* makes `buyerId` mandatory only where the law asks, with no check against the
  original. The ID identifies whoever takes the money and signs the КР. To check on the
  sandbox: a refund whose ID differs from the АП's is accepted.
  - The picker follows the document entry rule of ADR-0025 (user's decision, 2026-12-06):
    the type from a dropdown (our own, never a native `<select>`, ADR-0031 rule 20; audit K-11,
    2026-12-21) (`Lična karta` 20, `Pasoš` 23, `Strani pasoš` 30,
    `Lična karta EU` 36, `PIB` 10, `JMBG preduzetnika` 11), then the number in a **native text
    field**; changing the type clears the number. PIB 9 digits, JMBG 13, the others not
    empty. Never a person's JMBG (*Обавезе* p. 27).
  - **Default:** the type and number on the advance (the chain's buyer ID). A chain without
    one starts **blank**.
  - **Both fields are required** in every cancel dialog, for every payment type: the button
    stays off until they are valid (user's decision, 2026-12-06). This is stricter than the
    rules, which ask a document only for cash; for a card the ID still goes on the АР. A wire
    also needs the buyer's account number: picked from the client's `Računi` for 10, 12, 14,
    16, otherwise typed in the dialog for this refund only and never saved on the client
    (natural and foreign persons keep no account, ADR-0021; user's decision, 2026-12-13).
  - The hint shows what goes on the refund: `ИД купца 20:012345678 · iz avansa`, or
    `· promenjeno, u avansu je 20:012345678`.
  - A document typed or changed only for this refund is not stored on the chain (as for the
    closing АР).
  - The trash icon is offered only before the first delivery, like Otkaži avans. Tests E-04
    and [case 10](../testovi/avansi/slucaj-10/README.md) (first, middle, last payment back; one
    payment only: case 4); design `S11-Avans-Otkazi-Uplatu`, `M-Avans-Otkazi-Uplatu`.
- **Refundacija avansa in the Vrsta računa list** (user, 2026-12-15; replaces "after a delivery
  Otkaži ceo avans is not shown; the rest goes back only at the last delivery as Vrati višak",
  which left no way to pay back the rest when the buyer takes nothing more):
  - Its own option in the `Povraćaj` group, under Refundacija računa (off on Naplata). It opens **Nađi avans** (the Doplata avansa picker: open advances with money
    available; any receipt of the chain, scanned or typed, finds it).
  - **The same flow and screens as Refundacija računa** (user, 2026-12-15; no screen of its
    own). The law allows a refund of "целог или дела аванса" (fiscal answer
    `advances-checklist.md` 6). After the pick, Prodaja shows the advance's articles
    **read-only** (receipt-style lines, `Isporučeno: 1` under a delivered one; nothing to
    delete or change), with `Avans` where Refundacija računa says `Račun` (`Refundacija avansa
    · …-150400`). **ISPLATI** opens the same Isplata: the payment rows only in the types paid,
    each at most what was paid in that type and not yet returned (`Gotovina do 200,00`), the
    cashier types how much goes back in each, prefilled with everything available (the whole
    advance before a delivery, the rest after one), never more in total. The same Kupac card:
    the buyer document required, prefilled from the chain (rule above). **IZDAJ REFUNDACIJU**
    issues one АР povraćaj for the total, referencing the chain's last АП (the receipt the
    refund is about, *Обавезе* p. 25; before a delivery that is the tail; sandbox 38), with a
    КР for cash.
  - **Less than available:** the chain stays open with the rest (`Avans ostaje otvoren sa
    300,00`). **All of it:** the chain closes, and articles still waiting leave it.
  - **Tax labels** (my assumption): the amount is split by label in the same proportion as
    what the chain still holds per label (as the closing АР). Sandbox 39.
  - **In Avansi** the button `Refundacija avansa · <available>` (a framed red trash button at
    the left of the `Uplaćeno:` row) opens this same flow with the chain, on Isplata, also after
    a delivery while money is available; hidden on a closed chain or with nothing available.
    There is no trash icon on one payment any more (user, 2026-12-15).
  - Vrati višak at the last delivery stays as it is (Naplata of Račun po avansu).
  - Sandbox 38: an АР povraćaj referencing the АП after the chain already has an АР for a
    delivery.
  - A wrong АП (a cashier's mistake) is not refunded but cancelled: `Poništavanje avansa`
    (below).

### Several receipts in one command: recovery

- Closing issues two or three fiscal receipts in a row. The chain goes to `closing` with the
  planned steps before the first request. Each step stores its `RequestId` before sending
  and its PFR number and time after, with the states of ADR-0011 "Amendment 2026-12-06"
  (`pending`, `signed`, `not_sent`, `not_found`, `failed`).
- **Before the first step** the core checks the PFR (`/attention`, `/status`), and **every
  step of one closing goes to the same PFR** (user's decision, 2026-12-06), even if the other
  one comes back in between.
  - The default PFR does not answer: the till is blocked by the PFR band (ADR-0011, F-03,
    2026-12-17); nothing is offered, only a manager switches the active PFR on the tab. (Until
    2026-12-21 this said "Zatvori na L-PFR?" with the cashier confirming.)
  - No PFR answers: `Nema veze sa ПФР-om. Avans nije zatvoren.` Nothing is sent and the chain
    stays `open`. This leaves only the seconds between the АР and the ПП for a failure.
- After a crash or power cut, the core resumes the chain from the first step without a PFR
  number: it checks that step's `RequestId` on its PFR, and only then continues. An АР is never
  issued twice; a ПП is never issued without its АР.
- The sale screen shows a chain stuck in `closing` as a problem ("Avans K1-12: račun nije
  završen") with **Nastavi**.
- **Once the АР is signed, the ПП is frozen** (my call): the cart and payments stay locked and
  **Nastavi** only re-sends that same ПП. If the ПП cannot be issued at all (the PFR refuses
  it, or the customer leaves), a manager can **Poništi zatvaranje**: an АП with
  `10:<own PIB>` that references the АР and carries its items, the way TaxCore cancels a
  refund ("Advance Refund is cancelled with an Advance Sale"; guide *Обавезе* p. 26). The
  advance becomes available again and the chain goes back to `open`. No money moves; it goes
  to the audit log.
- **Poništi zatvaranje only when the ПП certainly does not exist** (user's decision,
  2026-12-06): its last row is `not_sent`, `not_found` or `failed`. While it is `pending`
  (sent, no answer) the button is grey with `Čeka se odgovor ПФР-a za račun.`: if that ПП was
  signed, reopening the advance would count the money twice in SUF.
- **The goods stay in the shop until the ПП is printed** (my call). If the customer cannot
  wait and the ПП certainly does not exist, the manager cancels the closing and gives back the
  extra payment the way it came (cash from the hand, card reversed on the terminal,
  ADR-0030); the advance stays open for the next visit.

### Buyer ID on the АР, and the payment type of the closing АР

- **Buyer ID on a closing АР** (PURS help: mandatory on refunds): the chain's buyer ID; if the
  chain has none, the payment screen asks for the buyer's document (ADR-0025 codebook) before
  closing. Provisional until PURS question 25.
- **A buyer ID given later** (my call): it is stored on the chain from then on and sent on the
  АР and the ПП, and on any later АП. Earlier АП are not re-issued: the guide allows
  re-issuing with a buyer ID only right after the sale (*Обавезе* p. 27). A **company PIB**
  given only at pickup is allowed with a warning that the earlier АП should have carried it;
  it goes on the АР and ПП. An ID document collected only for the АР (a person) is not put on
  the ПП.
- **Payment of a closing АР** (no money moves, but TaxCore needs a payment): provisionally
  **what is left per payment type** on the chain, for the АР's amount (decided 2026-12-05,
  replaces "the type of the first АП"):
  - a refund takes its amount from the type the cashier chose first, up to what is left in
    it; the rest comes from the other types, latest received first;
  - a closing АР takes from what is left in the order the money was received (first АП first);
  - e.g. Kartica 500 + Gotovina 500 received, 400 refunded in cash: the closing АР 600 has
    `Card 500 + Cash 100`; refunded to the card instead: `Card 100 + Cash 500`.

  Provisional until the sandbox and PURS question 24. The choice lives in **one place in the
  core**.
- **Payment of a ПП fully paid by advance:** provisionally `[{ amount: 0, Cash }]`; the
  alternative is the full amount with the advance part as `Other`. The first sandbox test
  decides (PURS question 24); the choice lives in one place in the core.

### Cancelling a wrong АП

- As ADR-0025 "Poništavanje računa on Prodaja", but its own option `Poništavanje avansa` in
  the Vrsta računa list, under Poništavanje računa (user, 2026-12-15; its picker lists only
  АП): an АР with `10:<own PIB>`, referencing the wrong АП, with all its items (guide §9.3).
- **Only a clean АП:** the chain's tail with nothing linked after it, no later payment, no
  АР or ПП. The picker shows any other АП disabled with its reason (`Prvo poništi kasniju
  uplatu …-34.`, `Avans ima račun …-41.`). After a cancellation the previous АП is the tail
  again, so payments are cancelled backwards, one at a time. When the first АП is cancelled
  too, the chain has no money and is `Poništen`, with no actions; a predračun the advance was
  made from goes back to `Otvoren` (user, 2026-12-15; ADR-0032).
- Its amount leaves the chain's received amount. No result dialog and no "correct advance":
  the cashier makes a new payment from `Vrsta računa` (Avans, Doplata avansa) if needed. A
  company buyer gets the "Obaveštenje kupcu" from Računi (ADR-0025).
- Poništavanje is for an error on the АП itself (amount, buyer, payment type). A buyer who
  wants the money back gets Refundacija avansa (a refund, buyer ID and КР for cash).
- Which receipt the next АП, АР or cancelling АР references after a cancellation is not in
  the documents (PURS 27, SANDBOX-TESTS 27); one place in the core decides it.

### Advances received before e-fiscalization

- **Later, not in the first version** (user, 2026-12-15; PLANNING 41). The rest of this part is
  kept for then.
- Manager only. On closing, the manager adds an external advance to the chain: the reference
  `XXXXXXXX-XXXXXXXX-<document no>`, its date, and the amount per tax label. It counts as
  received; the first АП or АР of the chain references it. Goes to the audit log.

### Reports and presek (amends ADR-0024)

- Money is counted when it enters or leaves the drawer; goods when they leave the shop:

  | Receipt | Money per payment type | Turnover per label (as SUF) | Articles, stock |
  |---|---|---|---|
  | АП | + payment, as "Primljen avans" | + | – |
  | closing АР | 0 | − | – |
  | АР povraćaj | − refund | − | – |
  | ПП after advance | + remainder only | + full | + sold, stock − |

- **Presek stanja** gets an **Avansi** block and a reconciliation line:
  ```
  Prodaja robe                          1.000,00
    plaćeno danas                         300,00
    plaćeno ranije avansom                700,00
  Primljeni avansi danas                    0,00
  Vraćeni avansi                            0,00
  ─────────────────────────────────────────────
  Novac u kasi                            300,00 = plaćeno danas + avansi danas − vraćeno
  Otvoreni avansi (svi dani)   5 · 14.500,00
  ```
  A day can show sales with no money, or money with no sales; the block explains both.
- The **Artikli** report counts goods on the ПП, never on the АП.
- **Finansijski** (my call) shows **Prodaja robe** (ПП and ПР) apart from **Avansi** (АП and
  АР). ADR-0024's rule "Artikli total = net in Finansijski" now reads "= Prodaja robe". The
  per-label turnover block stays as SUF counts it (АП +, АР −, ПП +), for the accountant.
- A **closing АР is not a refund** in refund counts and totals; an **АР povraćaj** is.

### Kartica avansa

- In the chain view, **Štampaj karticu**: every receipt of the chain with PFR number, date,
  amount per label and verification URL, the buyer and the state; marked `OVO NIJE FISKALNI
  RAČUN`. For the buyer, the accountant or an inspector. Not a fiscal document.
- **Kept** (user, 2026-12-14): useful for the buyer, and it is not fiscal, nothing goes to
  the SUF. The button is written `ŠTAMPAJ KARTICU` (ADR-0031). It is the one print beyond the
  receipts the rules prescribe. No rule forbids or shapes such a print; `OVO NIJE FISKALNI
  RAČUN` is prescribed only for copy, training and proforma, so here it is our choice (fiscal
  answer `nonfiscal-statement-kartica-avansa.md`). To keep it unlike a receipt (our inference,
  candidate PURS question): its own title, PFR numbers, dates, amounts per label and the
  verification URL as plain text, no QR code, no `КРАЈ ФИСКАЛНОГ РАЧУНА` line.

### Several tills

- **A till sees and uses only its own chains** (decided 2026-12-05). Chains sync to the
  backend with the receipts (ADR-0006), so the back office sees them, but a till never gets
  another till's chains: no read-only view, no "on another till" message, no test for it
  (2026-12-06). No lock protocol is needed, and two tills can never reference the same tail.
- Handing a chain to another till or shop is phase 2 (PLANNING 18). The SUF documentation does
  not tie a reference to the device that signed it, so the hard part is ours: ADR-0006 has no
  channel for records that several devices change.

### How a chain ends

- **Only by delivery** (one or more АР + ПП) **or by a refund** (АР povraćaj: the excess at the
  end, or a cancelled order). Decided 2026-12-05.
- **The shop keeping the advance** (a forfeited deposit) is not supported.

### Roles (ADR-0020)

| Function | Cashier | Manager |
|---|---|---|
| Issue an АП, call a chain, final receipt with advance | ✓ | ✓ |
| АР povraćaj (Refundacija avansa, excess) | ✓ (every cashier may refund, ADR-0025) | ✓ |
| АП with an earlier payment date (any payment type, up to 30 days back; past the deadline after a confirmation) | ✓ | ✓ |
| Cancel a wrong АП (Poništavanje avansa) | ✓ (as Poništavanje računa, ADR-0025) | ✓ |
| Advances from before e-fiscalization | – | ✓ |

### `esir-api`

- `advance.issue { chainId?, amount, label?, articles?, buyer?, paidAt?, payments }` → the АП
  and the chain
- `advance.find { pfrNumber | chainNo | text }`, `advance.list { state }`,
  `advance.chain { chainId }`
- `cart.attach_advance { cartId, chainId, articleIds? }`; then the usual `receipt.issue` closes
  the advance (АР, ПП) as one command
- `advance.refund { chainId, amount?, firstPaymentType?, buyerId? }`: excess, part of the
  advance, or a cancelled order; the core splits the amount over the types the chain received
  (above; `firstPaymentType` must be one of them and matters only when there are several),
  and `buyerId` is required when any part goes back in cash. An amount less than the available
  one leaves the chain open
- `advance.add_external { chainId, reference, date, amounts }`: manager only
- `advance.resume { chainId }`, `advance.print_card { chainId }`
- Errors: `ADVANCE_CHAIN_CLOSED`, `ADVANCE_CHAIN_BUSY` (closing),
  `ADVANCE_NEEDS_REFUND`, `ADVANCE_EXCEEDS_AVAILABLE`, `REFUND_PAYMENT_TYPE_NOT_PAID`,
  `BUYER_ID_REQUIRED`, `NOT_ALLOWED`

## Amendment 2026-12-26: the advance screens work the same as Račun

Accepted by the user on the boards; the look is in ADR-0021, "Amendment 2026-12-26". Where
the text above describes the UKUPNO RSD card on top, the Kupac form "in the same place" or the
title `Nova uplata avansa`, this replaces it.

- **New advance:** the same totals block as a receipt, with line and receipt discounts
  (ADR-0012). The `Avans` card on Naplata has the chip `DODAJ KUPCA` / `IZMENI` and opens
  `Podaci avansa`, which is a window over the dimmed screen.
- **Avans po predračunu:** the same block, locked: the lines, the prices and the discount
  come from the predračun.
- **Doplata avansa:**
  - The header is the same as on the other screens: `Naplata` and the `Vrsta računa`
    selector showing `Doplata avansa`, not the title `Nova uplata avansa`. Choosing Račun,
    Avans or Predračun there leaves the doplata and opens an empty Prodaja of that kind.
  - It is one screen, whether it is opened from Avansi (NOVA UPLATA) or chosen in the
    selector (which first opens `Izaberi avans`).
  - The totals block is the one row `UKUPNO RSD` at the top of the payment card; a doplata
    has no discount.
  - The `Avans` card shows the chain's buyer read-only: no chip, a tap does nothing, and a
    chain without a buyer offers no way to add one (see "Buyer ID").
- **Račun po avansu:** on Naplata the `Račun` card has `DODAJ KUPCA` / `IZMENI` and opens the
  buyer window when the chain has no buyer ID; with a buyer ID the same card is read-only.
  The lines stay locked as above.

## Consequences

- The cashier never types an advance item, a reference or a sum of advances; the core does all
  three, so the receipts the guide requires come out in the right order with the right
  references.
- "Never linked twice" holds by construction: a chain has one tail and one state.
- One press on ŠTAMPAJ RAČUN can issue two or three fiscal receipts; the chain's `closing`
  state makes that safe across crashes.
- The presek separates goods, money and advances, so a day with sales and no cash, or cash and
  no sales, adds up.
- New in `esir.db`: the chain, its article lists, per-label received and used amounts, and
  the money per payment type (received, refunded, used by closings).
- The payment screen gets a locked "Avans" row; the main menu gets "Avansi".
- Advances need the Advanced ESIR class; the Avansi menu and the Avans switch are hidden on tills
  without it.
- Several details wait for the sandbox and PURS (below); each lives in one place in the core.
- Test scenarios: [doc/testovi/avansi.md](../testovi/avansi.md).

## Open, for the sandbox and PURS (PURS-QUESTIONS.md 24–28)

- 24: payments on a closing АР and on a ПП fully paid by advance (`0`, or the full amount as
  `Other`); whether the PFR accepts a ПП whose payments are less than its total
- 25: is the buyer ID required on a closing АР that is not given to the buyer?
- 26: a second АР of a partial delivery references the АП (guide) or the previous АР (PURS help)?
- 27: cancelling a wrong АП in a chain: how does the chain continue after it?
- 28: do the advance and the final goods have to share a tax rate? (Our reading: no, the АР
  reverses each label.)
- An АП2 whose ЕСИР време is before the PFR time of the АП1 it references (АП1 was itself
  issued late): does the PFR accept it? If not, the earliest date allowed becomes the tail's
  PFR date (H-01d). Checked on the sandbox.
- Is "Плаћено авансом" printed by the ESIR (our assumption) or added by the PFR's journal?
  Checked on the sandbox.

## Alternatives considered

- **No chain record; follow references in the journal** (B): no new table, but "already
  linked" becomes a search, the `closing` state has nowhere to live (unsafe across a crash
  between АР and ПП), and finding a chain by buyer scans every receipt.
- **Advances in ESIR Plus:** rejected; the chain decides references and receipts sent to the
  PFR, which ADR-0020 keeps in the certified core.
- **A ПП that only references the АП, without an АР:** taxes the advance twice; not allowed.
- **On partial delivery, refund the whole advance and issue a new АП for the rest:** the new АП
  would record money not received that day, and the guide allows several АР on one advance.
- **The cashier types the advance items (`10: Аванс (Ђ)`):** possible under the guide, but the
  split per label is error-prone; the core does it from the article list.

## Amendment 2026-12-27: ЕСИР време only on an АП (decided 2026-12-22, audit N-I)

- The ESIR sends `dateAndTimeOfIssue` ("ЕСИР време") only on an Аванс Продаја, and only when
  the money was received earlier than the receipt is issued. On every other kind it is left
  out (АР, ПП, ПР). Why: the PURS help says "may", the manual-testing guide says it must be off outside
  the АП; we follow the stricter one.

- **Printer (decision 7, 2026-12-23):** the paper-out, not-printed and copy flow of ADR-0020
  is the same for an Avans and a Refundacija avansa. Closing an advance issues the АР and the
  ПП in one command, so the dialog names both. `Kartica avansa` is not fiscal and may be
  printed again freely. The first row of the Avansi list carries the chip `Poslednji avans`
  while the search is empty.
