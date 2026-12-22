# Case 5: advance 1.000 for 100 kg; only 80 kg delivered; 200 back, 800 sold

## In short

```
Brašno 100 kg × 10 Ђ · advance 1.000 · 80 kg delivered · excess 200 back in cash
АП 1.000 ──► АР povraćaj 200 (buyer ID) ──► КР ──► АР zatvaranje 800 ──► ПП 80 kg = 800 (pays 0)
ref:  ПП …-63 → АР …-62 → АР …-60 → АП …-20 ;  КР …-61 → АР …-60
SUF 800,00 · VAT 133,34 (see Rounding) · till +1.000 − 200 = 800
```

Same conventions as [case 1](../slucaj-1/README.md); scenario E-05 in
[../../avansi.md](../../avansi.md), ADR-0029 ("Excess / cancelled order") and ADR-0025.

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap-zahtev.json](1-ap-zahtev.json) | [1-ap-odgovor.json](1-ap-odgovor.json) | [1-ap-stampa.txt](1-ap-stampa.txt) | АП 1.000, 05.12. | – |
| 2 | [2-ar-povracaj-zahtev.json](2-ar-povracaj-zahtev.json) | [2-ar-povracaj-odgovor.json](2-ar-povracaj-odgovor.json) | [2-ar-povracaj-stampa.txt](2-ar-povracaj-stampa.txt) | АР povraćaj 200, 20.12. | АП `…-20` |
| 3 | [3-kr-zahtev.json](3-kr-zahtev.json) | [3-kr-odgovor.json](3-kr-odgovor.json) | [3-kr-stampa.txt](3-kr-stampa.txt) | КР | АР `…-60` |
| 4 | [4-ar-zatvaranje-zahtev.json](4-ar-zatvaranje-zahtev.json) | [4-ar-zatvaranje-odgovor.json](4-ar-zatvaranje-odgovor.json) | not printed | АР zatvaranje 800 | АР `…-60` (provisional, PURS 26) |
| 5 | [5-pp-zahtev.json](5-pp-zahtev.json) | [5-pp-odgovor.json](5-pp-odgovor.json) | [5-pp-stampa.txt](5-pp-stampa.txt) | ПП 80 kg = 800 | АР `…-62` |

## 1. АП 1.000

Cart "Brašno /kg" 100 × 10,00 Ђ; the advance covers it all. `10: Аванс (Ђ)` 1.000, VAT 166,67.
The advance: available Ђ 1.000, article Brašno 100 kg at 10,00.

## Day of delivery: the cashier

1. `Vrsta računa` → **Račun po avansu** → the advance; "Brašno /kg 100 × 10,00" comes into the cart.
2. Changes the quantity to **80** (less than on the chain: allowed; more, or another price,
   needs the price-change permission).
3. Payment screen: `Avans …-<first АП> −1.000,00 · Za uplatu 0,00 · Višak avansa 200,00 → vrati
   kupcu`, `Vraća se: Gotovina 200,00` (the АП was cash: nothing to choose), buyer ID.
4. Needs the refund permission (or a manager PIN, E-03). **ŠTAMPAJ RAČUN** issues 2 → 3 → 4 → 5
   in that order; the drawer opens for the 200.

## 2–3. The excess back first: АР povraćaj 200 + КР

- АР ref the АП (the tail), `buyerId 20:012345678`, `10: Аванс (Ђ)` 200, Cash 200.
- Printed for the buyer, with ordered / delivered / `Враћено купцу 200,00` below the end line.
- КР (`invoiceType 2`) ref the АР, same buyer, items and payment; signed by the buyer, kept in the
  till. Had the АП been paid by card, the 200 would go back only to the card: no КР, buyer
  ID not required (E-06).
- **Why first:** the ПП cannot give "change" out of an advance, and after the ПП the chain is
  closed, so the refund would have nothing to reference.

## 4. АР zatvaranje 800

- Ref the **АР povraćaj** `…-60`, the chain's tail (PURS help case 4; PURS question 26).
- `10: Аванс (Ђ)` 800, no buyer ID, payment provisional Cash 800 (PURS 24). Not printed.

## 5. ПП 80 kg

- Ref АР zatvaranje `…-62`. Brašno 80 × 10,00 = 800 Ђ. Payment **0** (provisional, PURS 24).
- Printed below the end line: `Плаћено авансом 800,00 · ПДВ на аванс 133,33 · За уплату 0,00`,
  the last АП (mandatory), `Уплаћен аванс 1.000,00`, `Враћен вишак 200,00`, chain closed.

## What SUF sees

| Receipt | Turnover | VAT Ђ |
|---|---|---|
| АП | +1.000,00 | +166,67 |
| АР povraćaj | −200,00 | −33,33 |
| АР zatvaranje | −800,00 | −133,33 |
| ПП | +800,00 | +133,33 |
| **Total** | **800,00** | **133,34** |

Money in the till: +1.000 on 05.12., −200 on 20.12. = 800 = the goods.

### Rounding

The PFR rounds VAT per receipt: 166,67 − 33,33 − 133,33 + 133,33 = **133,34**, while 800 / 6 =
133,33. The 0,01 comes from splitting 1.000 (VAT 166,666…) into 200 + 800 on two receipts. Every
receipt is correct on its own; the difference is in the PFR's rounding and the ESIR cannot avoid
it. The test expects 133,34 in the SUF sum.

## The test checks

- Order АР povraćaj → КР → АР zatvaranje → ПП; never the ПП first.
- АР povraćaj: ref the АП, buyer ID, 200; АР zatvaranje: ref the АР povraćaj, no buyer ID, 800.
- Povraćaj + zatvaranje = 1.000 = everything received on the chain.
- ПП: 80 kg, 800, payment 0; chain `closed`.
- Without a buyer ID in cash: `BUYER_ID_REQUIRED`, nothing sent (not even the closing АР).
- Presek that day: `Vraćeni avansi 200,00`, `Prodaja robe 800,00`, cash −200,00.
