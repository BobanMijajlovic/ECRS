# RF-02 The lines: only what is refunded

B. The lines · [all refund tests](README.md)

All lines still refundable are loaded; the cashier takes off what is not returned and lowers
a quantity. The ПР carries only what is left on the screen (ADR-0025 "What is shown and sent",
"A line", "A removed line never comes back"). Design: `S9-Prodaja-Refundacija`.

Start: Nađi račun → IZABERI on `…-30` (Isplata opens first, ADR-0025) → `◂ STAVKE`, nothing
refunded before. Going back to the items resets the payout; ISPLATI fills it in again for what
is left on the screen.

## The rows

| Check | Result |
|---|---|
| one line per row | name (16 px), then `qty × price` (16 px, bold), the tax label after the price, then the total (18 px, bolder), fixed columns; the name is cut with `…`, never wraps |
| a long name, 9-digit total (`worst` board) | `Ugaona garnitura Milano L tamnosiva koža`, `999 × 120.000,99`, `119.880.989,01`: all on one line, the × still in its place |
| a line never refunded | no `vraćeno` line |
| the × | a 48×48 hit area between the name and `qty × price`, on every row while two or more lines are left |

## Removing a line

| Step | Result |
|---|---|
| **×** on `Sto Oslo` | the line is gone at once, no question; the total drops by 24.999,00 |
| **×** on `Štof Lana /m` | gone; `Stolica Oslo` is the only line left |
| the last line | **no ×**; a tap on it still opens the item dialog, which has **no UKLONI STAVKU** |
| a removed line | never comes back: no undo, no add |
| **OČISTI** | the refund is dropped; Prodaja goes back to Nađi račun to start again |

## The quantity

Tap a line → the same item dialog as on Prodaja, red frame, the main keypad with **C**,
POTVRDI and NAZAD in the footer. Price, discount and label are shown and locked.

| On `Stolica Oslo` (6 left) | Result |
|---|---|
| **C**, **2**, **POTVRDI** | the row `2 × 4.999,00` · `9.998,00` |
| **C**, **9** | the number stops at `6`; `Najviše 6 kom` |
| **C**, **0** | POTVRDI off; `Količina mora biti veća od 0` |
| **C**, **0**, **,**, **5** | `0,5` allowed for kom (ADR-0036): 2.499,50 |
| **−** at 1 | off: the step stops before 0 |
| **+** at 6 | off: never above what is left |
| **NAZAD** or **Esc** | the dialog closes, the quantity as before |

| On `Štof Lana /m` (2,5 left) | Result |
|---|---|
| **C**, **1**, **POTVRDI** | `1 × 1.200,00` · `1.200,00` |
| **C**, **3** | stops at `2,5`; `Najviše 2,5 m` |

## Nothing can be added

| Step | Result |
|---|---|
| Brzi izbor, Traži | disabled |
| a PLU on the keypad, a scanned article barcode | not added; the refund keeps only lines of `…-30` |
| an empty refund | does not exist: the last line cannot go |

## What the core gets

`receipt.refund` with the lines left and their quantities, e.g. `[{ line 1, quantity 2 }]`.
The core checks again: a line not on the original, a quantity above what is left, or no line
→ refused (`REFUND_LINE_NOT_ON_RECEIPT`, `REFUND_QTY_OVER_LEFT`, `REFUND_EMPTY`), nothing
sent to the PFR.
