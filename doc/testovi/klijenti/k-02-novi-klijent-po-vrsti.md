# K-02 A new client: the form by document type

A. Klijenti page · [all client tests](README.md)

One form whose fields follow the type's group, on the page `Klijenti / Novi klijent` (the same fields, rules and messages as the Naplata modal, K-11); JMBG is never saved ([ADR-0021](../../adr/0021-payment-screen.md) "Client form by type", "Novi klijent from the search", "Klijenti", "A saved client keeps its identity" (no explanatory line); [ADR-0025](../../adr/0025-refunds-returns-and-exchanges.md) codebook; [section](../../sekcije/klijenti.md) points 2, 3); boards `PC-Klijenti`, `Main`.

| Step | Result |
|---|---|
| **NOVI KLIJENT** | the form takes the place of the list: `Klijenti / Novi klijent`, title `Novi klijent`, **NAZAD**, **SAČUVAJ** off; `Vrsta dokumenta *` `10 · PIB · domaće pravno lice` (the default); card `Firma`: `PIB *` (placeholder `9 cifara`), `Matični broj` (`8 cifara`), `Naziv firme *`; no line under them (no `Na računu: …`); no `Aktivan` switch and no `Brisanje klijenta` card yet; `Računi (0)` with **+ DODAJ RAČUN**; `Korporativne kartice (0)` with `Klijent nema korporativnih kartica.` and **+ DODAJ KARTICU** |
| tap `Vrsta dokumenta` | modal `Vrsta dokumenta`: all 19 types in four columns on one screen, each `code · name` and who it is for; `10 · PIB` green; **◂ NAZAD** in the last row beside 40 |
| `11 · JMBG preduzetnika`, `15 · JMBG gazdinstva` | greyed, under each `JMBG se ne čuva — upiši ga na računu.`; a tap does nothing |
| **◂ NAZAD** | the picker closes; the type stays `10 · PIB` |
| `12 · PIB + JBKJS` | card `Budžetski korisnik`: `PIB *` (`9 cifara`) and `JBKJS *` (`5 cifara`) as two fields, `Matični broj`, `Naziv ustanove *`; `Računi`; `Korporativne kartice` |
| `14 · PIB gazdinstva` | card `Poljoprivredno gazdinstvo`: `PIB gazdinstva *` (`9 cifara`), `Matični broj`, `Naziv gazdinstva *`; `Računi`; `Korporativne kartice` |
| `16 · BPG` | card `Poljoprivredno gazdinstvo`: `BPG *` (`12 cifara`), `Matični broj`, `Nosilac gazdinstva *`; `Računi`; no `Korporativne kartice` |
| `20 · Lična karta` | card `Fizičko lice`: `Lična karta *` (`samo cifre`), `Dodatno` (`npr. ambasada Nemačke`), `Ime i prezime *`; `Računi`; no `Korporativne kartice` |
| `13`, `21`, `23` | card `Fizičko lice`, number `samo cifre`, `Dodatno`, `Ime i prezime *` |
| `22 · EBS` | card `Fizičko lice`, number `slova i cifre` |
| `30 · Strani pasoš` | card `Strano lice`: `Strani pasoš *` (`slova i cifre`), `Dodatno`, `Ime i prezime *`; `Računi`; no `Korporativne kartice` |
| `31` … `36` | card `Strano lice`, `Ime i prezime *`, `Dodatno` |
| `40 · Strani TIN` | card `Strano lice`; the name field is `Naziv *` |
| `10 · PIB`, PIB `109876541`, nothing else | **SAČUVAJ** off: the name is required |
| Naziv firme `Taxi Sever d.o.o.` | **SAČUVAJ** on; `Matični broj`, `Računi` and `Korporativne kartice` may stay empty |
| Matični broj `21987653`; **+ DODAJ KARTICU**, `4200042`, **POTVRDI** | `Korporativne kartice (1)`: `4200042`, `Aktivna` (green text); **SAČUVAJ** on |
| **SAČUVAJ** | the list again with `Sačuvano: Taxi Sever d.o.o. · 1 kartica`; row `Taxi Sever d.o.o.`, `10 · PIB 109876541`, `—`, `1 kartica` |
| **NOVI KLIJENT**, `30 · Strani pasoš`, `X1234567`, Ime i prezime `Anna Schmidt`, Dodatno `turistkinja`, **SAČUVAJ** | row `Anna Schmidt`, `30 · Strani pasoš X1234567`, `—`, `—` |
| **NOVI KLIJENT**, PIB `111222339`, Naziv firme `Test d.o.o.`, **NAZAD** | the list again; nothing saved |
