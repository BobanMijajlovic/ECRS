# Refund case 3: partial delivery of an advance, refunds on both ПП

## In short

```
avansi/slucaj-3: АП 700 cash (Ђ 420 + Е 280) for Sto 600 Ђ + Stolice 4 × 100 Е
  chairs: АР1 400 ──► ПП1 …-32 Stolice 4 × 100 (pays 0)          left on the advance: Ђ 300
15.12.  ПР1 …-45  1 chair back from ПП1: 100,00, all the advance's part, Cash ──► КР1 …-46
        the advance still waits for the table with Ђ 300: unchanged
20.12.  table: АР2 300 (…-58) ──► ПП2 …-59 Sto 600 (Cash 300)   exactly as avansi/slucaj-3
22.12.  ПР2 …-60  the table back from ПП2: 600,00 = Cash 300 (ПП2) + Wire 300 (advance part) ──► КР2 …-61
SUF: 1.000 − 100 − 600 = 300,00 (3 chairs kept)
```

The case the user named: an advance paid in part of the goods, a ПП for part of them, a
refund of part of that ПП while the advance is still open, then the rest delivered and
refunded. ADR-0025 "A ПП after an advance is refunded like any ПП"; ADR-0029. The sale is
[avansi/slucaj-3](../../avansi/slucaj-3/README.md); its files are not copied.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| A1–A3 | [avansi/slucaj-3](../../avansi/slucaj-3/README.md) 1–3 | | | АП 700, АР1 400, ПП1 Stolice 400 (pays 0) | |
| 1 | [1-pr1-zahtev.json](1-pr1-zahtev.json) | [1-pr1-odgovor.json](1-pr1-odgovor.json) | [1-pr1-stampa.txt](1-pr1-stampa.txt) | ПР1 1 chair 100,00 Cash, 15.12. | ПП1 `…-32` |
| 2 | [2-kr1-zahtev.json](2-kr1-zahtev.json) | [2-kr1-odgovor.json](2-kr1-odgovor.json) | [2-kr1-stampa.txt](2-kr1-stampa.txt) | КР of ПР1 | ПР1 `…-45` |
| 3–4 | [avansi/slucaj-3](../../avansi/slucaj-3/README.md) 4–5 | | | АР2 300, ПП2 Sto 600 (Cash 300), **unchanged** | |
| 5 | [5-pr2-zahtev.json](5-pr2-zahtev.json) | [5-pr2-odgovor.json](5-pr2-odgovor.json) | [5-pr2-stampa.txt](5-pr2-stampa.txt) | ПР2 Sto 600,00 Cash 300 + Wire 300, 22.12. | ПП2 `…-59` |
| 6 | [6-kr2-zahtev.json](6-kr2-zahtev.json) | [6-kr2-odgovor.json](6-kr2-odgovor.json) | [6-kr2-stampa.txt](6-kr2-stampa.txt) | КР of ПР2 | ПР2 `…-60` |

## 1–2. ПР1: one chair back, the table not delivered yet

- **On the till:** Nađi račun → ПП1 `…-32` (Isplata opens first) → `◂ STAVKE` (Stolice 4) →
  **C**, **1** → POTVRDI → ISPLATI:
  ПП1 paid 0 itself, so all 100,00 is the advance's part: prefilled `Gotovina 100,00` (the АП
  was cash), any type allowed. Document `Lična karta 012345678` → IZDAJ REFUNDACIJU.
- **Sent:** ПР ref ПП1, `Stolice` 1 × 100,00 Е, Cash 100,00, VAT Е 9,09; then КР1.
- **Not sent:** nothing for the advance. Avansi still shows the chain open for `Sto` with
  Ђ 300,00 available, exactly as before ПР1.

## 3–4. The table is delivered

АР2 300 and ПП2 Sto 600 (Cash 300) are sent **exactly** as in avansi/slucaj-3 (4, 5): the test
compares the requests with those files. The refund of a chair did not change what the advance
closes (Ђ 300) or the ПП2's payment (300).

## 5–6. ПР2: the table back

- **On the till:** Nađi račun → ПП2 `…-59` → Isplata opens first: prefilled `Gotovina 300,00` (paid on
  ПП2) + `Gotovina 300,00` (the advance's part) = one row `Gotovina 600,00`. The shop pays the
  advance's part by wire: × → `300` GOTOVINA → Ostali načini isplate → **Prenos na račun**
  `300,00`, no PIN.
- **Sent:** ПР ref ПП2, `Sto` 1 × 600,00 Ђ, Cash 300,00 + Wire 300,00, VAT Ђ 100,00; then КР2.

## The core's state (the database)

| After | ПП1 Stolice (sold / back / left) | ПП2 Sto | Advance chain | May go back (ПП types / advance part) |
|---|---|---|---|---|
| ПП1 | 4 / 0 / 4 | – | open, Ђ 300 available for Sto | ПП1: 0 / 400 |
| ПР1 | 4 / 1 / 3 | – | **unchanged**: open, Ђ 300 | ПП1: 0 / 300 |
| ПП2 | 4 / 1 / 3 | 1 / 0 / 1 | closed by АР2 | ПП2: Cash 300 / 300 |
| ПР2 | 4 / 1 / 3 | 1 / 1 / 0 | **unchanged**: closed | ПП2: 0 / 0 |

- The advance's part of a ПП is what its АР moved into it (ПП1: АР1 400; ПП2: АР2 300), kept per
  ПП with its types (the АП's: cash).
- No refund row is ever written on the chain; the chain's rows are equal before and after
  each ПР.

## What SUF sees

| Receipt | Turnover | VAT Ђ | VAT Е |
|---|---|---|---|
| АП `…-20` | +700,00 | +70,00 | +25,45 |
| АР1 `…-31` | −400,00 | −20,00 | −25,45 |
| ПП1 `…-32` | +400,00 | | +36,36 |
| ПР1 `…-45` | −100,00 | | −9,09 |
| АР2 `…-58` | −300,00 | −50,00 | |
| ПП2 `…-59` | +600,00 | +100,00 | |
| ПР2 `…-60` | −600,00 | −100,00 | |
| **Total** | **300,00** | **0,00** | **27,27** |

300,00 = the 3 chairs the buyer kept (3 × 100 Е, VAT 27,27). Money: cash 700 + 300 in, 100 +
300 back in cash, 300 back by wire.

## The test checks

- Each ПР references its own ПП (ПР1 → ПП1, ПР2 → ПП2), never an АР or the АП.
- ПР1 between ПП1 and ПП2 changes nothing in the advance: АР2 and ПП2 equal the stored files of
  avansi/slucaj-3.
- The payout limits per ПП: its own payments in its types, plus its advance's part in any type;
  never above the value refunded.
- The database states in the table above, after every step.
- SUF totals as above; on the sandbox, PURS 35.
