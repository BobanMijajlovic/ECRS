# K-03 Formats and checks

A. Klijenti page · [all client tests](README.md)

The number by its type, the PIB and matični broj check digits, Dodatno and card numbers ([ADR-0021](../../adr/0021-payment-screen.md) "Formats", "Client form by type", "Klijenti"; [ADR-0025](../../adr/0025-refunds-returns-and-exchanges.md) codebook; [section](../../sekcije/klijenti.md) points 2, 6); boards `PC-Klijenti`, `Main`. A message stands under its field, the field red; **SAČUVAJ** stays off while any is shown.

| Step | Result |
|---|---|
| **NOVI KLIJENT**, `10 · PIB`, PIB `12345` | `PIB ima 9 cifara.` |
| PIB `101234567` | `PIB nije ispravan: proveri cifre.` (ISO 7064 MOD 11,10) |
| PIB `109876541`, Naziv firme `Test d.o.o.` | no message; **SAČUVAJ** on |
| Matični broj `1234` | `Matični broj ima 8 cifara.`; off |
| Matični broj `20123451` | `Matični broj nije ispravan: proveri cifre.` (mod 11); off |
| Matični broj `21987653` | no message; on |
| Matični broj cleared | on: the matični broj is optional |
| `12 · PIB + JBKJS`, PIB `111222339`, JBKJS `1234` | `JBKJS ima 5 cifara.`; off |
| JBKJS `12345`, Naziv ustanove `Dom zdravlja` | on; the document is `111222339:12345` (sent as `12:111222339:12345`) |
| PIB `101234567`, JBKJS `12345` | `PIB nije ispravan: proveri cifre.` |
| `14 · PIB gazdinstva`, `101234567` | `PIB nije ispravan: proveri cifre.` (14 is checked like 10) |
| `16 · BPG`, `71234567890` (11 digits) | `BPG ima 12 cifara.`; off |
| BPG `712345678902`, Nosilac gazdinstva `Jovan Perić` | on (12 digits; BPG has no check digit) |
| BPG, Matični broj `20123451` | `Matični broj nije ispravan: proveri cifre.` (16 has the matični broj) |
| `20 · Lična karta`, type `12AB34` | the field shows `1234`: letters are not taken |
| `0023456`, Ime i prezime `Ana Perić` | on: no fixed length, a leading zero kept |
| `30 · Strani pasoš`, `c01x00t48` | shown `C01X00T48` (letters upper case) |
| type `C01X-00T48` | the field shows `C01X00T48`: only letters and digits |
| 21 letters and digits | up to 20: the 21st is not taken |
| Dodatno, 60 characters | only the first 50 are kept |
| `10 · PIB`, **+ DODAJ KARTICU**, `Broj kartice` `NS-12` | only `12` is taken: the card number is digits only |
| `86000000000171` (14 digits) | `8600000000017`: up to 13 digits (an EAN-13 fits) |
