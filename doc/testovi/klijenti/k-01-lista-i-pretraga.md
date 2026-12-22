# K-01 The list and the search

A. Klijenti page · [all client tests](README.md)

The Klijenti list, its search and an inactive client ([ADR-0021](../../adr/0021-payment-screen.md) "Klijenti", "A client is deleted only if it was added on this till and no receipt carries it"; [section](../../sekcije/klijenti.md) points 1, 7); board `PC-Klijenti`.

| Step | Result |
|---|---|
| main menu, `Klijenti` (the item after Artikli) | title `Klijenti`, under it `8 klijenata · 25 korporativnih kartica`; **NOVI KLIJENT**; the search `Pretraga klijenata`, placeholder `Naziv, broj dokumenta, matični broj ili kartica`; columns `Naziv`, `Dokument`, `Računi`, `Korporativne kartice` |
| the rows | sorted by name: Agro Bačka d.o.o., Gradnja Plus d.o.o., Hans Müller, OŠ „Vuk Karadžić“ Novi Sad, Petar Nikolić, Poljoprivredno gazdinstvo Marković, Prevoz Jović d.o.o., Taksi Beograd d.o.o.; under the list `Dodir na red otvara klijenta za izmenu · KUPAC i korporativna kartica u Naplati biraju iz ove liste` |
| row `Prevoz Jović d.o.o.` | `10 · PIB 101234569`, `2 računa`, `3 kartice · 1 blokirana` |
| row `Taksi Beograd d.o.o.` | `10 · PIB 103456781`, `1 račun`, `20 kartica · 2 blokirane` |
| row `OŠ „Vuk Karadžić“ Novi Sad` | `12 · PIB i JBKJS 102345675:12345`, `—`, `1 kartica` |
| rows `Petar Nikolić` and `Hans Müller` | `16 · BPG 712345678901` and `30 · Strani pasoš C01X00T47`; `—` and `—` |
| row `Agro Bačka d.o.o.` | greyed, `neaktivan` after the name; `10 · PIB 106543219`, `—`, `—` |
| search `gradnja` | one row `Gradnja Plus d.o.o.`, nothing under the name |
| search `103456781` | `Taksi Beograd d.o.o.` (by its document number) |
| search `102345675:12345` | `OŠ „Vuk Karadžić“ Novi Sad` |
| search `c01x` | `Hans Müller` (case ignored) |
| search `21543216` | `Agro Bačka d.o.o.` (greyed), under the name `Matični broj 21543216` |
| search `08654328` | `Poljoprivredno gazdinstvo Marković`, under the name `Matični broj 08654328` |
| search `ambasada` | `Hans Müller`, under the name `Dodatno: ambasada Nemačke` |
| search `9900101` | `OŠ „Vuk Karadžić“ Novi Sad`, under the name `Kartica 9900101 · Kancelarija` |
| search `ilić` | `Taksi Beograd d.o.o.`, under the name `Kartica 8800104 · Ana Ilić` |
| search `6666667` (a blocked card) | `Prevoz Jović d.o.o.`, `Kartica 6666667 · Kombi NS-456-CD`: the list finds blocked cards too |
| search `agro` | `Agro Bačka d.o.o.`, greyed with `neaktivan`: an inactive client is still found here |
| search `xyz` | no rows; `Nema klijenta za „xyz“. Proveri naziv ili broj dokumenta, ili dodaj novog klijenta.` |
| clear the search, tap the row `Gradnja Plus d.o.o.` (on its cards column) | the form takes the place of the list: `Klijenti / Izmena klijenta`, title `Gradnja Plus d.o.o.`, **NAZAD**, **SAČUVAJ** off |
| **NAZAD** | the list again, nothing changed |
| tap the row `Agro Bačka d.o.o.` | its form; the switch `Aktivan` in the header off (K-09) |
