# P-10 PLU and quantity × PLU

B. Articles on the receipt · [all sale tests](README.md)

Empty receipt:

| Keys | Receipt | Message |
|---|---|---|
| `PLU` (nothing typed) | empty | `Unesi šifru artikla pa PLU` (red) |
| `1001` `PLU` | Hleb beli 500 g 1 kom 79,99 | none |
| `3` `×` `1001` `PLU` | Hleb beli 500 g **4 kom** 319,96 (same line) | none |
| `1` `,` `2` `5` `×` `2001` `PLU` | + Banane 1,25 kg 199,99 | none |
| `1` `,` `5` `×` `1001` `PLU` | unchanged | `Hleb beli 500 g se prodaje na komad` (red) |
| `9999` `PLU` | unchanged | `PLU 9999 ne postoji` (red) |

- An added article shows no message; the line in the receipt is enough (user's decision,
  2026-12-08). Only errors show a message (red).
- Total after these steps: 519,95.
- `C` clears the number being typed (the display shows `0`); the receipt is not touched.
- After a red message the typed number is cleared.
