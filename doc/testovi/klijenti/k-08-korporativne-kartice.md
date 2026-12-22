# K-08 Corporate cards

A. Klijenti page · [all client tests](README.md)

Cards only for 10, 12 and 14; digits only, up to 13; unique across all cards of the shop ([README](README.md) "Every unique number: three duplicate checks"); the status shown as text; the note under the list only with 0 or 1 card ([ADR-0021](../../adr/0021-payment-screen.md) "Klijenti", "Client form by type", "Korporativna kartica"; [section](../../sekcije/klijenti.md) point 6); boards `PC-Klijenti`, `Main`. Editing, blocking and deleting a card: K-13. Paying with a card: P-09.

| Step | Result |
|---|---|
| open `Prevoz Jović d.o.o.` | `Korporativne kartice (3)`: columns `Broj kartice`, `Opis (vozilo ili zaposleni)`, `Status`; `6666666` `Kamion NS-123-AB` `Aktivna`; `6666667` `Kombi NS-456-CD` `Blokirana`; `6666668` `Milan Jović` `Aktivna`; the status is text (`Aktivna` green, `Blokirana` red), not a switch or a button; no **OBRIŠI** on a row; no note under the list (3 cards) |
| **+ DODAJ KARTICU** | dialog `Nova korporativna kartica`: `Broj kartice *` (placeholder `do 13 cifara`), `Opis` (`vozilo ili zaposleni`); **NAZAD**, **POTVRDI** off |
| type `NS-12` | only `12` is taken: digits only |
| type `86000000000171` (14 digits) | `8600000000017`: the 14th digit is not taken |
| `6666666` | `Kartica 6666666 je već na spisku ove firme.`; **POTVRDI** off |
| `6666667` (blocked) | the same message: a blocked card keeps its number |
| `9900101` | `Kartica 9900101 već pripada firmi OŠ „Vuk Karadžić“ Novi Sad. Proveri broj.`; off |
| `8600000000017`, Opis `Kamion NS-789-EF`, **POTVRDI** | a new row `8600000000017` `Kamion NS-789-EF` `Aktivna`; `Korporativne kartice (4)`; **SAČUVAJ** on |
| **SAČUVAJ** | `Sačuvano: Prevoz Jović d.o.o. · 4 kartice`; row `4 kartice · 1 blokirana` |
| tap the card `6666666`, `Aktivna` off, **SAČUVAJ** (the dialog), **SAČUVAJ** | row `4 kartice · 2 blokirane` |
| Naplata, **KORP. KARTICA**, `jović`, tap `Prevoz Jović d.o.o.` | under `Izaberi karticu` only `6666668` / `Milan Jović` and `8600000000017` / `Kamion NS-789-EF`; `6666666` and `6666667` not offered |
| **+ Nova kartica**, `6666666` | `Kartica 6666666 je blokirana.`; **PLATI KARTICOM FIRME** off |
| Klijenti, `Prevoz Jović d.o.o.`, tap `6666666`, `Aktivna` on, **SAČUVAJ**, **SAČUVAJ** | in Naplata `6666666` is offered again |
| open `Gradnja Plus d.o.o.`, add `6666667` | `Kartica 6666667 već pripada firmi Prevoz Jović d.o.o. Proveri broj.` |
| open `Poljoprivredno gazdinstvo Marković` (14) | `Korporativne kartice (0)`; `Klijent nema korporativnih kartica.`; under it the note `Kartica koja nije korišćena za plaćanje može da se obriše, korišćena samo da se blokira. Isti broj kartice ne može da se doda dva puta, ni kod druge firme. Blokirana kartica se ne nudi na kasi. Na računu: Опционо поље купца 50:broj kartice, plaćanje Vaučer.`; **+ DODAJ KARTICU** |
| add `4200042`, **POTVRDI** | `Korporativne kartice (1)`; the empty text gone; the note still shown (1 card) |
| add `4300043`, **POTVRDI** | `Korporativne kartice (2)`; the note gone |
| **NAZAD** | nothing saved |
| open `OŠ „Vuk Karadžić“ Novi Sad` (12) | `Korporativne kartice (1)`: `9900101` `Kancelarija` `Aktivna`; the note shown |
| open `Taksi Beograd d.o.o.` (20 cards) | no note under the list |
| open `Petar Nikolić` (16), then `Hans Müller` (30) | no `Korporativne kartice` card |

The duplicate on an inactive client: K-13.
