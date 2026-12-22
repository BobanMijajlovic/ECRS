# Refund case 2: the whole ПП after an advance comes back

## In short

```
avansi/slucaj-1: АП 300 cash (…-20) ──► АР 300 (…-31) ──► ПП …-32 Sto 1.000 Ђ, pays Cash 700
22.12. the buyer brings the table back:
  ПР …-40  Sto 1 × 1.000,00   Cash 700 (paid on the ПП) + Cash 300 (the advance's part) = Cash 1.000
           ref the ПП …-32 ──► КР …-41 signed
  variant b: the shop pays the advance's part by wire: Cash 700 + Prenos na račun 300
the advance chain stays closed and untouched · SUF nets to 0,00
```

ADR-0025 "A ПП after an advance is refunded like any ПП", "The payout of such a ПР"; PURS
question 35. The sale is [avansi/slucaj-1](../../avansi/slucaj-1/README.md); its files are
not copied. Conventions: [../../README.md](../../README.md).

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| A1–A3 | [avansi/slucaj-1](../../avansi/slucaj-1/README.md) | | | АП 300, АР 300, ПП 1.000 (pays 700) | |
| 1 | [1-pr-zahtev.json](1-pr-zahtev.json) | [1-pr-odgovor.json](1-pr-odgovor.json) | [1-pr-stampa.txt](1-pr-stampa.txt) | ПР 1.000,00 Cash, 22.12. | ПП `…-32` |
| 2 | [2-kr-zahtev.json](2-kr-zahtev.json) | [2-kr-odgovor.json](2-kr-odgovor.json) | [2-kr-stampa.txt](2-kr-stampa.txt) | КР of the ПР | ПР `…-40` |
| b-1 | [b-1-pr-zahtev.json](b-1-pr-zahtev.json) | [b-1-pr-odgovor.json](b-1-pr-odgovor.json) | [b-1-pr-stampa.txt](b-1-pr-stampa.txt) | ПР 1.000,00 Cash 700 + Wire 300 | ПП `…-32` |
| b-2 | [b-2-kr-zahtev.json](b-2-kr-zahtev.json) | [b-2-kr-odgovor.json](b-2-kr-odgovor.json) | [b-2-kr-stampa.txt](b-2-kr-stampa.txt) | КР of b-1 (it has a cash part) | ПР `…-40` |

## On the till

Prodaja → Refundacija računa → Nađi račun → `…-32` → IZABERI. **Isplata** opens first, filled
in (`◂ STAVKE` shows the row `Sto` 1 × 1.000,00):

| Row | Amount | Note | May change |
|---|---|---|---|
| Gotovina (paid on the ПП) | 700,00 | `Gotovina do 700,00` | the usual rule: types of the ПП, no more than paid in each |
| Gotovina (the advance's part, paid in cash on the АП) | + 300,00 → one row `Gotovina 1.000,00` | `Iz avansa 300,00: bilo koji način` | any type, no exception, no PIN |

- Variant b: × on the cash row, `700` **GOTOVINA**, then **Ostali načini isplate → Prenos na
  račun**: `Prenos na račun 300,00`. Allowed without `Drugi način isplate…`: it is the advance's
  part.
- `5000` **GOTOVINA**: taken only up to 1.000,00, silently (no change).
- `800` **KARTICA** on the advance's part: not allowed. The advance's part is 300,00; the card
  takes at most 300,00 and the rest must come from the ПП's types.
- Kupac: `Potreban je dokument kupca` (the chain had none) → `Lična karta 012345678`.

## Sent

- ПР: `invoiceType 0`, `transactionType 1`, ref **the ПП `…-32`** (never the АР or the АП),
  `buyerId 20:012345678`, `Sto` 1 × 1.000,00 Ђ (the full price, not 700), VAT 166,67.
- Payments: Cash 1.000,00 (b: Cash 700,00 + Wire 300,00). Their sum is the total.
- КР right after (a cash part in both variants).
- **No АР, no АП:** nothing is sent for the advance.

## The core's state (the database)

| After | ПП `…-32` Sto | May go back on the ПП: its types / advance's part | Advance the advance |
|---|---|---|---|
| ПП | sold 1, back 0, left 1 | Cash 700 / 300 | closed by АР `…-31`, available 0 |
| ПР (a or b) | sold 1, back 1, left 0 | 0 / 0 | **unchanged**: closed, available 0, no new row |

- The ПР is linked to the ПП (`refunds` of the ПП: `…-40`), not to the chain.
- Reports (ADR-0024): 22.12. refunds −1.000,00 (b: cash −700,00, wire −300,00). Advances:
  nothing on 22.12.
- Stock: the table +1.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП `…-20` | +300,00 | +50,00 |
| АР `…-31` | −300,00 | −50,00 |
| ПП `…-32` | +1.000,00 | +166,67 |
| ПР `…-40` | −1.000,00 | −166,67 |
| **Total** | **0,00** | **0,00** |

## The test checks

- The ПР references the ПП and carries the full price (propisi F2, F4).
- The payments may exceed what the ПП shows as paid (700) up to its total; the part above
  700 is the advance's and may be any type (F7 with ADR-0025's advance rule).
- The chain's rows in the database are byte-for-byte the same before and after the ПР.
- After the ПР, Nađi račun shows `…-32` disabled with `Ceo račun je vraćen`.
- On the sandbox (PURS 35): the ПР is accepted with payments above the ПП's.
