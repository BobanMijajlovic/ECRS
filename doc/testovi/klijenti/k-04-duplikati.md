# K-04 Duplicates

A. Klijenti page · [all client tests](README.md)

One PIB is one client across 10, 12 and 14; the other types can't repeat the same type and number; each checked on the same, another and an inactive client ([README](README.md) "Every unique number: three duplicate checks"; [ADR-0021](../../adr/0021-payment-screen.md) "A saved client keeps its identity" (One PIB is one client), "Novi klijent from the search", "Klijenti"; [section](../../sekcije/klijenti.md) points 2, 4); boards `PC-Klijenti`, `Main`.

| Step | Result |
|---|---|
| **NOVI KLIJENT**, `10 · PIB`, PIB `101234569` | `Klijent sa ovim PIB-om već postoji. Nađi ga u listi klijenata.`; **SAČUVAJ** off |
| `12 · PIB + JBKJS`, PIB `101234569`, JBKJS `12345` | the same message |
| `14 · PIB gazdinstva`, `101234569` | the same message |
| `10 · PIB`, `102345675` (OŠ „Vuk Karadžić“, saved as 12) | the same message |
| `10 · PIB`, `107654324` (Marković, saved as 14) | the same message |
| `12`, PIB `102345675`, JBKJS `54321` | the same message: the PIB decides, not the JBKJS |
| `10 · PIB`, `106543219` (Agro Bačka, inactive) | the same message: an inactive client keeps its PIB |
| `12`, PIB `106543219`, JBKJS `12345`; then `14`, `106543219` | the same message both times: inactive, under any PIB type |
| `16 · BPG`, `712345678901` | `Klijent sa ovim dokumentom već postoji. Nađi ga u listi klijenata.`; off |
| `20 · Lična karta`, `712345678901`, Ime i prezime `Petar Nikolić` | no message; **SAČUVAJ** on: another type is another document |
| `30 · Strani pasoš`, `C01X00T47` | `Klijent sa ovim dokumentom već postoji. Nađi ga u listi klijenata.` |
| `31 · Diplomatska legitimacija`, `C01X00T47`, Ime i prezime `Hans Müller` | no message; on |
| **NAZAD** | the list again; nothing saved |
| open `Poljoprivredno gazdinstvo Marković` (14), `Vrsta dokumenta` → `10 · PIB` | PIB `107654324` kept, no message: its own PIB is not a duplicate; **SAČUVAJ** on |
| `12 · PIB + JBKJS`, JBKJS `12345` | still no PIB message; **SAČUVAJ** on |
| **NAZAD** | nothing saved; still `14 · PIB 107654324` |
| open `Hans Müller`, Dodatno `ambasada Austrije` | **SAČUVAJ** on: its own number is not a duplicate |
| switch `Aktivan` off, **SAČUVAJ** | `Hans Müller` greyed, `neaktivan` |
| **NOVI KLIJENT**, `30 · Strani pasoš`, `C01X00T47`, Ime i prezime `Hans Müller` | `Klijent sa ovim dokumentom već postoji. Nađi ga u listi klijenata.`; **SAČUVAJ** off: an inactive client keeps its document |
| Naplata, **KUPAC**, **TRAŽI KLIJENTA**, ＋, PIB `103456781` | `Klijent sa ovim PIB-om već postoji. Nađi ga u listi klijenata.`; **SAČUVAJ KLIJENTA** off |
| PIB `106543219` (Agro Bačka, inactive and not offered in the search) | the same message |
| **KORP. KARTICA**, **+ Dodaj klijenta**, PIB `107654324` | the same message |
