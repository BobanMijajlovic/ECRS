# Case 10: one payment back from a chain of three (first, middle or last) (withdrawn)

> **Withdrawn** (user's decision, 2026-12-15): the trash on one payment is gone. Money goes
> back with Refundacija avansa, any amount up to what is available, one АР referencing the
> last АП ([../../avansi.md](../../avansi.md) E-04). Kept for history; not run.

## In short

```
Sto 600 Ђ + Stolice 4 × 100 Е = 1.000 · buyer 20:012345678 on the advance
АП1 500 card (05.12.) ──► АП2 300 cash (10.12.) ──► АП3 200 wire (12.12.)
trash on one АП, before any delivery:
  a  first   АР povraćaj 500 card ── ref АП1 …-20
  b  middle  АР povraćaj 300 cash ── ref АП2 …-34 ──► КР signed
             then АР zatvaranje 700 ── ref АП3 …-45 (the tail) ──► ПП 1.000, cash 300
  c  last    АР povraćaj 200 wire ── ref АП3 …-45 (no bank account asked)
one payment only: case 4 (АП 700 → АР povraćaj 700 → КР)
UI: buyer's document prefilled from the advance, changeable, required
```

The trash icon on one АП (ADR-0029 "One payment back: the trash icon", "Buyer ID on Otkaži
avans and on the trash icon"); scenario E-04 in [../../avansi.md](../../avansi.md). Same
conventions as [case 1](../slucaj-1/README.md); split over two labels as in
[case 3](../slucaj-3/README.md). Each variant starts from the same three АП.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap1-zahtev.json](1-ap1-zahtev.json) | [1-ap1-odgovor.json](1-ap1-odgovor.json) | [1-ap1-stampa.txt](1-ap1-stampa.txt) | АП1 500 Card, 05.12. | – |
| 2 | [2-ap2-zahtev.json](2-ap2-zahtev.json) | [2-ap2-odgovor.json](2-ap2-odgovor.json) | [2-ap2-stampa.txt](2-ap2-stampa.txt) | АП2 300 Cash, 10.12. | АП1 `…-20` |
| 3 | [3-ap3-zahtev.json](3-ap3-zahtev.json) | [3-ap3-odgovor.json](3-ap3-odgovor.json) | [3-ap3-stampa.txt](3-ap3-stampa.txt) | АП3 200 Wire, 12.12. | АП2 `…-34` |
| a-4 | [a-4-ar-povracaj-zahtev.json](a-4-ar-povracaj-zahtev.json) | [a-4-ar-povracaj-odgovor.json](a-4-ar-povracaj-odgovor.json) | [a-4-ar-povracaj-stampa.txt](a-4-ar-povracaj-stampa.txt) | АР povraćaj 500 Card, 15.12. | АП1 `…-20` |
| b-4 | [b-4-ar-povracaj-zahtev.json](b-4-ar-povracaj-zahtev.json) | [b-4-ar-povracaj-odgovor.json](b-4-ar-povracaj-odgovor.json) | [b-4-ar-povracaj-stampa.txt](b-4-ar-povracaj-stampa.txt) | АР povraćaj 300 Cash, 15.12. | АП2 `…-34` |
| b-5 | [b-5-kr-zahtev.json](b-5-kr-zahtev.json) | [b-5-kr-odgovor.json](b-5-kr-odgovor.json) | [b-5-kr-stampa.txt](b-5-kr-stampa.txt) | КР of b-4, signed by the buyer | АР `…-60` |
| b-6 | [b-6-ar-zatvaranje-zahtev.json](b-6-ar-zatvaranje-zahtev.json) | [b-6-ar-zatvaranje-odgovor.json](b-6-ar-zatvaranje-odgovor.json) | not printed | АР zatvaranje 700, 20.12. | АП3 `…-45` |
| b-7 | [b-7-pp-zahtev.json](b-7-pp-zahtev.json) | [b-7-pp-odgovor.json](b-7-pp-odgovor.json) | [b-7-pp-stampa.txt](b-7-pp-stampa.txt) | ПП 1.000, right after the АР | АР `…-70` |
| c-4 | [c-4-ar-povracaj-zahtev.json](c-4-ar-povracaj-zahtev.json) | [c-4-ar-povracaj-odgovor.json](c-4-ar-povracaj-odgovor.json) | [c-4-ar-povracaj-stampa.txt](c-4-ar-povracaj-stampa.txt) | АР povraćaj 200 Wire, 15.12. | АП3 `…-45` |

The three variants are alternatives: each has the PFR number `…-60` for its АР, as it would
on a till where it is the next receipt.

## 1–3. Three АП

- The list is 60 % Ђ, 40 % Е; each АП is split by it: АП1 Ђ 300 + Е 200, АП2 Ђ 180 + Е 120,
  АП3 Ђ 120 + Е 80.
- Each references the one before (the tail). All carry `buyerId` `20:012345678`: the buyer
  gave the ID card on the first payment, so the chain has it.

## a. The first payment back

**On the till:** menu **Avansi** → the advance → trash on АП1 →
`Otkaži uplatu АП1 od 05.12.`: "Kupcu se vraća samo ova uplata, 500,00. Avans ostaje
otvoren sa 500,00." The document is prefilled (`Lična karta`, `012345678`, hint `· iz
avansa`) → **Otkaži uplatu i vrati 500,00**.

- АР povraćaj = АП1 in full: `10: Аванс (Ђ)` 300 + `11: Аванс (Е)` 200, Card 500.
- `referentDocumentNumber` / `referentDocumentDT` = АП1's `invoiceNumber` / `sdcDateTime`:
  the receipt refunded (*Обавезе* 2025-01 p. 25), **not** the tail АП3.
- `buyerId` `20:012345678`. No КР: the money goes back on the card terminal.
- After: АП1 `VRAĆENO`, the АР hangs under it; received 1.000, back 500, available 500. The
  tail is still АП3: a next АП or the closing АР references АП3 `…-45`.

## b. The middle payment back, then the closing

The same steps with the trash on АП2 (`Otkaži uplatu АП2 od 10.12.`, 300,00).

- **b-4** АР povraćaj = АП2 in full: Ђ 180 + Е 120, Cash 300, ref **АП2 `…-34`**, `buyerId`
  `20:012345678`. Printed for the buyer with `Враћена уплата: …-34`, the two remaining
  advances and `Остаје за уплату: 300,00`.
- **b-5** КР of b-4, signed by the buyer, kept by the cashier; the drawer opens.
- **b-6** On 20.12. the buyer takes the table and the chairs. АР zatvaranje 700 = what is left
  per label: Ђ 300 + 120 = **420**, Е 200 + 80 = **280**; payments Card 500 + Wire 200 (what
  the chain still holds per type). It references **АП3 `…-45`**, the tail: the refund of АП2
  did not move it. Not printed.
- **b-7** ПП 1.000 (Sto 600 Ђ, Stolice 4 × 100 Е), ref the АР `…-70`; pays Cash 300.
  Printed: `Плаћено авансом 700,00 · ПДВ на аванс 95,45 · За уплату 300,00`, the last АП
  `…-45`, both remaining advances and `Враћена уплата …-34: 300,00`.

## c. The last payment back

The trash on АП3 (`Otkaži uplatu АП3 od 12.12.`, 200,00, wire).

- АР povraćaj = АП3 in full: Ђ 120 + Е 80, **Wire** 200, ref АП3 `…-45`, `buyerId`
  `20:012345678`.
- No bank account is asked (user, 2026-12-14; no rule asks for it, the request has no such
  field: fiscal answer `payment-type-by-buyer.md`). The shop pays the wire with its own bank
  program; the till only issues and prints the АР.
- After: the advance stays open with 800. АП3 is still the tail (my call, as in a and b): the
  next АП or the closing АР references АП3 `…-45`, not the АР. To check on the sandbox.

## One payment only

A chain with one АП (canvas: Gotovina 700): the trash on it reads "Ovo je poslednja
uplata na avansu: vraća se 700,00 i avans se zatvara." The receipts are those of
[case 4](../slucaj-4/README.md): АР povraćaj 700 ref the АП, КР signed; the chain closes with
the articles `Otkazano`. The same as **Otkaži ceo avans** on that chain.

## What SUF sees (variant b)

| Receipt | Turnover | VAT Ђ | VAT Е |
|---|---|---|---|
| АП1 | +500,00 | +50,00 | +18,18 |
| АП2 | +300,00 | +30,00 | +10,91 |
| АП3 | +200,00 | +20,00 | +7,27 |
| АР povraćaj (АП2) | −300,00 | −30,00 | −10,91 |
| АР zatvaranje | −700,00 | −70,00 | −25,45 |
| ПП | +1.000,00 | +100,00 | +36,36 |
| **Total** | **1.000,00** | **100,00** | **36,36** |

Money: card 500, cash 300 in and 300 back, wire 200, cash 300 on the ПП.

## On the till (UI)

Canvas "ECRS Sale Screen Concepts": `S11-Avans-Otkazi-Uplatu`, `M-Avans-Otkazi-Uplatu`
(no buyer ID: blank), a chain (one payment, ID card on the advance).

The document in the dialog (ADR-0029, the entry rule of ADR-0025):

| The advance has | The cashier does | The dialog shows | Button |
|---|---|---|---|
| `20:012345678` | opens the trash | `Lična karta` · `012345678` · `Na računu povraćaja: ИД купца 20:012345678 · iz avansa` | on |
| `20:012345678` | picks `Pasoš` | the number is cleared · `Upiši broj dokumenta kupca koji prima novac.` | off |
| `20:012345678` | types `AB1234` | `ИД купца 23:AB1234 · promenjeno, u avansu je 20:012345678` | on |
| no buyer ID | opens the trash | type `Izaberi vrstu dokumenta` (blank), number empty · `Izaberi vrstu dokumenta i upiši broj.` | off, also for card |
| no buyer ID | `PIB`, `1012` | `PIB ima 9 cifara.` | off |
| any, wire payment | document valid | no account field | on |
| any | **Odustani**, then the trash again | the advance's document again, not what was typed | – |

The type is a native dropdown, the number a native text field (letters allowed).

## The test checks

- Each АР povraćaj references **the АП it refunds** (a → АП1, b → АП2, c → АП3), and repeats
  that АП's items per label, its payment type and its whole amount.
- The tail never moves: after a or b the closing АР (b-6) and any next АП reference АП3.
- Exactly one КР, only in b (cash). No КР for card (a) or wire (c).
- Every АР povraćaj has `buyerId`; with the document changed in the dialog, the АР has the new
  one and the chain keeps `20:012345678`.
- The closing АР holds what is left per label (420 / 280) and per type (Card 500 + Wire 200).
- The ПП prints `Враћена уплата …-34: 300,00`; SUF nets to 1.000,00 and VAT 100,00 + 36,36.
- Nothing goes to the PFR while the document is blank or invalid.
- After a delivery the trash is not offered and the core refuses the same request.
- On the sandbox: a refund whose `buyerId` differs from the АП's is accepted; after c, an АП
  referencing the refunded АП3 is accepted.
