# Refund case 1: one receipt, three refunds (6 chairs, a table and fabric)

## In short

```
ПП …-30 (01.12.)  Stolica Oslo 6 × 4.999,00 · Sto Oslo 1 × 24.999,00 · Štof Lana /m 2,5 × 1.200,00
                  = 57.993,00 · Kartica 40.000,00 + Gotovina 17.993,00 · no buyer ID
ПР1 …-41 (05.12.) 2 chairs                          9.998,00 Gotovina      ref …-30 ──► КР1 …-42
ПР2 …-57 (08.12.) 1 chair + 1 m fabric (of 2,5)     6.199,00 Kartica       ref …-30   (no КР)
ПР3 …-66 (12.12.) the rest: 3 chairs, table, 1,5 m 41.796,00 Gotovina 7.995,00 + Kartica 33.801,00
                                                                          ref …-30 ──► КР3 …-67
after ПР3: Ceo račun je vraćen · SUF nets to 0,00 · VAT 0,00
```

The case the user named (ADR-0025 "Several refunds of one receipt"): a receipt with several
lines, lines refunded at different times, part of a line's quantity (2 of 6 chairs, 1 m of
2,5 m), and the refund continued later until nothing is left. Every refund is done on Prodaja
in **Refundacija računa** (ADR-0025 "Refundacija računa on Prodaja"). UI steps of each part:
[RF-01](../rf-01-nadji-racun.md) to [RF-05](../rf-05-vise-refundacija.md).

Conventions: [../../README.md](../../README.md). All lines Ђ 20 %: VAT = gross / 6.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-pp-zahtev.json](1-pp-zahtev.json) | [1-pp-odgovor.json](1-pp-odgovor.json) | [1-pp-stampa.txt](1-pp-stampa.txt) | ПП 57.993,00, 01.12. | – |
| 2 | [2-pr1-zahtev.json](2-pr1-zahtev.json) | [2-pr1-odgovor.json](2-pr1-odgovor.json) | [2-pr1-stampa.txt](2-pr1-stampa.txt) | ПР1 9.998,00 Cash, 05.12. | ПП `…-30` |
| 3 | [3-kr1-zahtev.json](3-kr1-zahtev.json) | [3-kr1-odgovor.json](3-kr1-odgovor.json) | [3-kr1-stampa.txt](3-kr1-stampa.txt) | КР of ПР1, signed by the buyer | ПР1 `…-41` |
| 4 | [4-pr2-zahtev.json](4-pr2-zahtev.json) | [4-pr2-odgovor.json](4-pr2-odgovor.json) | [4-pr2-stampa.txt](4-pr2-stampa.txt) | ПР2 6.199,00 Card, 08.12. | ПП `…-30` |
| 5 | [5-pr3-zahtev.json](5-pr3-zahtev.json) | [5-pr3-odgovor.json](5-pr3-odgovor.json) | [5-pr3-stampa.txt](5-pr3-stampa.txt) | ПР3 41.796,00 Cash + Card, 12.12. | ПП `…-30` |
| 6 | [6-kr3-zahtev.json](6-kr3-zahtev.json) | [6-kr3-odgovor.json](6-kr3-odgovor.json) | [6-kr3-stampa.txt](6-kr3-stampa.txt) | КР of ПР3, signed by the buyer | ПР3 `…-66` |

## 1. ПП: the sale

Three lines, all Ђ; paid Kartica 40.000,00 + Gotovina 17.993,00; no buyer ID. VAT
57.993,00 / 6 = 9.665,50.

## 2–3. ПР1: 2 chairs back in cash (05.12.)

- **Steps:** Prodaja → Vrsta računa → **Refundacija računa** → Nađi račun → type `30` (or
  scan the ПП's QR) → **IZABERI** on `…-30`. Isplata opens first, filled in for the whole
  receipt → `◂ STAVKE`: all three lines load with their sold quantity; no row shows `vraćeno`
  yet (nothing was refunded).
- **×** on `Sto Oslo`, **×** on `Štof Lana /m`: removed at once, no question. `Stolica Oslo` is
  now the only line: no ×.
- Tap `Stolica Oslo` → the item dialog → **C**, **2** → **POTVRDI**. The row reads `2 × 4.999,00`
  and `9.998,00`.
- **ISPLATI** (red) → the payout opens filled in: `Gotovina 9.998,00` (cash first, up to the
  17.993,00 paid in cash). The Kupac card reads `Potreban je dokument kupca`: the ПП had no
  buyer. Tap it → `Lična karta`, `012345678` → **POTVRDI** → **IZDAJ REFUNDACIJU**.
- **Sent:** ПР `invoiceType 0`, `transactionType 1`, `buyerId 20:012345678`, ref the ПП
  `…-30` and its ПФР време, one item `Stolica Oslo` 2 × 4.999,00, Cash 9.998,00. VAT 1.666,33.
- **КР1** right after (cash): ref **ПР1** `…-41`, the same buyer ID, items and payment,
  `Потпис купца:`. The drawer opens.
- **After:** per line: Stolica 6 / back 2 / left 4; Sto 1 / 0 / 1; Štof 2,5 / 0 / 2,5. Per
  type: Cash 17.993,00 − 9.998,00 = 7.995,00 left, Card 40.000,00 left.

## 4. ПР2: 1 chair and 1 m of fabric to the card (08.12.)

- **Steps:** Refundacija računa → Nađi račun: `…-30` shows `Vraćeno 9.998,00` → IZABERI
  (Isplata first) → `◂ STAVKE`. Under
  the source line: `već vraćeno: ПР …-41`. The rows: `Stolica Oslo` 4 with `vraćeno 2`
  in red under the name; `Sto Oslo` 1 and `Štof Lana /m` 2,5 with nothing extra.
- **×** on `Sto Oslo`. Stolica → **C**, **1** → POTVRDI. Štof → **C**, **1** → POTVRDI
  (`Najviše 2,5 m`). Total 6.199,00.
- **ISPLATI** → filled in: `Gotovina 6.199,00` (7.995,00 left in cash). The buyer wants it on
  the card: **×** on the cash row, **KARTICA** → `Platna kartica 6.199,00` (up to 40.000,00
  left in card). The Kupac card again `Potreban je dokument kupca` (the ПП has none; an
  earlier ПР's ID is not carried over) → `Lična karta`, `012345678` → IZDAJ REFUNDACIJU.
- **Sent:** ПР, ref **the ПП `…-30`** (never ПР1), `buyerId 20:012345678`, `Stolica Oslo` 1 ×
  4.999,00 and `Štof Lana /m` 1 × 1.200,00, Card 6.199,00. VAT 1.033,17. **No КР** (nothing in
  cash); the cashier refunds 6.199,00 on the card terminal.
- **After:** Stolica 6 / 3 / 3; Sto 1 / 0 / 1; Štof 2,5 / 1 / 1,5. Cash 7.995,00 left, Card
  33.801,00 left.

## 5–6. ПР3: everything left (12.12.)

- **Steps:** Nađi račun: `…-30` shows `Vraćeno 16.197,00` → IZABERI. Nothing to change, so
  the cashier stays on Isplata, which opens first (`◂ STAVKE` would show Stolica 3 (`vraćeno
  3`), Sto 1, Štof 1,5 (`vraćeno 1`), `već vraćeno: ПР …-41 · ПР …-57`; total 41.796,00).
- **Isplata** opens filled in: `Gotovina 7.995,00` + `Platna kartica 33.801,00` (cash first up to
  what is left in it, then card), `Preostalo za isplatu` not shown (all is paid out). Kupac:
  `Lična karta`, `012345678` → IZDAJ REFUNDACIJU.
- **Sent:** ПР, ref the ПП `…-30`, the three lines with what is left (3, 1, 1,5), Cash
  7.995,00 + Card 33.801,00. VAT 6.966,00.
- **КР3** right after (a cash part): ref ПР3 `…-66`, the same items and both payments.
- **After:** every line 0 left; Cash 0,00 and Card 0,00 left. In Nađi račun `…-30` is disabled
  with `Ceo račun je vraćen`. Computer check: 9.998,00 + 6.199,00 + 41.796,00 = 57.993,00;
  VAT 1.666,33 + 1.033,17 + 6.966,00 = 9.665,50.

## The core's state (the database)

| After | Stolica (sold / back / left) | Sto | Štof | May go back: Cash / Card | Links of `…-30` |
|---|---|---|---|---|---|
| ПП | 6 / 0 / 6 | 1 / 0 / 1 | 2,5 / 0 / 2,5 | 17.993,00 / 40.000,00 | – |
| ПР1 | 6 / 2 / 4 | 1 / 0 / 1 | 2,5 / 0 / 2,5 | 7.995,00 / 40.000,00 | ПР `…-41` (КР `…-42`) |
| ПР2 | 6 / 3 / 3 | 1 / 0 / 1 | 2,5 / 1 / 1,5 | 7.995,00 / 33.801,00 | + ПР `…-57` |
| ПР3 | 6 / 6 / 0 | 1 / 1 / 0 | 2,5 / 2,5 / 0 | 0,00 / 0,00 | + ПР `…-66` (КР `…-67`); fully refunded |

Each ПР row keeps, per original line, the quantity it returned; each КР its ПР. A failed or
refused refund (RF-05) leaves the state exactly as it was.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| ПП `…-30` | +57.993,00 | +9.665,50 |
| ПР1 `…-41` | −9.998,00 | −1.666,33 |
| ПР2 `…-57` | −6.199,00 | −1.033,17 |
| ПР3 `…-66` | −41.796,00 | −6.966,00 |
| **Total** | **0,00** | **0,00** |

КР1 and КР3 are copies: they move no turnover. Money: cash in 17.993,00, back 9.998,00 +
7.995,00; card in 40.000,00, back 6.199,00 + 33.801,00.

## The test checks

- Every ПР references **the ПП `…-30`** and its ПФР време, never an earlier ПР (propisi F2).
- Every ПР carries only the lines and quantities refunded this time; name, unit price and label
  as on the ПП (F4).
- Per line, the quantities of all ПР add up to at most the sold one: Stolica 2 + 1 + 3 = 6,
  Štof 1 + 1,5 = 2,5, Sto 0 + 0 + 1 = 1 (F5).
- Per payment type, the amounts of all ПР add up to at most what was paid: Cash 9.998,00 +
  7.995,00 = 17.993,00, Card 6.199,00 + 33.801,00 = 40.000,00 (F5).
- Exactly two КР, after ПР1 and ПР3 (cash parts); none after ПР2 (card only) (F6).
- Every ПР has `buyerId`, also ПР2, paid to the card (F3).
- After ПР3, the core refuses any further refund of `…-30` (`REFUND_NOTHING_LEFT`), and the
  picker shows it disabled.
- On the sandbox: three ПР referencing one ПП are accepted; the time of the ПП as
  `referentDocumentDT` on each.

## Variants (UI only, nothing sent)

| On ПР2 the cashier | Result |
|---|---|
| types **5** for Stolica | the quantity stops at `4` (what is left), `Najviše 4 kom` |
| types **0** for Štof | POTVRDI off, `Količina mora biti veća od 0` |
| types **0,5** for Stolica | allowed: 0,5 × 4.999,00 = 2.499,50 (ADR-0036, no decimal limit per unit) |
| taps **−** on Stolica at 1 | the − key is off: the step stops before 0 |
| types **9000** on the keypad and taps **KARTICA** | `Platna kartica 6.199,00`: no more than this refund, no change, no message |
| taps **×** on Sto by mistake | Sto is gone and does not come back; **OČISTI** and Nađi račun again |
