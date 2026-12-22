# K-05 What a saved client can change

A. Klijenti page · [all client tests](README.md)

Once saved, with or without receipts, the number never changes; 10, 12, 14 and 16 keep the name and the matični broj editable; the type moves only between 10, 12 and 14; 13, 20–23, 30–36 and 40 change nothing of type, number and name. Before the first **SAČUVAJ** the type is free ([ADR-0021](../../adr/0021-payment-screen.md) "A saved client keeps its identity", "Klijenti", "Client form by type"; PLANNING 35; matični broj editable, user's decision 2026-12-13; [section](../../sekcije/klijenti.md) point 4); board `PC-Klijenti`. The same with receipts: K-06.

| Step | Result |
|---|---|
| open `Petar Nikolić` (16, no receipts) | `Klijenti / Izmena klijenta`, title `Petar Nikolić`, the switch `Aktivan` on in the header; card `Poljoprivredno gazdinstvo`; `Vrsta dokumenta` `16 · BPG · broj poljoprivrednog gazdinstva` read-only (no picker opens); `BPG` `712345678901` read-only; `Matični broj` `55123457` and `Nosilac gazdinstva *` `Petar Nikolić` editable; no line on the form (nothing about receipts or what can't change) |
| tap `Vrsta dokumenta`, tap `BPG` | nothing opens, nothing can be typed |
| Matični broj `20123451` | `Matični broj nije ispravan: proveri cifre.`; **SAČUVAJ** off: the same check as on a new client |
| Matični broj `21987653`, Nosilac gazdinstva `Petar Nikolić st.`, **SAČUVAJ** | `Sačuvano: Petar Nikolić st.`; row `Petar Nikolić st.`, `16 · BPG 712345678901` |
| open it, Matični broj cleared, **SAČUVAJ** | saved: the matični broj is optional and may be cleared |
| open `Hans Müller` (30, no receipts) | card `Strano lice`; `Vrsta dokumenta` `30 · Strani pasoš · strano fizičko lice`, `Strani pasoš` `C01X00T47` and `Ime i prezime` `Hans Müller` read-only; `Dodatno` `ambasada Nemačke` editable; no line on the form |
| Dodatno `ambasada Austrije`, **SAČUVAJ** | saved; the row still `30 · Strani pasoš C01X00T47` |
| **NOVI KLIJENT**, PIB `111222339`, Naziv firme `Kartice d.o.o.`, **+ DODAJ KARTICU** `5500001`, **POTVRDI**, **SAČUVAJ** | row `Kartice d.o.o.`, `10 · PIB 111222339`, `1 kartica`; no receipt carries it |
| open `Kartice d.o.o.` | `PIB` `111222339` read-only; `Matični broj` empty and editable; `Naziv firme *` editable; `Vrsta dokumenta` a button |
| Matični broj `21987653` | no message; **SAČUVAJ** on: a matični broj may be added later |
| tap `Vrsta dokumenta` | modal `Vrsta dokumenta`, `10 · PIB` green; `12` and `14` open; `13`, `16`, `20`–`23`, `30`–`36`, `40` greyed, under each `Sačuvan klijent menja vrstu samo između 10, 12 i 14.`; `11`, `15` with `JMBG se ne čuva — upiši ga na računu.` |
| tap `16 · BPG` | nothing: the picker stays open |
| `12 · PIB + JBKJS` | card `Budžetski korisnik`; `PIB` `111222339` kept, read-only; `JBKJS *` empty, red, `JBKJS ima 5 cifara.`; `Matični broj` `21987653` kept (the same slot); `Naziv ustanove *` `Kartice d.o.o.` editable; the card `5500001` stays; **SAČUVAJ** off |
| JBKJS `12345`, **SAČUVAJ** | row `Kartice d.o.o.`, `12 · PIB i JBKJS 111222339:12345`, `1 kartica` |
| open it | `PIB` and `JBKJS` `12345` read-only: once saved the JBKJS is part of the number |
| `Vrsta dokumenta` → `14 · PIB gazdinstva` | card `Poljoprivredno gazdinstvo`; `PIB gazdinstva` `111222339` read-only; JBKJS gone; `Matični broj` kept; `Naziv gazdinstva *` `Kartice d.o.o.` |
| `12 · PIB + JBKJS` again | `JBKJS` `12345` back, read-only: the saved type is restored as it was |
| `10 · PIB`, **SAČUVAJ** | row `10 · PIB 111222339`; the JBKJS dropped |
| open it, tap the card `5500001`, `Aktivna` off, **SAČUVAJ** in `Izmena kartice` (K-13), **SAČUVAJ**; open again, tap `Vrsta dokumenta` | still only `10`, `12`, `14` open |
| **NOVI KLIJENT**, `16 · BPG`, `712345678902`, Matični broj `21987653` | (not saved yet) |
| `14 · PIB gazdinstva` | the number cleared, `PIB gazdinstva *` empty; `Matični broj` `21987653` kept (the same slot); `Korporativne kartice (0)` appears |
| `20 · Lična karta` | card `Fizičko lice`; the number cleared; the slot is now `Dodatno`, empty; no `Korporativne kartice`: before the first save every type can be picked |
| **NAZAD** | nothing saved |
