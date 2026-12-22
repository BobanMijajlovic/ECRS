# Case 4: advance 700 for a table of 1.000; two months later no table, the whole advance back

## In short

```
Sto 1.000 Ђ · advance 700 · the table never arrives · 700 back in cash
АП 700 (05.10.) ──► АР povraćaj 700 (05.12., buyer ID) ──► КР (signed, stays in the till)
ref:  КР …-91 → АР …-90 → АП …-20 ;  no ПП
SUF 0,00 · VAT 0,00 · till +700 − 700 = 0
```

Same conventions as [case 1](../slucaj-1/README.md); scenario E-01 in
[../../avansi.md](../../avansi.md) (there with label А), ADR-0029 and ADR-0025 (refunds).

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap-zahtev.json](1-ap-zahtev.json) | [1-ap-odgovor.json](1-ap-odgovor.json) | [1-ap-stampa.txt](1-ap-stampa.txt) | АП 700, 05.10. | – |
| 2 | [2-ar-povracaj-zahtev.json](2-ar-povracaj-zahtev.json) | [2-ar-povracaj-odgovor.json](2-ar-povracaj-odgovor.json) | [2-ar-povracaj-stampa.txt](2-ar-povracaj-stampa.txt) | АР povraćaj 700, 05.12. | АП `…-20` |
| 3 | [3-kr-zahtev.json](3-kr-zahtev.json) | [3-kr-odgovor.json](3-kr-odgovor.json) | [3-kr-stampa.txt](3-kr-stampa.txt) | КР, right after | АР `…-90` |

## 1. АП 700 (two months earlier)

Same as case 1 with 700: `10: Аванс (Ђ)` 700, VAT 116,67, Cash 700. The advance with Sto
1.000, available Ђ 700.

## 2. АР povraćaj: the money goes back

- **Steps:** Vrsta računa → **Refundacija avansa** → `Nađi avans` → the advance (or menu Avansi →
  the advance → `Refundacija avansa · 700,00`) → Isplata opens first (`◂ STAVKE` shows the
  articles, read-only): `Gotovina do 700,00`, prefilled 700 → buyer ID on the Kupac card → **IZDAJ REFUNDACIJU**. Needs
  the refund permission (or a manager PIN, E-03). Canvas: `S9-Avans-RefundacijaCeo`.
- `invoiceType 4` + `transactionType 1` = АР, as for closing; what makes it a refund is the
  buyer ID and the money going out.
- `buyerId` **`20:012345678`**: `20:` = ID card of a domestic person (codebook §9.8). Mandatory
  for a cash refund (guide v1.17 §9.6); without it `BUYER_ID_REQUIRED`, nothing sent (E-02).
- References the АП (the chain's tail). With several АП: one АР for the sum, referencing the
  last one, as in case 2.
- Payment: Cash 700, the money really handed back.
- **Printed and given to the buyer**: unlike the closing АР, this is a real refund. Below the
  end line: what the advance was for, `Враћено купцу 700,00`, chain closed.

## 3. КР: copy of the refund, signed by the buyer

- `invoiceType 2` (Copy) + `transactionType 1` = КР. References the **АР** `…-90` and its time;
  the same buyer ID, items and payment.
- Printed with `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` at the top, middle and end, and a line
  `Потпис купца: ____`. The buyer signs; the КР stays in the till as proof (instead of the old
  "nalog za ispravku").
- **Only for a cash refund on the spot.** Refund to a card or by wire: no КР (guide v1.17 §9.6),
  and the buyer ID is not required (E-02). The money goes back only the way it was paid (E-06):
  this АП was cash, so the refund is cash; an АП paid by card would go back only to the card.

## After

- Chain `closed`, no ПП, stock unchanged (nothing was ever taken out).
- Presek that day: `Vraćeni avansi 700,00`, cash −700,00, open advances −1 chain / −700,00.
- The drawer opens on the АР.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП | +700,00 | +116,67 |
| АР povraćaj | −700,00 | −116,67 |
| КР | (copy, no effect) | |
| **Total** | **0,00** | **0,00** |

## The test checks

- АР: `transactionType 1`, ref the АП, `buyerId` present, items = the chain's available per label
  (here Ђ 700), payment Cash 700.
- КР: `invoiceType 2`, ref the АР and its `sdcDateTime`, same buyer ID, items and payment.
- Printed: the АР for the buyer; the КР with three `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` lines and the
  signature line.
- Chain `closed`; a final receipt on it afterwards gets `ADVANCE_CHAIN_CLOSED`.
- Same refund by card: АР with payment Card, no buyer ID required, **no КР**.
