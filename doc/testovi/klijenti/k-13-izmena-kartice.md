# K-13 Izmena kartice

A. Klijenti page · [all client tests](README.md)

A tap on a card's row (or its pencil) opens `Izmena kartice`: `Opis` can always be changed, the number never (a wrong number: delete the card and add it again); `Aktivna` is a switch there only; **OBRIŠI** only while no payment was made with the card, otherwise it can only be blocked; a delete or a change takes effect when the client is saved. The card number is unique across all cards of the shop, an inactive client's included ([README](README.md) "Every unique number: three duplicate checks"; [ADR-0021](../../adr/0021-payment-screen.md) "Klijenti", "A saved client keeps its identity" (cards always editable), "Korporativna kartica"; [section](../../sekcije/klijenti.md) point 6); boards `PC-Klijenti` (Izmena kartice · bez plaćanja, Izmena kartice · korišćena za plaćanje), `Main`. The list and adding a card: K-08.

| Step | Result |
|---|---|
| open `Prevoz Jović d.o.o.`, tap the row `6666668` (never paid with) | dialog `Izmena kartice`: `Broj kartice` `6666668` read-only (no field to type in), under it `Broj se ne menja. Ako je pogrešan, obriši karticu i dodaj je ponovo.`; `Opis` `Milan Jović`, editable; the switch `Aktivna` on; **OBRIŠI** on; **OTKAŽI**, **SAČUVAJ** |
| tap the number | nothing can be typed |
| Opis `Milan Jović, vozač`, **OTKAŽI** | the dialog closes; the row still `Milan Jović`; **SAČUVAJ** (the page) off |
| tap the row, Opis `Milan Jović, vozač`, **SAČUVAJ** | the row `6666668` `Milan Jović, vozač`; **SAČUVAJ** (the page) on |
| **NAZAD** (the page); open `Prevoz Jović d.o.o.` | the row still `Milan Jović`: the change takes effect only when the client is saved |
| change it again, **SAČUVAJ** (the dialog), **SAČUVAJ** | `Sačuvano: Prevoz Jović d.o.o. · 3 kartice`; Naplata, **KORP. KARTICA**, `jović`: the chip `6666668` / `Milan Jović, vozač` |
| Klijenti, `Prevoz Jović d.o.o.`, tap the pencil on the row `6666666` (paid with) | `Izmena kartice` for `6666666`; **OBRIŠI** off, beside it `Kartica je korišćena za plaćanje — može samo da se blokira.` |
| tap **OBRIŠI** | nothing happens |
| Opis `Kamion NS-123-AB, Novi Sad` | taken: the Opis of a card that was paid with changes too |
| `Aktivna` off, **SAČUVAJ** | the dialog closes; the row's status `Blokirana` (red text); the list has no switch |
| **SAČUVAJ** | row `3 kartice · 2 blokirane` |
| Naplata, **KORP. KARTICA**, `jović`, tap `Prevoz Jović d.o.o.` | only `6666668` offered |
| Klijenti, `Prevoz Jović d.o.o.`, tap the status `Blokirana` of `6666667` | `Izmena kartice` for `6666667` (the status text is part of the row, not a switch); `Aktivna` off; **OBRIŠI** off |
| `Aktivna` on, **SAČUVAJ**, **SAČUVAJ** | `6666667` `Aktivna` (green text); in Naplata `6666667` / `Kombi NS-456-CD` offered again |
| tap `6666668`, **OBRIŠI** | the dialog closes; the row is gone; `Korporativne kartice (2)` |
| **NAZAD** (the page); open `Prevoz Jović d.o.o.` | `6666668` is back, `Korporativne kartice (3)`: the delete takes effect only when the client is saved |
| tap `6666668`, **OBRIŠI**, **SAČUVAJ** | `Sačuvano: Prevoz Jović d.o.o. · 2 kartice`; row `2 kartice · 1 blokirana` |
| open `Gradnja Plus d.o.o.`, **+ DODAJ KARTICU** `6666668` | no message; **POTVRDI** on: a deleted card's number is free again |
| **NAZAD** (the dialog); add `4200042`, Opis `Bager`, **POTVRDI** | a new row `4200042` `Bager` `Aktivna` |
| tap it | `Izmena kartice`; the number `4200042` read-only; **OBRIŠI** on (not saved yet, never paid with) |
| **SAČUVAJ** (the dialog), **SAČUVAJ**; open it again, tap `4200042` | **OBRIŠI** still on: a saved card that was never paid with can be deleted |
| a wrong number, `4200042` should be `4200024`: **OBRIŠI**; **+ DODAJ KARTICU** `4200024`, Opis `Bager`, **POTVRDI**, **SAČUVAJ** | row `2 kartice`; `4200024` in the list, `4200042` gone |
| tap `7700012` (paid with) | **OBRIŠI** off, `Kartica je korišćena za plaćanje — može samo da se blokira.` |
| open `OŠ „Vuk Karadžić“ Novi Sad`, tap `9900101` (never paid with) | **OBRIŠI** on |
| **OTKAŽI**, **NAZAD**; Naplata, an article, **KORP. KARTICA**, `9900101`, **PLATI KARTICOM FIRME** | the receipt is issued with `50:9900101` (P-09) |
| Klijenti, `OŠ „Vuk Karadžić“ Novi Sad`, tap `9900101` | **OBRIŠI** off, `Kartica je korišćena za plaćanje — može samo da se blokira.`; `Aktivna` and `Opis` still editable |
| open `Agro Bačka d.o.o.` (inactive), add `4300043`, **POTVRDI**, **SAČUVAJ** | saved; the client stays inactive, `1 kartica` |
| open it, **+ DODAJ KARTICU** `4300043` | `Kartica 4300043 je već na spisku ove firme.`; **POTVRDI** off: the same record |
| open `Taksi Beograd d.o.o.`, **+ DODAJ KARTICU** `4300043` | `Kartica 4300043 već pripada firmi Agro Bačka d.o.o. Proveri broj.`; **POTVRDI** off: an inactive client keeps its cards' numbers |
| `6666667` (blocked, Prevoz Jović) | `Kartica 6666667 već pripada firmi Prevoz Jović d.o.o. Proveri broj.`: another record, a blocked card counts |
| `8800104` (its own) | `Kartica 8800104 je već na spisku ove firme.` |
