# Case 9: one more payment on an open advance, with an article added (withdrawn)

> **Withdrawn** (user's decision, 2026-12-07): articles are not added to an open advance.
> More money goes through Nova uplata; other goods are settled at pickup on the chain's **Račun**
> (ADR-0029). Kept for history; not run.

## In short

```
Sto 600 Ђ + Stolice 4 × 100 Е = 1.000 · АП1 700 cash
later: + Ormar 1.500 Ђ (list 2.500) · АП2 1.000 card · split by the new list: Ђ 840 + Е 160
АП1 700 ──► АП2 1.000 ──► АР 1.700 (Ђ 1.260 + Е 440) ──► ПП 2.500 (card 800)
ref:  ПП …-41 → АР …-40 → АП2 …-34 → АП1 …-20
SUF 2.500,00 · VAT Ђ 350,00 + Е 36,36 · cash 700 + card 1.000 + card 800
UI: a payment over what is left (2.000 > 1.800) warns and asks; the cashier decides
```

Same conventions as [case 1](../slucaj-1/README.md); split over two labels as in
[case 3](../slucaj-3/README.md); scenario A-11 in [../../avansi.md](../../avansi.md), ADR-0029
("One more payment", "Payment larger than what is left").

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap1-zahtev.json](1-ap1-zahtev.json) | [1-ap1-odgovor.json](1-ap1-odgovor.json) | [1-ap1-stampa.txt](1-ap1-stampa.txt) | АП1 700 Cash, 05.12. | – |
| 2 | [2-ap2-zahtev.json](2-ap2-zahtev.json) | [2-ap2-odgovor.json](2-ap2-odgovor.json) | [2-ap2-stampa.txt](2-ap2-stampa.txt) | АП2 1.000 Card, 10.12., Ormar added | АП1 `…-20` |
| 3 | [3-ar-zahtev.json](3-ar-zahtev.json) | [3-ar-odgovor.json](3-ar-odgovor.json) | not printed | АР 1.700, 20.12. | АП2 `…-34` |
| 4 | [4-pp-zahtev.json](4-pp-zahtev.json) | [4-pp-odgovor.json](4-pp-odgovor.json) | [4-pp-stampa.txt](4-pp-stampa.txt) | ПП 2.500, right after the АР | АР `…-40` |

Variant, the cashier confirms a payment over what is left (2.000 instead of 1.000):
[v-preko-2-ap2-zahtev.json](v-preko-2-ap2-zahtev.json), printed
[v-preko-2-ap2-stampa.txt](v-preko-2-ap2-stampa.txt). Closing it is [case 5](../slucaj-5/README.md)
(АР povraćaj of the excess, КР, АР zatvaranje, ПП).

## 1. АП1: 700 for the table and the chairs

The same receipt as case 3, АП 1: no reference, `10: Аванс (Ђ)` 420 + `11: Аванс (Е)` 280
(the list is 60 % Ђ, 40 % Е), Cash 700. The chain `K1-1` is created with Sto and Stolice.

## 2. АП2: the buyer comes back, adds a wardrobe and pays 1.000

**On the till:** menu **Avansi** → find `K1-1` (number, QR of АП1, buyer name or phone) →
**Dodaj artikle** (or **+ NOVI AVANS** and **Veži za** `K1-1`). The cashier scans Ormar
(PLU 6001), types 1.000, **Naplati**, picks **Platna kartica**, and presses **Štampaj avans**
(UI test [P-22](../../prodaja/p-22-artikli-na-postojeci-avans.md)).

- The list is now 2.500: Ђ 2.100 (Sto 600 + Ormar 1.500), Е 400. The core splits the 1.000 by
  this list, not by the list of АП1: Ђ 840, Е 160 (84 % / 16 %).
- `referentDocumentNumber` / `referentDocumentDT` = АП1's `invoiceNumber` / `sdcDateTime`
  (the chain's tail).
- Items are only this payment, 1.000, never the running total 1.700.
- `paymentType 2` (Card). No `dateAndTimeOfIssue`: the money arrived today.
- Printed ([2-ap2-stampa.txt](2-ap2-stampa.txt)): the reference on the fiscal part; below the
  end line the new list with Ormar, both advances, `Уплаћено авансом 1.700,00 · Остаје за уплату
  800,00`.

## 3. АР: one АР for both advances

- One АР for 1.700, referencing the **last** АП (АП2 `…-34`).
- Items per label are the sum over the chain: Ђ 420 + 840 = **1.260**, Е 280 + 160 = **440**.
- Payment: what the chain received per type, Cash 700 + Card 1.000 (ADR-0030, provisional as in
  case 6). Not printed.

## 4. ПП: all three articles, the rest by card

- References the АР `…-40`. Items: Sto 600 Ђ, Stolice 4 × 100 Е, Ormar 1.500 Ђ = 2.500.
  Payment: only the remainder, Card 800.
- Printed: `Плаћено авансом 1.700,00 · ПДВ на аванс 250,00 · За уплату 800,00`, the last АП
  `…-34` and its date, both advances, the chain closed.

## What SUF sees

| Receipt | Turnover | VAT Ђ | VAT Е |
|---|---|---|---|
| АП1 | +700,00 | +70,00 | +25,45 |
| АП2 | +1.000,00 | +140,00 | +14,55 |
| АР | −1.700,00 | −210,00 | −40,00 |
| ПП | +2.500,00 | +350,00 | +36,36 |
| **Total** | **2.500,00** | **350,00** | **36,36** |

Money: cash 700, card 1.000 + 800. The Е VAT of the two АП (25,45 + 14,55) is rounded per
receipt; the АР takes the VAT of its own items (440 / 11 = 40,00), so the chain nets to the
ПП's VAT.

## On the till (UI)

Canvas "ECRS Sale Screen Concepts": `S11-Avans-Uplata`, `S11-Avans-Uplata-Preko`,
`M-Avans-Uplata-Preko`. The canvas mock uses chain K1-15 (Sto + 4 stolice, 1.000, paid 700);
adding an article in the dialog is not drawn yet.

Under **Iznos uplate** the dialog shows what is left, from the chain's article list:
`Artikli 2.500,00 · uplaćeno 700,00 · preostalo 1.800,00`.

| Cashier types | Under the amount | Štampaj avans |
|---|---|---|
| 1.000 | nothing more | issues АП2 1.000 (this case) |
| 1.800 | nothing more | issues; the list is then fully paid |
| 2.000 | yellow "Uplata je veća od preostalog za 200,00." and the button `Uplati 1.800,00` | asks first (below) |
| 2.000, then `Uplati 1.800,00` | the amount becomes 1.800,00, the warning goes away | issues 1.800 |
| 2.000 on a chain already fully paid | yellow "Artikli avansa su već plaćeni. Cela uplata 2.000,00 je preko iznosa artikala." (no trim button) | asks; the default button is `Odustani` |
| any amount, chain without articles | no line, no warning | issues |

The question on **Štampaj avans** with 2.000:

```
⚠ Uplata je veća od preostalog iznosa
Kupac plaća 2.000,00, a za artikle avansa K1-1 ostalo je 1.800,00. Višak 200,00 ostaje na
avansu: vraća se kupcu pri preuzimanju robe ili pokriva artikal dodat kasnije.
[ Uplati 1.800,00 ]   [ Ipak uplati 2.000,00 ]
```

- `Uplati 1.800,00` is the default (focus, dark): it changes the amount and goes back to the
  dialog; nothing is sent yet.
- `Ipak uplati 2.000,00` issues the АП for 2.000 ([v-preko-2-ap2-zahtev.json](v-preko-2-ap2-zahtev.json):
  Ђ 1.680 + Е 320). The chain shows `Uplaćeno 2.700,00`, and the print `Више уплаћено: 200,00`
  instead of `Остаје за уплату`.
- Changing the amount after the question clears it: a new amount is checked again.
- With a wire paid after the deadline, the over question comes first, then the deadline
  confirmation (H-01a); no step is skipped.
- No manager step: the cashier decides (user's decision, 2026-12-06).

## The test checks

- АП2's items are split by the list **after** Ormar was added (840 / 160), not by АП1's split
  (600 / 400 of 1.000).
- АП2 references АП1; the АР references АП2; the ПП references the АР.
- Exactly one АР; its items are the per-label sums 1.260 / 440 and its payments 700 cash +
  1.000 card.
- The ПП pays 800 by card; its print shows `ПДВ на аванс 250,00` and the last АП `…-34`.
- The printed АП2 lists Ormar and `Остаје за уплату 800,00`; the variant prints `Више уплаћено:
  200,00`.
- UI: no warning for 1.000 or 1.800; for 2.000 the warning, the question, the default `Uplati
  1.800,00`; nothing goes to the PFR until the cashier answers.
- In the core (`advance.issue` without the screen): an amount over what is left is **accepted**;
  the core never refuses it, only the screen asks.
