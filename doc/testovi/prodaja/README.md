# Testovi: sale screen (Prodaja, Naplata)

UI scenarios of the sale screen and the payment screen (ADR-0003, ADR-0012, ADR-0021,
ADR-0026, ADR-0027). Each one says what the cashier taps, what the screen shows and what the
ESIR core sends. Design: `Main` (Srednji 1366×768, checked at 1280×800; Mali 1024×768) on the "ECRS Sale
Screen Concepts" canvas, tab Prodaja.

Articles used (the catalog of the design):

| PLU | Article | Price | Unit | Label |
|---|---|---|---|---|
| 1001 | Hleb beli 500 g | 79,99 | kom | Е |
| 2001 | Banane | 159,99 | kg | Ђ |
| 3001 | Mleko 2,8% 1 l | 159,99 | kom | Е |

Keys: `PLU` (in Naplata `GOTOVINA`, with `KARTICA` and `OSTALO` above), `C`, `×`, `,`, digits. A payment shows only in the payment card, never as a message by the keypad. Messages are quoted as the screen
shows them.

| Part | Test | What it checks |
|---|---|---|
| A. Naplata | [P-01](p-01-brza-gotovina.md) | Cash: typed amounts add up in one row, change |
|  | [P-02](p-02-iznos-pa-vrsta.md) | Amount first, then the payment type; empty means the whole rest |
|  | [P-03](p-03-kusur-samo-gotovina.md) | Only cash can be more than the rest |
|  | [P-04](p-04-jedan-red-po-vrsti.md) | One payment per type |
|  | [P-05](p-05-stampaj-kad-je-placeno.md) | ŠTAMPAJ RAČUN only when paid |
|  | [P-06](p-06-povratak-u-prodaju.md) | Back to the sale drops the payments |
|  | [P-07](p-07-kupac-pib-jmbg.md) | Buyer: document type and number on the KUPAC key |
|  | [P-08](p-08-bez-naknade.md) | Promet bez naknade: a warning, the whole receipt (payments dropped), `00:` and Drugo bezgotovinsko |
|  | [P-09](p-09-vaucer.md) | Vaučer: only the type and the amount; a single-purpose voucher sold alone, one rate; corporate card |
| B. Articles on the receipt | [P-10](p-10-plu-i-kolicina.md) | PLU and quantity × PLU |
|  | [P-11](p-11-isti-artikal-jedan-red.md) | The same article is one line |
|  | [P-12](p-12-izmena-stavke-granice.md) | Line edit: limits |
|  | [P-13](p-13-prazan-racun.md) | An empty receipt cannot be paid |
| C. Receipt kind | [P-20](p-20-promet-avans.md) | Advances from the sale screen and the Avansi menu |
|  | [P-21](p-21-napomena-na-avansu.md) | A note on the advance, written before it is issued |
|  | [P-22](p-22-artikli-na-postojeci-avans.md) | Articles added to an existing advance (withdrawn, 2026-12-07) |
|  | [P-23](p-23-ukloni-artikal-sa-avansa.md) | An article removed from an advance: no receipt, the money stays, at least one article |
|  | [P-24](p-24-isporuka-robe.md) | Račun from the advance: a receipt with all the advance's articles, pay the rest, what to do with the rest of the advance |

The canvas mock checks P-02 to P-07, P-10, P-11 (weighed), P-12, P-13, P-20 and P-21 on `Main`.
Not checked: P-11 with a discounted line (the design merges it), the JMBG check digit (P-07).
