# P-08 Promet bez naknade

A. Naplata · [all sale tests](README.md)

Goods given without payment that VAT law treats as a sale (technical guide §9.7; ADR-0021).
Design `S11-Naplata-BezNaknade`. Receipt: `Hleb beli 500 g` × 1, `Banane` 1 kg (239,98).

| Step | Result |
|---|---|
| `Naplati`, **BEZ NAKNADE** | warning `Promet bez naknade`: `Ceo račun ide bez naknade…`, `Posle NASTAVI račun se odmah štampa i zatvara.`, `Iznos 239,98 RSD`, the VAT; **OTKAŽI** (red, focused) and **NASTAVI** |
| **OTKAŽI** | the warning closes; Naplata unchanged, no payment added |
| **BEZ NAKNADE**, **NASTAVI** | the receipt is printed; back on an empty sale; `Račun bez naknade izdat` |
| the request | Promet Prodaja; items `00: Hleb beli 500 g`, `00: Banane`, full prices and labels; one payment `Other` (Drugo bezgotovinsko) 239,98 |
| the print | `00:` before each item name; `Други безготовински начин плаћања 239,98`; VAT table as usual; `Промет без накнаде` below `КРАЈ ФИСКАЛНОГ РАЧУНА` |
| Naplata with `Gotovina 100` already entered, **BEZ NAKNADE** | the warning adds `Unete uplate se poništavaju.`; **NASTAVI** issues the whole 239,98 without payment, the Gotovina 100 is not on the receipt |
| Naplata of an advance, or of a receipt from an advance | **BEZ NAKNADE** is not shown |
| Presek stanja | the receipt is on the line `Bez naknade` (amount, VAT, cashier), not under Drugo bezgotovinsko |
