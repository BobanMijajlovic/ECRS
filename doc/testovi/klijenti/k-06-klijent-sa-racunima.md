# K-06 A client with receipts

A. Klijenti page · [all client tests](README.md)

A client with receipts has the same locks as any saved client (K-05): the number fixed, the type only among 10, 12 and 14; the name and the matični broj of 10, 12, 14 and 16 change, and receipts already issued keep their own buyer ID and name; it is never deleted, only turned off ([ADR-0021](../../adr/0021-payment-screen.md) "A saved client keeps its identity", "A client is deleted only if it was added on this till and no receipt carries it", "Klijenti"; PLANNING 35, 37; matični broj editable, user's decision 2026-12-13; [section](../../sekcije/klijenti.md) points 4, 7); board `PC-Klijenti`.

| Step | Result |
|---|---|
| open `Prevoz Jović d.o.o.` | card `Firma`; `PIB` `101234569` read-only (no field to type in); `Matični broj` `20123450` and `Naziv firme *` `Prevoz Jović d.o.o.` editable; `Vrsta dokumenta` a button; no line on the form (no `Klijent ima izdate račune…`, no `Na računu: …`); no `Brisanje klijenta` card (K-12) |
| tap `Vrsta dokumenta` | `10`, `12`, `14` open; the others greyed with `Sačuvan klijent menja vrstu samo između 10, 12 i 14.` (`11`, `15`: `JMBG se ne čuva — upiši ga na računu.`): the same as without receipts |
| `12 · PIB + JBKJS` | card `Budžetski korisnik`; PIB `101234569` kept, read-only, no PIB message (its own PIB); `JBKJS *` empty, red, with `JBKJS ima 5 cifara.`; `Naziv ustanove *` `Prevoz Jović d.o.o.` editable; **SAČUVAJ** off |
| JBKJS `12345` | **SAČUVAJ** on; no line under the card |
| `14 · PIB gazdinstva` | card `Poljoprivredno gazdinstvo`; `PIB gazdinstva` `101234569` read-only; JBKJS gone; `Matični broj` `20123450` kept, editable |
| `10 · PIB` | as saved; **SAČUVAJ** off (nothing changed) |
| Matični broj `20123451` | `Matični broj nije ispravan: proveri cifre.`; **SAČUVAJ** off |
| Matični broj `21987653` | **SAČUVAJ** on: the matični broj changes with receipts too |
| Matični broj back to `20123450` | **SAČUVAJ** off (nothing changed) |
| **+ DODAJ RAČUN**, `170-555777-16`, **POTVRDI** | the account added: accounts stay editable |
| tap the card `6666666`, `Aktivna` off, **SAČUVAJ** (the dialog); **+ DODAJ KARTICU** `8600000000017`, **POTVRDI** | both allowed: cards are added and blocked (K-13) |
| tap `Aktivan` in the header twice | off, then on again: the switch stays editable, no line under it |
| Naziv firme `Prevoz Jović i sinovi d.o.o.`, **SAČUVAJ** | `Sačuvano: Prevoz Jović i sinovi d.o.o. · 4 kartice`; the row `Prevoz Jović i sinovi d.o.o.`, still `10 · PIB 101234569`, `3 računa`, `4 kartice · 2 blokirane` |
| a receipt issued to Prevoz Jović before | still has `10:101234569` and the name it was issued with, `Prevoz Jović d.o.o.` |
| Naplata, **KUPAC**, PIB `101234569` | under the number `Prevoz Jović i sinovi d.o.o.`: the new name from now on |
| open `OŠ „Vuk Karadžić“ Novi Sad` (12, receipts), `10 · PIB` | card `Firma`; PIB `102345675` kept, JBKJS dropped; no line under the card; the card `9900101` stays |
| **SAČUVAJ** | row `10 · PIB 102345675` |
| a receipt issued to the school before | still has `12:102345675:12345` and the name it was issued with |
| open `Poljoprivredno gazdinstvo Marković` (14, receipts), `Vrsta dokumenta` | `10`, `12`, `14` open, the others greyed with `Sačuvan klijent menja vrstu samo između 10, 12 i 14.` |
| issue a receipt with the buyer `30:C01X00T47`, open `Hans Müller` | `Vrsta dokumenta` `30 · Strani pasoš · strano fizičko lice` read-only (no picker); `Strani pasoš` and `Ime i prezime` read-only; `Dodatno` editable; no line on the form; no `Brisanje klijenta` card any more (K-12) |
| Dodatno `ambasada Austrije`, **SAČUVAJ** | saved |
| a new passport: **NOVI KLIJENT**, `30 · Strani pasoš`, `C02Y11U58`, Ime i prezime `Hans Müller`, **SAČUVAJ**; the old `Hans Müller`: `Aktivan` off, **SAČUVAJ** | two rows `Hans Müller`; the one with `C01X00T47` greyed, `neaktivan`: a client with receipts is turned off and a new one added |
