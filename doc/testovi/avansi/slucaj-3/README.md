# Case 3: advance 700 for a table (Ђ) and chairs (Е); the chairs first, the table later

## In short

```
Sto 600 Ђ + Stolice 400 Е · advance 700 · chairs first, table later
АП 700 (Ђ 420 + Е 280)
  chairs: АР1 400 (Е 280 + Ђ 120) ──► ПП1 Stolice 400 (pays 0)   · left Ђ 300
  table:  АР2 300 (Ђ)             ──► ПП2 Sto 600 (Cash 300)      · closed
ref:  ПП2 …-59 → АР2 …-58 → АР1 …-31 → АП …-20 ;  ПП1 …-32 → АР1 …-31
SUF 1.000,00 · VAT Ђ 100,00 + Е 36,36 · till 700 + 0 + 300
```

Partial delivery over two tax rates. Same conventions as [case 1](../slucaj-1/README.md);
scenarios C-01 and C-02 in [../../avansi.md](../../avansi.md), ADR-0029.

The order: Sto 600,00 Ђ and Stolice 4 × 100,00 = 400,00 Е, total 1.000. The buyer pays 700 in
advance. The chairs arrive first and the buyer takes them; the table comes later and the buyer
pays the rest.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap-zahtev.json](1-ap-zahtev.json) | [1-ap-odgovor.json](1-ap-odgovor.json) | [1-ap-stampa.txt](1-ap-stampa.txt) | АП 700, 05.12. | – |
| 2 | [2-ar1-zahtev.json](2-ar1-zahtev.json) | [2-ar1-odgovor.json](2-ar1-odgovor.json) | not printed | АР1 400, 12.12. | АП `…-20` |
| 3 | [3-pp1-zahtev.json](3-pp1-zahtev.json) | [3-pp1-odgovor.json](3-pp1-odgovor.json) | [3-pp1-stampa.txt](3-pp1-stampa.txt) | ПП1 chairs 400 | АР1 `…-31` |
| 4 | [4-ar2-zahtev.json](4-ar2-zahtev.json) | [4-ar2-odgovor.json](4-ar2-odgovor.json) | not printed | АР2 300, 20.12. | АР1 `…-31` (provisional, PURS 26) |
| 5 | [5-pp2-zahtev.json](5-pp2-zahtev.json) | [5-pp2-odgovor.json](5-pp2-odgovor.json) | [5-pp2-stampa.txt](5-pp2-stampa.txt) | ПП2 table 600 | АР2 `…-58` |

## 1. АП 700, split by the articles' rates

- Shares: Sto 600 / 1.000 = 60 % → Ђ, Stolice 400 / 1.000 = 40 % → Е.
- Items: `10: Аванс (Ђ)` **420,00** (VAT 70,00) and `11: Аванс (Е)` **280,00** (VAT 25,45).
  One item per label (A-10). The cashier typed only 700.
- The advance available: **Ђ 420 · Е 280**; articles Sto and Stolice.

## 2–3. Day of the chairs: АР1 + ПП1

- On the chain view the cashier ticks only Stolice. Advance used = min(available 700,
  cart 400) = **400**.
- Which labels: the goods' label first (Е 280, all of it), then Ђ for the rest (120)
  (ADR-0029, order: goods' label, then Ђ, Е, Г, А).
- АР1 ref АП: `10: Аванс (Ђ)` 120,00 + `11: Аванс (Е)` 280,00 = 400. Payment provisional Cash
  400 (PURS 24).
- ПП1 ref АР1: Stolice 4 × 100,00 Е = 400. Payment **0** (provisional `[{0, Cash}]`, PURS 24):
  the advance covers the chairs.
- Printed ПП1: `Плаћено авансом 400,00 · ПДВ на аванс 45,45 (20,00 + 25,45) · За уплату 0,00`,
  the last АП (mandatory), and what is left on the advance: 300,00 for Sto.
- Chain after: available **Ђ 300**, state `open`, Sto still waiting.

## 4–5. Day of the table: АР2 + ПП2

- `Vrsta računa` → **Račun po avansu** → the advance; Sto comes into the cart at 600 (the price stored on the chain).
- АР2 ref **АР1** (the chain's tail, PURS help case 4; the guide p. 42 says "the same АП":
  PURS question 26): `10: Аванс (Ђ)` 300,00.
- ПП2 ref АР2: Sto 600,00 Ђ, Cash **300**.
- Printed ПП2: `Плаћено авансом 300,00 · ПДВ на аванс 50,00 · За уплату 300,00`, last АП
  `…-20` (still the last АП: no new АП was issued), chain closed.
- Chain `closed` automatically (available 0).

## What SUF sees

| Receipt | Turnover | VAT Ђ | VAT Е |
|---|---|---|---|
| АП | +700,00 | +70,00 | +25,45 |
| АР1 | −400,00 | −20,00 | −25,45 |
| ПП1 | +400,00 | | +36,36 |
| АР2 | −300,00 | −50,00 | |
| ПП2 | +600,00 | +100,00 | |
| **Total** | **1.000,00** | **100,00** | **36,36** |

VAT in the end is exactly the VAT of the goods: Sto 600 / 6 = 100,00 and Stolice 400 / 11 =
36,36. The Ђ advance spent on Е chairs is corrected by АР1 and ПП1.

Money in the till: 700 on 05.12., 0 on 12.12., 300 on 20.12. = 1.000.

## The test checks

- АП: two items, Ђ 420 and Е 280, sum 700.
- АР1: Е 280 + Ђ 120; references the АП.
- ПП1: chairs only, payment 0; available after = Ђ 300.
- АР2: Ђ 300; references АР1 (the tail), not the АП.
- ПП2: table only, payment 300; chain `closed`.
- VAT totals per label equal the goods' VAT.

## Open

- **Use the whole advance on the chairs, or only their share?** This case uses the ADR rule:
  the advance pays for what is taken, up to what is available, so the chairs cost nothing today.
  The other way: use only the chairs' share (Е 280) and the buyer pays 120 now. Waits for the
  user's decision.
