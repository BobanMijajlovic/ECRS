# Case 7: card 500 + cash 500 in advance; only 400 delivered; 600 back, one type in full

## In short

```
Brašno 100 kg × 10 Ђ · АП1 500 card + АП2 500 cash · 40 kg delivered · 600 back
cashier picks which type goes back first; no free split
  "Prvo gotovina": back Cash 500 + Card 100 · Card 400 stays   ← this folder
  "Prvo kartica":  back Card 500 + Cash 100 · Cash 400 stays   ← v-kartica-*
АП1 ──► АП2 ──► АР povraćaj 600 (two payment types, buyer ID) ──► КР ──► АР zatvaranje 400 ──► ПП 400 (pays 0)
SUF 400,00 · VAT 66,66 (rounding, as in case 5)
```

Same conventions as [case 1](../slucaj-1/README.md); refunds as in [case 5](../slucaj-5/README.md)
and [case 6](../slucaj-6/README.md); ADR-0029 ("How the money goes back", "Payment of a closing
АР").

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap1-zahtev.json](1-ap1-zahtev.json) | [1-ap1-odgovor.json](1-ap1-odgovor.json) | [1-ap1-stampa.txt](1-ap1-stampa.txt) | АП1 500 Card, 05.12. | – |
| 2 | [2-ap2-zahtev.json](2-ap2-zahtev.json) | [2-ap2-odgovor.json](2-ap2-odgovor.json) | [2-ap2-stampa.txt](2-ap2-stampa.txt) | АП2 500 Cash, 10.12. | АП1 `…-20` |
| 3 | [3-ar-povracaj-zahtev.json](3-ar-povracaj-zahtev.json) | [3-ar-povracaj-odgovor.json](3-ar-povracaj-odgovor.json) | [3-ar-povracaj-stampa.txt](3-ar-povracaj-stampa.txt) | АР povraćaj 600: Cash 500 + Card 100 | АП2 `…-34` |
| 4 | [4-kr-zahtev.json](4-kr-zahtev.json) | [4-kr-odgovor.json](4-kr-odgovor.json) | [4-kr-stampa.txt](4-kr-stampa.txt) | КР | АР `…-60` |
| 5 | [5-ar-zatvaranje-zahtev.json](5-ar-zatvaranje-zahtev.json) | [5-ar-zatvaranje-odgovor.json](5-ar-zatvaranje-odgovor.json) | not printed | АР zatvaranje 400: Card 400 | АР `…-60` |
| 6 | [6-pp-zahtev.json](6-pp-zahtev.json) | [6-pp-odgovor.json](6-pp-odgovor.json) | [6-pp-stampa.txt](6-pp-stampa.txt) | ПП 40 kg = 400 | АР `…-62` |

Variant "Prvo kartica": [v-kartica-3-ar-povracaj-zahtev.json](v-kartica-3-ar-povracaj-zahtev.json)
(printed [v-kartica-3-ar-povracaj-stampa.txt](v-kartica-3-ar-povracaj-stampa.txt)),
[v-kartica-4-kr-zahtev.json](v-kartica-4-kr-zahtev.json) (printed
[v-kartica-4-kr-stampa.txt](v-kartica-4-kr-stampa.txt): the cash part of 100 needs the КР),
[v-kartica-5-ar-zatvaranje-zahtev.json](v-kartica-5-ar-zatvaranje-zahtev.json) (not printed).
The responses of the variant are those of the main path with the same numbers
(`v-kartica-*-odgovor.json`).

## The refund screen

```
Višak avansa za povraćaj:   600,00
Uplaćeno na avansu:   Kartica 500,00 (АП1) · Gotovina 500,00 (АП2)

(•) Prvo gotovina   vraća: Gotovina 500,00 + Kartica 100,00   ostaje: Kartica 400,00
( ) Prvo kartica    vraća: Kartica 500,00 + Gotovina 100,00   ostaje: Gotovina 400,00

ID kupca: [20: ___________]   (potreban: deo se vraća u gotovini)
```

- Only the types the customer paid with appear (E-06); a type the chain didn't receive is
  never offered.
- Two choices, nothing to type: the first type goes back in full (up to the excess), the rest
  from the other. No free split, and never more per type than the chain received in it
  (user's decision, 2026-12-05).
- "Prvo gotovina" is the default (cash first, as ADR-0025).
- Both choices have a cash part here, so both need the buyer ID and a КР.
- The card part is refunded by the cashier on the terminal (we don't drive it).

## 3–4. АР povraćaj 600 with two payment types + КР

- **One** АР, ref АП2 (the tail), `buyerId 20:012345678`, `10: Аванс (Ђ)` 600,
  `payment [{ 500, Cash }, { 100, Card }]`.
- КР (`invoiceType 2`) ref the АР, same buyer, items and both payments; signed, kept.
- Printed below the end line: ordered / delivered, `Враћено купцу 600,00 (готовина 500,00 ·
  картица 100,00)`.

## 5. АР zatvaranje 400

- Left on the chain: Card 400, Cash 0 → `[{ 400, Card }]`. Ref the АР povraćaj (the tail).
- Variant "Prvo kartica": left Cash 400 → `[{ 400, Cash }]`.

## 6. ПП 40 kg

- Ref АР zatvaranje. Brašno 40 × 10,00 = 400, payment 0 (provisional, PURS 24).
- Printed: `Плаћено авансом 400,00 · ПДВ на аванс 66,67 · За уплату 0,00`, the last АП,
  received and returned by type.

## Variant "Prvo kartica"

| # | Changes |
|---|---|
| 3 | АР povraćaj `[{ 500, Card }, { 100, Cash }]`, buyer ID still required (100 in cash) |
| 4 | КР with the same two payments |
| 5 | АР zatvaranje `[{ 400, Cash }]` |
| 6 | ПП unchanged |

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП1 | +500,00 | +83,33 |
| АП2 | +500,00 | +83,33 |
| АР povraćaj | −600,00 | −100,00 |
| АР zatvaranje | −400,00 | −66,67 |
| ПП | +400,00 | +66,67 |
| **Total** | **400,00** | **66,66** |

400 / 6 = 66,67; the 0,01 is the PFR rounding each receipt (case 5, "Rounding").

## The test checks

- The screen offers exactly two choices, no amount fields; default "Prvo gotovina".
- `advance.refund { firstPaymentType: Cash }` → АР payments Cash 500 + Card 100;
  `{ firstPaymentType: Card }` → Card 500 + Cash 100. A refund larger than the chain received in
  total → `ADVANCE_EXCEEDS_AVAILABLE`; `firstPaymentType` of a type the chain didn't receive
  (e.g. Check) → `REFUND_PAYMENT_TYPE_NOT_PAID`, nothing sent.
- Any cash part: buyer ID required (`BUYER_ID_REQUIRED` without it), КР printed with the same
  payments.
- АР zatvaranje = what is left: Card 400 (or Cash 400 in the variant).
- ПП: 40 kg, 400, payment 0; chain `closed`.
- Presek that day: `Vraćeni avansi 600,00` (cash −500, card −100, or the reverse),
  `Prodaja robe 400,00`.
