# Case 1: one advance of 300, final receipt of 1.000, the buyer pays 700

## In short

```
Sto 1.000 Ђ · advance 300 · final pays 700
АП 300 ──► АР 300 ──► ПП 1.000 (Cash 700)
ref:  ПП …-32 → АР …-31 → АП …-20
SUF 1.000,00 · VAT 166,67 · till 300 + 700
```

Exact requests the ESIR core sends to the PFR, and the PFR responses they depend on. The test
for this case sends the requests in order and checks them field by field (scenario A-01 in
[../../avansi.md](../../avansi.md), ADR-0029).

Responses are shortened to the fields the next request or the check needs; a real response
also has the QR code, the journal, the signature and the rest.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap-zahtev.json](1-ap-zahtev.json) | [1-ap-odgovor.json](1-ap-odgovor.json) | [1-ap-stampa.txt](1-ap-stampa.txt) | АП, day of the advance | – |
| 2 | [2-ar-zahtev.json](2-ar-zahtev.json) | [2-ar-odgovor.json](2-ar-odgovor.json) | not printed | АР, day of pickup | АП `…-20` |
| 3 | [3-pp-zahtev.json](3-pp-zahtev.json) | [3-pp-odgovor.json](3-pp-odgovor.json) | [3-pp-stampa.txt](3-pp-stampa.txt) | ПП, right after the АР | АР `…-31` |

Printed receipts: the part between `ФИСКАЛНИ РАЧУН` and `КРАЈ ФИСКАЛНОГ РАЧУНА` comes from the
PFR response and the test compares it as returned; the advert part below `КРАЈ` is ours (not
sent to the PFR) and the test compares it line by line. Company name, address and PIB are
placeholders.

## 1. АП: the buyer pays 300 for the table

- `invoiceType 4` (Advance) + `transactionType 0` (Sale) = АП.
- No `referentDocumentNumber`: it is the first receipt of the chain.
- One item `10: Аванс (Ђ)`, quantity 1, price = the gross amount paid. The table is not sent;
  it is printed in the advert field if the buyer asks.
- No `dateAndTimeOfIssue`: the money arrived today. It is sent only for an earlier wire payment.
- From the response the chain stores `invoiceNumber` and `sdcDateTime`: they become the АР's
  `referentDocumentNumber` and `referentDocumentDT`.
- Printed ([1-ap-stampa.txt](1-ap-stampa.txt)): what the advance is for goes only in the
  message (advert) part, right below the end line. First the chain number, then
  `Укупно артикли 1.000,00`, `Уплаћено авансом 300,00`, `Остаје за уплату 700,00`. Under a line
  comes `Аванс за:`, with the chain's articles in the same columns as the fiscal part. The rules
  require the articles only on the buyer's request: they are printed by default, and the
  cashier can turn them off (ADR-0029).

## 2. АР: closes the advance (day of pickup)

- `invoiceType 4` + `transactionType 1` (Refund) = АР.
- References the АП: number and time exactly as the PFR returned them.
- Same item and amount as the advance: 300 by Ђ.
- Payment **provisional**: Cash 300, what is left on the chain per payment type (PURS question 24).
- Not printed for the buyer. Before sending, the chain goes to `closing`; after the response it
  stores the АР's number, so the ПП can still be issued after a power cut.

## 3. ПП: the final receipt

- `invoiceType 0` (Normal) + `transactionType 0` = ПП.
- References the **АР**, never the АП.
- The real goods at the full price: Sto 1.000 Ђ.
- Payment is only the money taken today: Cash 700.
- Printed below the end line (not sent to the PFR, mandatory):

  ```
  Последњи аванс:
    Y9ANWU3Y-Y9ANWU3Y-20  05.12.2026
  Плаћено авансом:              300,00
  ПДВ на аванс:                  50,00
  За уплату:                    700,00
  ```

- After the response the chain is `closed`.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП | +300,00 | +50,00 |
| АР | −300,00 | −50,00 |
| ПП | +1.000,00 | +166,67 |
| **Total** | **1.000,00** | **166,67** |

Money in the till: 300 on day 1, 700 on day of pickup, 1.000 in all.

## The test checks

- Order АП → АР → ПП, and each `referentDocumentNumber` / `referentDocumentDT` equals the
  previous response's `invoiceNumber` / `sdcDateTime`.
- The АР's items equal the АП's items.
- The ПП's payment is 700, not 1.000.
- The printed ПП has the four lines above.
- The chain is `closed`; a second final receipt on it gets `ADVANCE_CHAIN_CLOSED`.
