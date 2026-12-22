# P-20 Advances from the sale screen and the Avansi menu

C. Receipt kind · [all sale tests](README.md)

- The sale screen has no `Promet | Avans` switch: a receipt made on Prodaja is always a
  sale. Advances are issued only in the **Avansi** menu (ADR-0029).
- The main menu has **Avansi** after Prodaja (PC: left rail; phone: bottom bar, between
  Prodaja and Dokumenti). It opens the advance list.
- Prodaja has no **Pozovi avans** (removed; user's decision, 2026-12-07): a payment or a
  pickup on an existing advance starts from the advance picked in Avansi.
- In Avansi, **+ NOVI AVANS** opens the sale screen as a new advance: the header reads
  `AVANS · novi avans` (green), the green strip with `Iznos avansa` shows, and the print button
  reads `ŠTAMPAJ AVANS`. `Nazad u Avanse` leaves it.
- Avans with `Iznos avansa` 500 and an empty cart: `Naplati` opens Naplata with
  `Preostalo 500,00` in the last row. Avans with no amount and an empty cart:
  `Unesi iznos avansa ili dodaj artikle`.
- Naplata of an advance has the same payment choice as ordinary Naplata: `KARTICA` and
  `GOTOVINA` on the right, `INSTANT`, `ČEK`, `PRENOS`, `VAUČER`, `DRUGO` on the left; `KORP. KARTICA` and `BEZ NAKNADE` are not shown here. Every type has the date (`UPLAĆENO`) on the Avans card
  (the date rules: [avansi.md](../avansi.md) H-01a to H-01d).
- **Nova uplata** on an existing advance offers every payment type: four buttons,
  `Prenos na račun` (first and selected when the dialog opens, so `Uplaćeno dana` shows),
  `Platna kartica`, `Ček`, `Gotovina`, and `Ostalo ▾` with `Instant plaćanje`, `Vaučer`,
  `Drugo bezgotovinsko`. A type picked from `Ostalo` shows its name on that button
  (`Vaučer ▾`); a tap on one of the four closes the list. Phone: `Virman`, `Kartica`, `Ček`,
  `Gotovina`, with `Ostalo ▾` on the row below.
- **+ NOVI AVANS** has **Veži za** (`Novi avans` by default, or an open chain of this
  till); the chain view has **Dodaj artikle**. Articles added to an existing advance:
  [P-22](p-22-artikli-na-postojeci-avans.md).
- **Paid less than the advance** (user's decision, 2026-12-08): `Iznos avansa` 1.000,
  `PRENOS` 300 → `Preostalo 700,00` and `ŠTAMPAJ AVANS` on (dark green); it issues the АП
  for 300,00 (`Avans izdat · … · 300,00 RSD`). With no payment entered it stays off.
- The same on a receipt: total 1.000, `KARTICA` 300 → `ŠTAMPAJ RAČUN` stays off until
  `Preostalo` is 0.
- After `ŠTAMPAJ AVANS` the screen is back on an ordinary sale.
- The screen never shows the codes АП, АР, ПП (ADR-0029).
