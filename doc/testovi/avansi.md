# Testovi: advances (Avans)

Scenarios for ADR-0029. Conventions in [README.md](README.md). Unless a scenario says
otherwise: one till, a cashier allowed to issue advances, payments in cash, the article
"Sto" at 1.000,00 Ђ. An advance is named by its first АП's PFR number (`Avans …-20`, ADR-0029,
2026-12-14); there is no own number. Every advance document starts on Prodaja from `Vrsta
računa`: **Avans** (new), **Doplata avansa**, **Račun po avansu** (the Avansi menu and Dokumenti
open the same screens).

## A. Issuing and the chain

### A-01 One advance, final receipt with a remainder

- **Steps:** cashier puts "Sto 1.000" in the cart, `Vrsta računa` → **Avans**, types 700, pays
  cash. Later: `Vrsta računa` → **Račun po avansu** → picks `Avans …-20`, pays the rest in cash.
- **Receipts:**

  | # | Kind | ref | Items | Payment |
  |---|---|---|---|---|
  | 1 | АП `…-20` | – | `10: Аванс (Ђ)` 1 × 700,00 | Cash 700 |
  | 2 | АР `…-31` | `…-20` | `10: Аванс (Ђ)` 1 × 700,00 | provisional (PURS 24) |
  | 3 | ПП `…-32` | `…-31` | Sto 1 × 1.000,00 Ђ | Cash 300 |

- **Printed:** АП with "Sto 1.000,00" in the advert field. АР not printed. ПП below the end
  line: `Плаћено авансом 700,00 · ПДВ на аванс 116,67 · За уплату 300,00 · Последњи аванс:
  …-20, <date>`.
- **After:** chain `closed`; payment screen showed `Avans …-20 −700,00` locked, `Preostalo
  300,00`.

### A-02 Three advances in a chain (200 + 200 + 300), final pays 300

- **Steps:** АП1 200 (new chain); then twice `Vrsta računa` → **Doplata avansa** → `Avans …-20`,
  200, then 300. Final receipt pays 300.
- **Receipts:** АП1 `…-20` (no ref) · АП2 `…-34` ref `…-20` · АП3 `…-51` ref `…-34` ·
  АР `…-58` ref `…-51`, `10: Аванс (Ђ)` 700 · ПП `…-63` ref `…-58`, Sto 1.000, Cash 300.
- **Screen after each АП:** `Uplaćeno 200 · Ostaje 800`, then `400 · 600`, then `700 · 300`,
  with the list of АП and their dates.
- **Printed on the ПП:** `Последњи аванс: …-51` (АП3, not the АР).

### A-03 The advance covers the whole price

- Advance 1.000, final receipt: АР 1.000 ref АП, ПП 1.000 ref АР.
- **ПП payment:** provisional `[{ amount: 0, Cash }]` (PURS 24); the test asserts it comes from
  the one place in the core that decides it.
- Payment screen: `Preostalo 0,00`, ŠTAMPAJ RAČUN enabled without any payment typed.

### A-04 Advance without articles

- Cart empty, **Avans**, amount 500, label picked by the cashier: default Ђ; test also with Е.
- АП: one item `10: Аванс (Ђ)` 500 (or `11: Аванс (Е)` 500). No advert lines. The chain has no
  article list.

### A-05 Amount larger than the articles

- Cart "Sto 1.000", advance 1.200: warning "Uplata je veća od preostalog za 200,00"; on
  **Štampaj avans** the cashier is asked: `Uplati 1.000,00` (default) or `Ipak uplati 1.200,00`.
  The cashier decides; no manager step, and the core never refuses the amount (user's
  decision, 2026-12-06). Closing it is E-05. The same check on a later payment: A-11.

### A-06 Split over three tax rates

- Cart: Orman 600 Ђ, Knjiga 300 Е, Usluga 100 Г (shares 60 / 30 / 10 %).
- АП1 500:

  | Item | Amount | VAT |
  |---|---|---|
  | `10: Аванс (Ђ)` | 300,00 | 50,00 |
  | `11: Аванс (Е)` | 150,00 | 13,64 |
  | `12: Аванс (Г)` | 50,00 | 0,00 |

- АП2 200 ref АП1: Ђ 120,00 (VAT 20,00), Е 60,00 (VAT 5,45), Г 20,00.
- **Chain available:** Ђ 420 · Е 210 · Г 70 = 700.
- Final, all three articles: АР ref АП2 with three items Ђ 420, Е 210, Г 70; ПП ref АР with the
  three articles, Cash 300. Printed `ПДВ на аванс 89,09` (70,00 + 19,09).

### A-07 Rounding of the split

- Cart: three articles of 100,00, one per label Ђ, Е, Г. Advance 100,00.
- Shares are equal; 33,33 × 3 = 99,99. The remaining 0,01 goes to the label with the largest
  share, a tie goes in the order Ђ, Е, Г, А: **Ђ 33,34 · Е 33,33 · Г 33,33**. Sum = 100,00.

### A-08 The cashier never types advance items

- In Avans mode the catalog search does not offer `10–13` items, and the ESIR core refuses an
  АП whose items were sent by the UI instead of built by the core.

### A-09 Two advances are closed by one АР, not one АР per АП

- АП1 300 `…-20` (no ref) · АП2 400 `…-34` ref `…-20`. Final receipt Sto 1.000, pays 300.
- **Receipts:** exactly one АР `…-40` ref `…-34` (the last АП), `10: Аванс (Ђ)` 700 ·
  ПП `…-41` ref `…-40`, Sto 1.000, Cash 300.
- The test fails if the core sends an АР per АП, or an АР that references `…-20`.
  (Rule: tehničko uputstvo v1.17 §9.1, "Рачун Аванс-Рефундација као референтни број има број
  последњег рачуна Аванс-продаја".)
- Exact requests, responses and printed receipts: [avansi/slucaj-2/](avansi/slucaj-2/README.md).

### A-10 One АП item per tax label, however many articles

- Cart: 20 articles, all Ђ, total 5.000. Advance 1.000.
- АП: **one** item `10: Аванс (Ђ)` 1 × 1.000,00. The 20 articles are only in the advert part
  and on the chain.
- Cart with Ђ and Е articles: two items, `10: Аванс (Ђ)` and `11: Аванс (Е)`, never two items
  with the same label.
- Quantity is always 1, `unitPrice` = `totalAmount` = the gross amount for that label (guide
  v1.17 §9.1).
- Label А (seller not in VAT) is never mixed with Ђ, Е, Г on one АП: a seller outside VAT has
  only `13: Аванс (А)`.

### A-11 One more payment on an open advance, with an article added (withdrawn)

> **Withdrawn** (user's decision, 2026-12-07): articles are not added to an open advance.
> More money goes through Nova uplata; other goods are settled at pickup on the chain's **Račun**
> (ADR-0029). Kept for history; not run.

Full case with requests, responses and prints: [avansi/slucaj-9/](avansi/slucaj-9/README.md).

- АП1 700 cash for Sto 600 Ђ + Stolice 400 Е (Ђ 420 + Е 280). Five days later the buyer adds
  Ormar 1.500 Ђ and pays 1.000 by card: menu **Avansi** → the chain → **Dodaj artikle**
  (or **+ NOVI AVANS**, **Veži za** `K1-1`), Ormar added, 1.000, **Platna kartica**
  (UI: [P-22](prodaja/p-22-artikli-na-postojeci-avans.md)).
- АП2 ref АП1, split by the **new** list 2.500 (Ђ 2.100 / Е 400): Ђ 840 + Е 160. АР 1.700
  (Ђ 1.260 + Е 440) ref АП2; ПП 2.500 ref АР, Card 800.
- **What is left:** the dialog shows `Artikli 2.500,00 · uplaćeno 700,00 · preostalo 1.800,00`.
  Typing 2.000 shows the yellow warning; **Štampaj avans** asks `Uplati 1.800,00` (default)
  or `Ipak uplati 2.000,00`. Confirmed, the АП is 2.000 (Ђ 1.680 + Е 320), printed with
  `Више уплаћено: 200,00`, and the excess goes back at delivery (E-05).

### A-12 An article removed from the list: nothing is sent (withdrawn)

> **Withdrawn** (user's decision, 2026-12-15): articles are not removed from an open advance.
> A buyer who no longer wants an article settles it at pickup in Račun, or gets money back with
> Refundacija avansa (ADR-0029). Kept for history; not run.

- Chain `Avans …-20`: Sto 600 Ђ + 4 Stolice 400 Е, АП 700 cash (Ђ 420 + Е 280). The buyer drops
  the table: **Ukloni** on Sto → **Ukloni Sto**.
- **Nothing goes to the PFR**: no row in `pfr_requests`, nothing printed. The chain's list is
  Stolice 400; received 700 by label unchanged (Ђ 420, Е 280); `Više uplaćeno 300,00`.
- At pickup: **Vrati višak 300,00** first (АР povraćaj ref the tail, Cash 300 + КР), then
  АР zatvaranje 400 and ПП Stolice 400 Е, as E-05. The closing АР holds what the chain received
  per label minus the refund, never the removed article's label recomputed from the list.
- The removed article cannot be removed twice; Stolice, now the last article waiting, cannot
  be removed at all (UI: [P-23](prodaja/p-23-ukloni-artikal-sa-avansa.md)).

## B. Linking: never twice, never wrong

### B-01 A middle receipt finds the whole chain

- Chain АП1 `…-20`, АП2 `…-34`. The cashier scans the QR code of **АП1** and issues a new
  advance 100.
- The new АП references **`…-34`** (the tail), not `…-20`.
- The screen says `Skeniran je АП1 …-20 … To nije poslednji račun u avansu. Sledeći račun
  poziva se na poslednji: АП2 …-34`; АП1 is marked `SKENIRAN`, АП2 `POSLEDNJI`, and the
  dashed line below reads `Sledeći račun poziva se na АП2 …-34`. Nothing on the screen lets
  the cashier pick another receipt to link to.

### B-02 A closed chain cannot be used

- Chain closed by A-01. Scanning or typing `…-20`, `…-31` or `…-32`: the chain is shown
  as **Zatvoren**; new advance, final receipt and refund are disabled.
- Through `esir-api`: `ADVANCE_CHAIN_CLOSED`, nothing sent to the PFR.

### B-03 A ПП that references an АП is refused

- `receipt.issue` of a ПП with `referentDocumentNumber` = an АП's number (no chain attached):
  `ADVANCE_NEEDS_REFUND`, nothing sent.

### B-04 Search

- Each finds `Avans …-20`: the PFR number of any of its receipts (typed or scanned), the
  buyer's name, phone or buyer ID; and the list of open chains (newest first). No own advance
  number exists to search by.

### B-05 From any receipt to the previous and the next one

- Chain of [case 6](avansi/slucaj-6/README.md) (`ПП …-63 → АР …-62 → АР …-60 → АП2 …-34 →
  АП1 …-20`, КР `…-61` → АР `…-60`). In Dokumenti, АР `…-60` shows `Poziva se na prethodni u
  avansu: АП2 …-34`, `Na njega se poziva: АР …-62` and `Kopija: КР …-61`; each opens that
  receipt. Every receipt of the chain shows `Ceo avans …-20`, which opens the chain
  view with all of them in order, each ПП under the АР it references.
- From the chain view, every receipt opens in Dokumenti.

### B-06 A scanned receipt that is not an advance

- Scanning an ordinary ПП (`…-18440`) in the Avansi search: `Račun …-18440 nije deo avansa`, with
  what it is (ПП, date, amount); no chain is shown.

## C. Partial delivery

### C-01 Table now, chairs in ten days

- Advance АП 700 for Sto 500 + Stolice 500.
- **Day 1, table:** **Račun** (from the chain) puts both articles on the receipt; the cashier deletes
  Stolice, and the question keeps 200 on the chain (P-24).

  | # | Kind | ref | Items | Payment |
  |---|---|---|---|---|
  | 1 | АР1 `…-41` | АП `…-20` | `10: Аванс (Ђ)` 500 | provisional |
  | 2 | ПП1 `…-42` | `…-41` | Sto 500 | provisional 0 |

  Chain: received 700, used 500, **available 200**, state `open`, Stolice still on its list.
- **Day 10, chairs:**

  | # | Kind | ref | Items | Payment |
  |---|---|---|---|---|
  | 3 | АР2 `…-77` | `…-41` (provisional, PURS 26) | `10: Аванс (Ђ)` 200 | provisional |
  | 4 | ПП2 `…-78` | `…-77` | Stolice 500 | Cash 300 |

  Chain `closed` automatically (available 0).
- **SUF total:** +700 − 500 + 500 − 200 + 500 = 1.000.

### C-02 Partial delivery over three rates

- Chain from A-06 (available Ђ 420 · Е 210 · Г 70). Only Knjiga (300 Е) is taken.
- АР1: `11: Аванс (Е)` 210 + `10: Аванс (Ђ)` 90 (the goods' label first, then Ђ, Е, Г, А).
  ПП1: Knjiga 300, payment 0. Available after: **Ђ 330 · Г 70**.
- Later Orman + Usluga (700): АР2 Ђ 330 + Г 70; ПП2 700, Cash 300.

### C-03 New money between two deliveries

- After C-01 day 1 (available 200), the customer brings 100: АП ref **АР1 `…-41`** (the tail,
  PURS help case 3). Available 300. Day 10: АР2 300, ПП2 500, Cash 200.

### C-04 One of two chairs: the quantity lowered

ADR-0029 "Items of Račun po avansu are locked" (2026-12-15); the dialog in
[prodaja/p-24-isporuka-robe.md](prodaja/p-24-isporuka-robe.md).

- **Given:** chain `…-150400` (canvas): Stolica 2 kom × 500 Ђ, АП `…-150400` 700 cash.
- **Steps:** Avansi → the advance → **RAČUN** → Prodaja `Račun po avansu`, `Stolica 2 kom`;
  tap it → `Količina na računu` 1 → **POTVRDI** → **Naplati** → `Na avansu ostaje 200,00` →
  **Ostavi** → **ŠTAMPAJ RAČUN**.
- **Sent:**

  | # | Kind | ref | Items | Payment |
  |---|---|---|---|---|
  | 1 | АР `…-150480` | АП `…-150400` | `10: Аванс (Ђ)` 500 | provisional |
  | 2 | ПП `…-150481` | `…-150480` | Stolica 1 × 500 | 0 |

- **After:** available 200, the advance open; Avansi shows `Stolica 2 kom × 500,00` with
  `Isporučeno: 1`. The advance's own article list does not change (its articles are only
  information, guide §9.1.1).
- **Refused:** quantity 3 (`Najviše 2 kom`), 0 (`Količina mora biti veća od 0`); price and
  discount locked.
- The other 200: the second chair later (as C-01 day 10), or back to the buyer (E-07).

## D. Rates and prices

### D-01 Advance at Ђ, goods at Е

- Advance 800 Ђ for an article; the customer finally takes another article, 1.000 Е.
- АР `10: Аванс (Ђ)` 800; ПП 1.000 Е, Cash 200.
- VAT on SUF: +133,33 (АП) − 133,33 (АР) + 90,91 (ПП) = 90,91 = VAT on 1.000 Е.

### D-02 Price stored on the chain

- Advance taken when Sto cost 1.000. Today's catalog price 1.100.
- **Račun** puts Sto in the cart at **1.000**. The price is locked on Račun po avansu, for
  every cashier (ADR-0029 "Items of Račun po avansu are locked").

### D-03 Customer changes the goods

- Chain list: Sto 1.000, paid 700. At pickup the customer wants Sto lux 1.200 instead.
- On Račun po avansu, Sto lux is refused: `Na računu po avansu su samo artikli iz avansa.
  Ostalo se prodaje posebnim računom.` (ADR-0029 "Only the chain's articles").
- The way: **Refundacija avansa** 700 (E-01), then an ordinary Račun for Sto lux 1.200. Or the
  advance stays open for something else on its list.

## E. Money back

### E-01 Delivery late, the customer wants the money back (cancelled order)

- Seller **not in VAT**. Advance АП 700 `13: Аванс (А)` for Sto 1.000, to be delivered by 20 May;
  late, the customer cancels.
- **Steps:** Vrsta računa → **Refundacija avansa** → `Nađi avans` → the advance (or menu Avansi → the
  advance → the red trash `Refundacija avansa` in the `Uplaćeno:` row under the header) → Prodaja `Refundacija avansa · …`,
  Isplata opens first (`◂ STAVKE` shows the articles, read-only): `Gotovina do 700,00`, prefilled 700 (only the type paid),
  `Avans se zatvara`; Kupac card: buyer ID `20:<ID card>` (required) → **IZDAJ REFUNDACIJU**.
  The same screens as Refundacija računa ([refundacija/](refundacija/README.md)), with `Avans`
  where it says `Račun`; tapping an article opens nothing.
- **Receipts:**

  | # | Kind | ref | buyerId | Items | Payment |
  |---|---|---|---|---|---|
  | 1 | АР `…-90` | АП `…-20` | `20:<ID card>` | `13: Аванс (А)` 700 | Cash 700 |
  | 2 | КР | `…-90` | same | same | same |

- **Printed:** the АР for the customer (a real refund), then the КР with a signature line,
  kept by the cashier. The drawer opens.
- **After:** chain `closed`, no ПП, stock unchanged.
- **Presek that day:** `Vraćeni avansi 700,00`, cash −700,00, open advances −1 chain / −700,00.
- Same with an advance at Ђ: item `10: Аванс (Ђ)` 700, VAT −116,67.
- After a delivery the refund is allowed too, for what is left: E-07.

### E-01a Everything back from an advance with several payments

- Chain `Avans …-20`: АП1 `…-20` 500 by card (20.11.), АП2 `…-34` 500 in cash (28.11., ref АП1). No
  delivery. The customer cancels.
- **Steps:** Vrsta računa → **Refundacija avansa** → `Nađi avans` → the advance (or menu Avansi → the
  advance → the red trash `Refundacija avansa` in the `Uplaćeno:` row under the header) → Prodaja `Refundacija avansa · …`,
  Isplata opens first (`◂ STAVKE` shows the articles, read-only): `Kartica do 500,00` and `Gotovina do 500,00`, both prefilled
  (1.000 in all), `Avans se zatvara`; the cashier picks no receipt. Buyer's document: blank
  (…-20 has none), required: type from the dropdown, then the number → **IZDAJ REFUNDACIJU**.
- **Receipts:**

  | # | Kind | ref | buyerId | Items | Payment |
  |---|---|---|---|---|---|
  | 1 | АР `…-60` | АП2 `…-34` (the last АП) | `20:<ID card>` | `10: Аванс (Ђ)` 1.000 | Card 500 + Cash 500 |
  | 2 | КР | `…-60` | same | same | same |

- **Never** one АР per АП, never an АР referencing АП1: one АР for the sum, referencing the last
  АП, as in closing (case 2).
- The card part goes back on the terminal; the cash part from the drawer, with the КР signed.
- **After:** chain `closed`, both payments gone back.

### E-02 Refund without the buyer ID in cash

- As E-01 with the ID empty: `BUYER_ID_REQUIRED`, nothing sent. When the АП was paid by card,
  the money goes back to the card: allowed without ID (ADR-0025, PURS 21), no КР.

### E-03 Cashier without the refund permission

- As E-01 by a cashier without refunds: a manager PIN is asked; with it the АР is issued and
  the audit log keeps both cashiers; without it nothing is sent.

### E-04 Part of the money back, the rest stays

> Replaces "One payment back (trash icon)" (user, 2026-12-15): the trash on one payment is gone;
> any amount up to what is available may go back (ADR-0029 "Refundacija avansa").

- Chain `Avans …-20`: АП1 `…-20` 500 by card (20.11.), АП2 `…-34` 500 in cash (28.11., ref АП1), no
  delivery. The customer wants 500 back on the card.
- **Steps:** Vrsta računa → **Refundacija avansa** → `Nađi avans` → the advance (or menu Avansi → the
  advance → the red trash `Refundacija avansa` in the `Uplaćeno:` row under the header) → Prodaja `Refundacija avansa · …`,
  Isplata opens first (`◂ STAVKE` shows the articles, read-only): the cashier sets `Kartica` 500 and `Gotovina` 0 → total 500,
  `Avans ostaje otvoren sa 500,00` → buyer's document (required, even for a card) → **IZDAJ
  REFUNDACIJU**.
- **Receipt:** АР `…-60` ref **АП2 `…-34`** (the last АП), `10: Аванс (Ђ)` 500, payment Card 500,
  `buyerId` as typed, no КР. The cashier refunds the card on the terminal.
- **After:** chain open, received 1.000, back 500, available 500. The next АП and the closing АР
  reference АП2 as before.
- **Limits:** `Kartica` above 500 or a total above what is available is refused with the
  Isplata message; a type not paid is not offered. The core refuses the same.
- **Wire:** a payment made by wire goes back by wire; no bank account is asked (ADR-0029).
- **Document:** prefilled from the chain's buyer ID when it has one, blank otherwise; never
  sent without it (ADR-0029).
- **Two labels:** a chain of Ђ 420 + Е 280 with 350 going back: Ђ 210 + Е 140, the same
  proportion (my assumption; sandbox 39).
- **Not offered** on a closed chain or with nothing available.

### E-05 Advance larger than the goods at the end

- Advance 700; the customer finally takes a cheaper table, 500.
- Order of receipts:

  | # | Kind | ref | Items | Payment | To the customer |
  |---|---|---|---|---|---|
  | 1 | АР povraćaj `…-60` | АП `…-20` | `10: Аванс (Ђ)` 200 | Cash 200 (+ КР) | yes |
  | 2 | АР closing `…-61` | `…-60` | `10: Аванс (Ђ)` 500 | provisional | no |
  | 3 | ПП `…-62` | `…-61` | Sto 500 | provisional 0 | yes |

- The cashier sees one action, "Vrati višak 200,00", then ŠTAMPAJ RAČUN.

### E-06 Back only to the payment type the customer paid with

- АП 700 paid by **card**; the order is cancelled. Isplata of Refundacija avansa offers only
  `Kartica do 700,00`: no cash row, as in Refundacija računa.
- АР povraćaj `payment [{ 700, Card }]`, no КР; the result screen says
  `Vrati na terminalu: Kartica 700,00`.
- `advance.refund { firstPaymentType: Cash }` on this chain → `REFUND_PAYMENT_TYPE_NOT_PAID`,
  nothing sent. The same for a type the chain received but has nothing left in.
- The customer has no card (ADR-0030, the exception):
  - in every setting that allows it, the warning `Novac se vraća kako je naplaćen: Kartica
    700,00.` comes first; Enter or Esc = `Odustani`, nothing changes.
  - setting **Uz PIN za izuzetke** (default): `Drugi način plaćanja…` → warning → `Ipak vrati
    drugim načinom` → reason `Kupac nema
    karticu` → the manager's exception PIN → Gotovina 700 → buyer ID → АР Cash 700 + КР.
    Audit log: card → cash, 700, reason, cashier, manager. Presek: `Povraćaj drugim načinom:
    1 · 700,00`.
  - the cashier's 4-digit login PIN typed instead: refused (`MANAGER_PIN_INVALID`); three
    wrong tries close the dialog, all logged, nothing sent.
  - setting **Bez PIN-a**: the same, warning included, without the PIN; the log says
    "bez PIN-a".
  - setting **Zabranjeno**: no button; the screen says `Povraćaj je moguć samo na karticu
    kojom je plaćeno.`, nothing sent, the chain stays `open` with 700 available.
- Two types on the chain (Kartica 500 + Gotovina 500): both rows, each up to what was paid in
  it and not yet used or returned; the cashier types the split (E-04).
- The same rule for an ordinary ПР (ADR-0025): a receipt paid by card is refunded only to
  the card.

### E-07 The rest back after a partial delivery

- Chain `…-150400` (canvas): Stolica 2 kom × 500 Ђ, АП 700 cash (09.12.); one chair delivered:
  АР `…-150480` 500 + ПП `…-150481` 500 (12.12.); available 200. The buyer will not take the
  second chair and wants the 200 back.
- **Steps:** Vrsta računa → **Refundacija avansa** → `Nađi avans` → the advance (or menu Avansi → the
  advance → the red trash `Refundacija avansa` in the `Uplaćeno:` row under the header) → Prodaja `Refundacija avansa · …`,
  Isplata opens first (`◂ STAVKE` shows `Stolica 2 kom × 500,00` read-only with `Isporučeno: 1`
  under it); Isplata `Gotovina do 200,00`, prefilled 200, `Avans se zatvara`;
  buyer's document required → **IZDAJ REFUNDACIJU**.
- **Receipt:** АР povraćaj 200 ref the АП `…-150400` (not the delivery АР), `10: Аванс (Ђ)` 200,
  Cash 200, `buyerId` as typed, plus a КР signed by the buyer.
- **After:** chain closed, available 0; the second chair leaves the chain.
- Sandbox 38: is the АР povraćaj referencing the АП accepted after a delivery АР?
- Typing 100 instead: `Avans ostaje otvoren sa 100,00`; the chair still waits.

## F. Failures and recovery

### F-01 Power cut after the АР, before the ПП

- Closing of A-01; the till loses power after the АР `…-31` is signed and stored.
- After restart: chain `closing`, problem "Avans …-20: račun nije završen". **Nastavi** sends
  **only the ПП**, ref `…-31`. The journal has exactly one АР and one ПП.

### F-02 Timeout on the АР request

- The АР request times out. On **Nastavi** the core asks the PFR for that `RequestId`:
  - found → stores it, continues with the ПП
  - not found → sends the АР again with a new `RequestId`
- Never two АР for one closing.

### F-03 The ПП cannot be issued after the АР

- The PFR refuses the ПП (400), or the customer leaves after the АР.
- The cart and payments are locked; **Nastavi** re-sends the same ПП only.
- Manager **Poništi zatvaranje**: АП with `buyerId 10:<own PIB>`, ref the АР, the АР's items.
  Chain back to `open`, available 700 again, no money moves, an audit log entry.
- Cashier without manager rights: the action is not offered.
- Offered only when the ПП's last row is `failed`, `not_sent` or `not_found` (F-05, F-06).

The general rules of the request row, for every document: [slanje.md](slanje.md).

### F-04 No PFR before the АР

- Closing of A-01; the default V-PFR does not answer `/attention`.
  - The L-PFR is set up: `ПФР nije dostupan. Zatvori na L-PFR?` → **Da**: the АР and the ПП
    both go to the L-PFR. The V-PFR comes back between them: the ПП still goes to the L-PFR.
  - Only the V-PFR: `Nema veze sa ПФР-om. Avans nije zatvoren.` No row in `pfr_requests`,
    the chain stays `open`, available 700, the cart unchanged.

### F-05 The ПП is not sent (no connection), after the АР

- The АР `…-31` is signed; the connection to the PFR is refused for the ПП.
- The ПП row is `not_sent`; chain `closing`, problem "Avans …-20: račun nije završen".
- The connection comes back: the core sends the ПП at once, in a new row with a new
  `RequestId`, ref `…-31`. One АР, one ПП.
- Before that, the manager may **Poništi zatvaranje** (the ПП certainly does not exist).

### F-06 The ПП is sent, the answer does not come

- The АР `…-31` is signed; the PFR signs the ПП but the response is dropped (test proxy).
- The ПП row stays `pending`; **Poništi zatvaranje** is grey with `Čeka se odgovor ПФР-a za
  račun.`
- The core checks the `RequestId` (5 s, 15 s, 1 min, then every minute):
  - found → the ПП is stored with the PFR's number, printed once, chain `closed`; the PFR has
    exactly one ПП
  - not found → `not_found`, **Nastavi** sends the ПП again in a new row; **Poništi
    zatvaranje** is offered
- The till is restarted while `pending`: the same check runs at start; nothing is sent first.

## G. Buyer

### G-01 Company buyer from the first АП

- АП1 with `10:<buyer PIB>`. Every later АП, the АР and the ПП carry the same `buyerId`; the
  field is locked on the screen. (SUF passes them to SEF, Law čl. 10а.)

### G-02 Company PIB given only at pickup

- АП without a buyer ID; at closing the cashier enters `10:<PIB>`: warning "Raniji avansi nisu
  imali PIB"; the АР and the ПП carry the PIB; the earlier АП are unchanged.

### G-03 Person without an ID on the chain

- Closing of a chain without a buyer ID: the payment screen asks for the buyer's document for
  the АР (provisional, PURS 25). The ID is not sent on the ПП.

## H. Dates and special cases

### H-01 Wire payment received the day before

- Money arrived by wire on 3 Dec; АП issued on 4 Dec with `dateAndTimeOfIssue` 3 Dec, payment
  WireTransfer. Printed `Uplaćeno dana: 03.12.2026`.
- Payment date today: no `dateAndTimeOfIssue`, nothing printed.

### H-01a Payment date: when the till warns

Where the warnings show (user's decision, 2026-12-08): the date is picked in the form
`Podaci avansa` (ADR-0029), and the form shows no message about it. The calendar still greys out
the days that are not allowed; the yellow and red messages below, in H-01a to H-01d, come at
`Štampaj avans`. Where these tests say "the dialog shows", read "`Štampaj avans` shows".

Today Monday 07.12.2026, payment Prenos na račun:

| Payment date | Warning | `Štampaj avans` |
|---|---|---|
| 07.12. (today) | none | issues |
| Sun 06.12., Sat 05.12. | none: between the previous working day and today | issues |
| Fri 04.12. (previous working day) | none: on time | issues |
| Thu 03.12. | yellow "Uplata od 03.12.2026 je trebalo da se evidentira najkasnije 04.12.2026 (sledeći radni dan). Rok je prošao; …" | asks "Rok za avans je prošao": `Odustani` (default, Enter) or `Ipak izdaj sa ovim datumom` |
| 07.11. (30 days back) | the same warning | the same confirmation |
| 06.11. (31 days back) | red "Datum uplate može biti najviše 30 dana unazad, od 07.11.2026." | off |
| 08.12. (tomorrow) | red "Datum uplate ne može biti u budućnosti." | off |

- Tuesday after a normal Monday: Monday has no warning, the Friday before has one.
- Tuesday after a holiday Monday: Monday and Friday have none, Thursday has one.
- `Odustani` in the confirmation goes back to the dialog with everything kept; nothing is sent.
- After `Ipak izdaj`: the audit log has the payment date, the deadline (04.12.) and the
  cashier; the presek shows `Avansi posle roka: 1 · 300,00`.
- No manager, no PIN in any of these.
- Out of range sent to the core directly (06.11., 08.12.): `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE`,
  nothing goes to the PFR.
- Cash, card, instant and the rest: the same date field and the same checks as a wire (user's
  decision, 2026-12-07); an earlier day sends `dateAndTimeOfIssue` the same way.
- Across the year: wire on Thu 31.12.2026, АП on Mon 04.01.2027 with 31.12.2026: no warning
  (1–3 Jan are holidays and Sunday). Exact requests, SUF and till checks:
  [slucaj-8](avansi/slucaj-8/README.md).

### H-01b Payment date: what is sent

The test enters the date in the dialog, issues the АП and checks the request the ESIR core
sends to the PFR, the PFR response and the print (how the print is checked without paper:
[stampa.md](stampa.md)). The АП is issued on Mon 07.12.2026 at
10:15:00 (local time, Europe/Belgrade).

| Entered | Payment | `dateAndTimeOfIssue` sent | Printed | Audit log |
|---|---|---|---|---|
| nothing touched (today) | Prenos na račun | none | no `ЕСИР време`, no `Uplaćeno dana` | – |
| 04.12.2026 (previous working day) from the calendar | Prenos na račun | `2026-12-04T10:15:00` | `ЕСИР време: 04.12.2026 10:15:00`, `Uplaćeno dana: 04.12.2026` | – |
| 05.12.2026 from the calendar | Prenos na račun | `2026-12-05T10:15:00` | the same with 05.12.2026 | – |
| 03.12.2026, warning confirmed | Prenos na račun | `2026-12-03T10:15:00` | the same with 03.12.2026 | Avansi posle roka: payment 03.12., deadline 04.12., cashier |
| 03.12.2026, then `Danas` | Prenos na račun | none | none | – |
| 03.12.2026, then Kartica picked | Kartica | none | none | – |
| 04.12.2026 typed as `4.12.2026` | Prenos na račun | `2026-12-04T10:15:00` | 04.12.2026 | – |

- The date sent is the one shown in the dialog, with the time of issue; never the time the
  dialog was opened, never UTC. At 00:30 on 07.12. local time (23:30 UTC on 06.12.), today is
  07.12.
- The date sent is always earlier than the response's `sdcDateTime` (ПФР време) and on another
  day; the test compares the two.
- The АР and the ПП of the chain never carry `dateAndTimeOfIssue`; their
  `referentDocumentDT` is the АП's `sdcDateTime`, not its payment date (case 8).
- `Odustani` in the warning: no request at all; the dialog keeps the amount and the date.
- The dialog was opened at 23:59 on 06.12. with today (06.12.) and issued at 00:01 on 07.12.:
  the core checks the date again when it sends. 06.12. is now the previous day, so
  `dateAndTimeOfIssue` = `2026-12-06T00:01:00`; the money arrived on the 6th.

### H-01c The payment date is never later than today

"Today" is the till's date, which the ESIR core keeps within 15 minutes of SUF time or stops
issuing receipts (ADR-0015).

On the screen (today 07.12.2026):

- The calendar has no day after 07.12.2026: 08.12. and later are greyed out and cannot be
  tapped; the next month has nothing to pick. The keyboard arrows stop at 07.12.
- `Danas` and the calendar (max today) never give a later day.
- PC calendar: Serbian month and day names; days before the earliest date and after today
  are grey and do nothing; ‹ stops at the earliest month, › at this month; a picked day closes
  it and the button shows `04.12.2026 ▾`; `Danas` sets it back to `Drugi datum ▾`.
- Typed or pasted `08.12.2026`, `31.12.2026`, `07.12.2027`: red
  "Datum uplate ne može biti u budućnosti.", `Štampaj avans` off, no preview line "Na računu".
- Back to a valid date: the red line goes away and `Štampaj avans` is on again.

In the core, with a request that skips the screen (`esir-api` `advance.issue` with `paidAt`):

| `paidAt` | Answer | To the PFR |
|---|---|---|
| `2026-12-08` (tomorrow) | `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE` | nothing |
| `2026-12-07T23:59:00` sent at 10:15 | `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE`: later than now | nothing |
| `2026-12-07` (today) | АП without `dateAndTimeOfIssue` | the АП |
| `2026-11-06` (31 days back) | `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE` | nothing |
| `paidAt` on a cash, card or instant payment | `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE` | nothing |

- The till's clock is set one day ahead: the core stops issuing on the clock check (ADR-0015);
  no АП dated "tomorrow" can be issued.

### H-01d The payment date is never before the previous receipt of the chain

A later АП references the chain's tail (ADR-0029); its payment date may not be earlier than the
tail's date: an АП's payment date (ЕСИР време, or its PFR date if it had none), an АР's PFR
date. The same day is allowed. Today Monday 07.12.2026, payment Prenos na račun.

**Chain …-20, tail АП2 …-34, cash, 28.11.2026** (earliest: 28.11., the 30 days would allow 07.11.):

| Payment date | The dialog shows | `Štampaj avans` |
|---|---|---|
| 28.11. (the same day as АП2) | yellow deadline warning (the deadline was 30.11.) | the confirmation, then issues |
| 27.11. (typed) | red "Datum uplate ne može biti pre 28.11.2026, dana uplate na АП2 …-34 (prethodni račun ovog avansa)." | off |
| 07.11. (within 30 days, before АП2) | the same red line | off |

- The calendar greys out every day before 28.11.; the range line under it says
  "najranije 28.11.2026 (АП2 …-34)" instead of the 30 days.

**Chain with АП1 …-40 issued Fri 04.12. with ЕСИР време 03.12.** (a wire from Thursday):

| Payment date | The dialog shows | `Štampaj avans` |
|---|---|---|
| Thu 03.12. (АП1's payment date, not its PFR date 04.12.) | yellow deadline warning | the confirmation, then issues |
| Wed 02.12. | red, the same text with 03.12.2026 and АП1 …-40 | off |
| Fri 04.12., Sat 05.12., Sun 06.12., today | no warning | issues |

**Other tails:**

- **Tail paid today** (АП2 in cash at 09:00 on 07.12.): only today can be picked; the
  calendar starts at 07.12.; 04.12. typed gives the red line.
- **Tail is an АР** (chain …-18400: АР2 …-18430, delivery on 04.12.; the last АП is from 01.11.):
  earliest 04.12.; 03.12. gives red "Datum uplate ne može biti pre 04.12.2026, datuma АР2
  …-18430 (prethodni račun ovog avansa)."
- **Tail older than 30 days** (the last АП paid 20.10.): the 30 days win, earliest 07.11.; the
  red line is the 30-day one.
- **First АП of a new chain:** only the 30 days apply.
- **Cash, card, instant:** always today, which is never before the tail.

**Two wires seen on the same Monday** (Thu 03.12. and Fri 04.12., new chain):

- Oldest first: АП1 with 03.12. (warning, confirmation), then АП2 with 04.12. (no warning):
  both issued.
- Newest first: АП1 with 04.12., then АП2 with 03.12. gives the red line; the earliest is
  04.12. (ADR-0029: older wires are issued first).

**Date first, chain later** (the cashier tries a date before the linked advance):

| Step | The dialog shows | `Štampaj avans` |
|---|---|---|
| 1. Chain …-20 (tail АП2 28.11.), Prenos na račun, date Thu 03.12. | yellow deadline warning | on (asks for the confirmation) |
| 2. `Povezan avans` → …-18400 (tail АР2 …-18430, 04.12.) | the date stays 03.12.; red "Datum uplate ne može biti pre 04.12.2026, datuma АР2 …-18430 (prethodni račun ovog avansa). Povezani avans je promenjen, a datum je ostao 03.12.2026; izaberi 04.12.2026 ili kasniji dan." | off; the calendar starts at 04.12. |
| 3. `Štampaj avans` reached anyway (Enter, or the tail changed while the dialog was open) | red panel "⛔ Avans nije izdat: datum uplate je pre povezanog avansa" · "Uplata od 03.12.2026 ne može da se veže za Avans …-18400: račun АР2 …-18430 je od 04.12.2026, a datumi u avansu moraju da idu redom. Ništa nije poslato PFR-u." · "Izaberi 04.12.2026 ili kasniji dan, ili poveži drugi avans." | nothing issued; `Promeni datum` (default) closes the panel |
| 4. Date 04.12. | blue "evidentira se danas, u roku" | issues, ref АР2 …-18430 |
| 5. Instead: `Povezan avans` → `Novi avans`, date 20.11. | only the 30 days apply: the yellow warning | on |

- The confirmation was open (step 1, `Rok za avans je prošao`) and the chain is changed: the
  confirmation closes; `Ipak izdaj` is never reached with the old answer.
- `Ipak izdaj sa ovim datumom` checks again: if the tail changed meanwhile to a later date, the
  red panel comes instead of the АП.
- The date is never moved by the till in any step; the test checks that `pDate` after step 2
  is still 03.12.
- **Chain first, date later:** chain …-20, then 27.11. typed: the red line without the
  "Povezani avans je promenjen" part; 28.11. clears it.

**In the core** (`esir-api` `advance.issue` with `paidAt`, skipping the screen), chain …-20:

| `paidAt` | Answer | To the PFR |
|---|---|---|
| `2026-11-27` | `ADVANCE_PAYMENT_DATE_BEFORE_CHAIN` | nothing |
| `2026-11-28` | АП with `dateAndTimeOfIssue` `2026-11-28T10:15:00`, ref АП2 …-34 | the АП |
| `2026-11-06` | `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE` (the 30 days are checked first) | nothing |

- The check uses the tail when the core sends, not when the dialog opened.
- The refusal carries the payment date, the earliest date and the tail's number; the screen
  builds the red panel from them.
- Design: `S11-Avans-Uplata-Lanac`, `M-Avans-Uplata-Lanac` (step 2), `S11-Avans-Uplata-Odbijen`
  (step 3).

**On the sandbox:** АП1 with ЕСИР време 03.12. issued 04.12., then АП2 referencing it with
ЕСИР време 03.12. (before АП1's PFR time). Write down whether the PFR accepts it. If it refuses,
the earliest date becomes the tail's PFR date and the second table changes (ADR-0029, Open).

### H-02 Cancelling a wrong АП (poništavanje)

ADR-0029 "Cancelling a wrong АП" (its own option), ADR-0025 "Poništavanje računa on Prodaja" (the same screen); it is
tested in [refundacija/rf-06-ponistavanje.md](refundacija/rf-06-ponistavanje.md).

- **Given:** `Avans …-20`: АП1 `…-20` 200, АП2 `…-34` 2.000 (should have been 200), no АР.
- **Steps:** `Vrsta računa` → **Poništavanje avansa** → `Nađi avans` → `…-34` (the picker closes) → **PONIŠTI AVANS**.
- **Sent:** АР `…-35`: `buyerId 10:<own PIB>`, ref АП2 `…-34`, item `10: Аванс (Ђ)` 2.000,
  the АП2's payment. Printed. No result dialog: Prodaja is empty, `Vrsta računa` = Račun.
- **After:** received 200 (АП1 only); АП2 shows `Poništen · АР …-35`; the advance is open.
  A new payment is the cashier's choice (`Doplata avansa`); it references whatever the core
  decides in its one place (provisional, PURS 27).
- **Only a clean АП:** in the picker АП1 is disabled with `Prvo poništi kasniju uplatu
  …-34.` while АП2 stands; any АП of a chain with an АР is disabled with `Avans ima račun
  …-41.`; through `esir-api`: `ADVANCE_NOT_TAIL` / `ADVANCE_HAS_DELIVERY`, nothing sent.
- **Backwards:** after АП2 is cancelled, АП1 is the tail and may be cancelled: АР `…-36`,
  `10:<own PIB>`, ref АП1 (provisional, SANDBOX 27). The advance has no money and shows
  `Poništen`, with no actions.
- **From a predračun:** the same advance made from predračun `…-21`: after АП2 only, the
  predračun stays `U avansu`; after АП1 too, it is `Otvoren` again (ADR-0032).
- **Company buyer:** the cancelled АП in Dokumenti offers **OBAVEŠTENJE KUPCU** (štampa,
  e-pošta); no dialog after PONIŠTI AVANS.
- **Not a refund:** a buyer who wants the money back gets Refundacija avansa (E-01), never
  poništavanje.

### H-03 Advance received before e-fiscalization

> **Later, not in the first version** (user, 2026-12-15; PLANNING 41). Kept for then; not run.

- Manager adds to the chain `XXXXXXXX-XXXXXXXX-17`, 25.03.2022, 20.000 Ђ. A new АП 10.000 then
  references it. Closing: АР 30.000 Ђ ref the new АП; ПП ref АР.
- A chain with only the old advance: АР 20.000 ref `XXXXXXXX-XXXXXXXX-17`, then ПП.
- Cashier: `NOT_ALLOWED`. Each use goes to the audit log.

### H-04 Poništavanje of the final ПП after an advance

ADR-0025 "A ПП after an advance may be cancelled"; SANDBOX 35.

- **Given:** A-01 done: АР `…-31`, ПП `…-32` (Sto 1.000, Cash 300, advance 700); chain `closed`.
- **Steps:** `Vrsta računa` → **Poništavanje računa** → `…-32`. The screen warns
  `Poništavanjem se raskida veza sa avansom …-20.` → **PONIŠTI RAČUN**.
- **Sent:** ПР `…-33`: `buyerId 10:<own PIB>`, ref `…-32`, Sto 1.000, payments Cash 300 + the
  `Iz avansa` part 700, as on the ПП. No new АР. Printed; no result dialog, Prodaja empty.
- **After:** the core gives the chain back what this delivery used: `open`, available 700,
  Sto waiting again; it is in the `Račun po avansu` picker. Nothing else happens: a new
  receipt is the cashier's choice.
- **If the cashier picks it again:** `Račun po avansu` → `…-20`: ПП `…-34` ref the same АР
  `…-31` (provisional, SANDBOX 35); if the PFR refuses the reference, the ПП goes without it
  and `Последњи аванс: …-20` is printed as usual. One place in the core decides it.

## I. Reports

### I-01 Presek on the day of the advance and the day of the delivery

- Day 1: АП 700 cash. Day 5: closing, Cash 300 (A-01).

  | | Day 1 | Day 5 |
  |---|---|---|
  | Prodaja robe | 0 | 1.000 |
  | plaćeno danas | 0 | 300 |
  | plaćeno ranije avansom | 0 | 700 |
  | Primljeni avansi | 700 | 0 |
  | Novac u kasi (gotovina) | 700 | 300 |
  | Turnover per label (as SUF), Ђ | +700 | +300 (−700 + 1.000) |
  | Otvoreni avansi | 1 · 700 | 0 |

- Day 5: the closing АР is not counted as a refund; the Artikli report shows Sto 1 only on
  day 5, and its total equals **Prodaja robe**.

### I-02 Cash refund in the presek

- E-01's day: `Vraćeni avansi 700`, cash −700, refunds count +1 (an АР povraćaj is a refund).

### I-03 Kartica avansa

- For C-01 after day 10: lists АП, АР1, ПП1, АР2, ПП2 with PFR numbers, dates, amounts per
  label and verification URLs; buyer; state Zatvoren; marked `OVO NIJE FISKALNI RAČUN`.
