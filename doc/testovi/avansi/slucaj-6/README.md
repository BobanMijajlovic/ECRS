# Case 6: two advances, one by card and one in cash; 600 delivered, 400 back

## In short

```
Brašno 100 kg × 10 Ђ · АП1 500 card + АП2 500 cash · 60 kg delivered · 400 back, cashier picks cash
back only to card or cash (what was paid), never another type
АП1 500 (Card) ──► АП2 500 (Cash) ──► АР povraćaj 400 (Cash, buyer ID) ──► КР
                 ──► АР zatvaranje 600 (Card 500 + Cash 100) ──► ПП 60 kg = 600 (pays 0)
ref:  ПП …-63 → АР …-62 → АР …-60 → АП2 …-34 → АП1 …-20 ;  КР …-61 → АР …-60
SUF 600,00 · VAT 99,99 (rounding, as in case 5) · card +500 · cash +500 − 400
```

Same conventions as [case 1](../slucaj-1/README.md); refunds as in [case 5](../slucaj-5/README.md);
ADR-0029 ("Advance larger than the goods", "Payment of a closing АР") and ADR-0025 ("How the
money goes back").

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap1-zahtev.json](1-ap1-zahtev.json) | [1-ap1-odgovor.json](1-ap1-odgovor.json) | [1-ap1-stampa.txt](1-ap1-stampa.txt) | АП1 500 Card, 05.12. | – |
| 2 | [2-ap2-zahtev.json](2-ap2-zahtev.json) | [2-ap2-odgovor.json](2-ap2-odgovor.json) | [2-ap2-stampa.txt](2-ap2-stampa.txt) | АП2 500 Cash, 10.12. | АП1 `…-20` |
| 3 | [3-ar-povracaj-zahtev.json](3-ar-povracaj-zahtev.json) | [3-ar-povracaj-odgovor.json](3-ar-povracaj-odgovor.json) | [3-ar-povracaj-stampa.txt](3-ar-povracaj-stampa.txt) | АР povraćaj 400 Cash, 20.12. | АП2 `…-34` |
| 4 | [4-kr-zahtev.json](4-kr-zahtev.json) | [4-kr-odgovor.json](4-kr-odgovor.json) | [4-kr-stampa.txt](4-kr-stampa.txt) | КР | АР `…-60` |
| 5 | [5-ar-zatvaranje-zahtev.json](5-ar-zatvaranje-zahtev.json) | [5-ar-zatvaranje-odgovor.json](5-ar-zatvaranje-odgovor.json) | not printed | АР zatvaranje 600 | АР `…-60` |
| 6 | [6-pp-zahtev.json](6-pp-zahtev.json) | [6-pp-odgovor.json](6-pp-odgovor.json) | [6-pp-stampa.txt](6-pp-stampa.txt) | ПП 60 kg = 600 | АР `…-62` |

Variant, the 400 back to the card: [v-kartica-3-ar-povracaj-zahtev.json](v-kartica-3-ar-povracaj-zahtev.json)
(response [v-kartica-3-ar-povracaj-odgovor.json](v-kartica-3-ar-povracaj-odgovor.json), printed
[v-kartica-3-ar-povracaj-stampa.txt](v-kartica-3-ar-povracaj-stampa.txt), no КР),
[v-kartica-5-ar-zatvaranje-zahtev.json](v-kartica-5-ar-zatvaranje-zahtev.json) (not printed).

## 1–2. Two advances, two payment types

- АП1 500 by card (`paymentType 2`), АП2 500 in cash (`paymentType 1`), АП2 ref АП1.
- The chain keeps the money per payment type: **Card 500 · Cash 500**. The printed АП2 lists
  both advances with their payment type.

## Day of delivery: how the money goes back

```
Višak avansa za povraćaj:   400,00
Uplaćeno na avansu:   Kartica 500,00 (АП1) · Gotovina 500,00 (АП2)

(•) Prvo gotovina   vraća: Gotovina 400,00   ostaje: Kartica 500,00 · Gotovina 100,00
( ) Prvo kartica    vraća: Kartica 400,00    ostaje: Kartica 100,00 · Gotovina 500,00
```

- Only the types the customer paid with are offered, one row each with the whole result;
  no dropdown of payment types, nothing typed (ADR-0025, ADR-0029, decided 2026-12-05).
  Gotovina first by default. Here 400 fits in either type, so only one type is used; when it
  does not, see [case 7](../slucaj-7/README.md).
- Cash: buyer ID, КР for the signature, the drawer opens. Card: the cashier refunds on the
  terminal (we don't drive it), no buyer ID required, no КР.

## 3–4. АР povraćaj 400 in cash + КР

- Ref АП2 (the tail), `buyerId 20:012345678`, `10: Аванс (Ђ)` 400, Cash 400.
- КР ref the АР, signed, kept in the till.

## 5. АР zatvaranje 600: what is left per payment type

- Received: Card 500, Cash 500. Refunded: Cash 400. Left: **Card 500, Cash 100**.
- Taken in the order the money came in (АП1 first): `[{ 500, Card }, { 100, Cash }]`.
- Ref the АР povraćaj `…-60` (the tail, PURS help case 4; PURS 26). Provisional until PURS 24.

## 6. ПП 60 kg

- Ref АР zatvaranje. Brašno 60 × 10,00 = 600, payment 0 (provisional, PURS 24).
- Printed below the end line: `Плаћено авансом 600,00 · ПДВ на аванс 100,00 · За уплату 0,00`,
  the last АП `…-34` (mandatory), the advance received by type, the excess returned.

## Variant: the 400 back to the card

| # | Changes |
|---|---|
| 3 | АР povraćaj: `[{ 400, Card }]`, no `buyerId` (optional for card) |
| 4 | no КР |
| 5 | АР zatvaranje: left Card 100, Cash 500 → `[{ 100, Card }, { 500, Cash }]`, ref the АР povraćaj |
| 6 | ПП unchanged |

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП1 | +500,00 | +83,33 |
| АП2 | +500,00 | +83,33 |
| АР povraćaj | −400,00 | −66,67 |
| АР zatvaranje | −600,00 | −100,00 |
| ПП | +600,00 | +100,00 |
| **Total** | **600,00** | **99,99** |

600 / 6 = 100,00; the 0,01 comes from the PFR rounding each receipt (see case 5, "Rounding").

## The test checks

- The refund screen shows Card 500 (АП1) and Cash 500 (АП2) and offers exactly two rows,
  "Prvo gotovina" (default) and "Prvo kartica"; no other payment type can be chosen, and
  `advance.refund` with any other type → `REFUND_PAYMENT_TYPE_NOT_PAID`.
- Cash refund: buyer ID required, КР printed; card refund: neither.
- АР zatvaranje payments = what is left per type, in the order received: Card 500 + Cash 100
  (cash refund) or Card 100 + Cash 500 (card refund).
- ПП: 60 kg, 600, payment 0; chain `closed`.
- Presek that day: `Vraćeni avansi 400,00` (cash −400 or card −400), `Prodaja robe 600,00`.
