# Case 2: two advances (300 + 400), final receipt of 1.000, the buyer pays 300

## In short

```
Sto 1.000 Ђ · advances 300 + 400 · final pays 300
АП1 300 ──► АП2 400 ──► АР 700 (one, the sum) ──► ПП 1.000 (Cash 300)
ref:  ПП …-41 → АР …-40 → АП2 …-34 → АП1 …-20
SUF 1.000,00 · VAT 166,67 · till 300 + 400 + 300
```

Exact requests the ESIR core sends to the PFR, the responses they depend on, and the printed
receipts. Same conventions as [case 1](../slucaj-1/README.md); scenario A-09 in
[../../avansi.md](../../avansi.md), ADR-0029.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap1-zahtev.json](1-ap1-zahtev.json) | [1-ap1-odgovor.json](1-ap1-odgovor.json) | [1-ap1-stampa.txt](1-ap1-stampa.txt) | АП1 300, 05.12. | – |
| 2 | [2-ap2-zahtev.json](2-ap2-zahtev.json) | [2-ap2-odgovor.json](2-ap2-odgovor.json) | [2-ap2-stampa.txt](2-ap2-stampa.txt) | АП2 400, 10.12. | АП1 `…-20` |
| 3 | [3-ar-zahtev.json](3-ar-zahtev.json) | [3-ar-odgovor.json](3-ar-odgovor.json) | not printed | АР 700, 20.12. | АП2 `…-34` |
| 4 | [4-pp-zahtev.json](4-pp-zahtev.json) | [4-pp-odgovor.json](4-pp-odgovor.json) | [4-pp-stampa.txt](4-pp-stampa.txt) | ПП 1.000, right after the АР | АР `…-40` |

## 1. АП1: 300 for the table

Same as case 1: no reference, `10: Аванс (Ђ)` 300, Cash 300. The the advance is created with
Sto 1.000. Printed: `Уплаћено авансом 300,00 · Остаје за уплату 700,00`.

## 2. АП2: 400 more, linked to АП1

- The cashier picks `Vrsta računa` → **Doplata avansa**, finds the advance (QR or PFR number of АП1, buyer name), types 400.
- `referentDocumentNumber` / `referentDocumentDT` = АП1's `invoiceNumber` / `sdcDateTime`.
- Item `10: Аванс (Ђ)` **400**: only this payment, not the running total.
- Printed: the reference on the fiscal part, and below the end line the list of advances on the
  chain, `Уплаћено авансом 700,00 · Остаје за уплату 300,00`. This is how the cashier and the
  buyer know how much has been paid on this advance.

## 3. АР: one АР for both advances

- **One** АР for the sum, 700, referencing the **last** АП (АП2 `…-34`). Not an АР per АП, and
  never a reference to АП1 (tehničko uputstvo v1.17 §9.1).
- Payment provisional: Cash 700 (PURS question 24). Not printed for the buyer.

## 4. ПП: the final receipt

- References the АР `…-40`. Sto 1.000 Ђ; payment only the remainder, Cash 300.
- Printed below the end line: `Плаћено авансом 700,00 · ПДВ на аванс 116,67 · За уплату
  300,00`, the last АП's number and date (mandatory), the list of advances and the chain number,
  closed.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП1 | +300,00 | +50,00 |
| АП2 | +400,00 | +66,67 |
| АР | −700,00 | −116,67 |
| ПП | +1.000,00 | +166,67 |
| **Total** | **1.000,00** | **166,67** |

Money in the till: 300 + 400 + 300 = 1.000.

## The test checks

- Each reference equals the previous response: АП2 → АП1, АР → АП2, ПП → АР.
- Exactly one АР, amount 700 = АП1 + АП2; the test fails on two АР or on an АР referencing АП1.
- АП2's item is 400, not 700.
- The ПП's payment is 300; the printed ПП shows the last АП `…-34` and its date.
- The chain is `closed` afterwards.
