# K-10 Traži klijenta

B. Naplata · [all client tests](README.md)

One search modal for every place that needs a client, by anything a client has; inactive clients are left out ([ADR-0021](../../adr/0021-payment-screen.md) "TRAŽI KLIJENTA", "A client is deleted only if it was added on this till and no receipt carries it"; [section](../../sekcije/klijenti.md) point 8); board `Main`. The Kupac form itself: P-07.

| Step | Result |
|---|---|
| Naplata, **KUPAC**, **TRAŽI KLIJENTA** | modal `Traži klijenta` over the whole screen; the search field on top, focused, the system keyboard open; placeholder `naziv ili ime, PIB, broj dokumenta, račun ili kartica`; at the end of the row the button ＋ (`Dodaj novog klijenta`); **ODUSTANI** |
| nothing typed | `Svi klijenti: 7`, sorted by name; `Agro Bačka d.o.o.` (inactive) not in the list |
| the rows | 64 px each: the name, under it code, type, number and the matični broj: `Prevoz Jović d.o.o.` · `10 · PIB 101234569 · MB 20123450`; `Hans Müller` · `30 · Strani pasoš C01X00T47` |
| `jovic` | `Pronađeno: 1`; `Prevoz Jović d.o.o.` (case and ć/c ignored) |
| `265-1040310000123-77` (an account) | `Prevoz Jović d.o.o.` |
| `21456780` (a matični broj) | `Taksi Beograd d.o.o.` |
| `ambasada` (Dodatno) | `Hans Müller` |
| `ana ilic` (a card's note) | `Taksi Beograd d.o.o.` |
| `9900101` (a card) | `OŠ „Vuk Karadžić“ Novi Sad` · `12 · PIB i JBKJS 102345675:12345 · MB 17654327` |
| `karadzic vuk` | `OŠ „Vuk Karadžić“ Novi Sad`: every word must match, in any order |
| `agro` | `Pronađeno: 0`; `Nema klijenta za „agro“. Novog dodaj dugmetom ＋.` (inactive) |
| `xyz` | `Nema klijenta za „xyz“. Novog dodaj dugmetom ＋.` |
| ＋ | modal `Novi klijent` over the search (K-11) |
| **OTKAŽI** in it | back to `Traži klijenta`, `xyz` still typed |
| `markovi`, tap `Poljoprivredno gazdinstvo Marković` | the modal closes; the Kupac form: type `14` PIB gazdinstva, `107654324`, under it `Poljoprivredno gazdinstvo Marković`; **Potvrdi** on |
| **TRAŽI KLIJENTA**, `nikolic`, **ODUSTANI** | the modal closes; the form as it was (`14`, `107654324`) |
| `Podaci avansa` (an advance), **TRAŽI KLIJENTA**, tap `Hans Müller` | the same modal; the advance's document `30` `C01X00T47` |
| `Podaci predračuna`, **TRAŽI KLIJENTA**, tap `Gradnja Plus d.o.o.` | the same modal; the document `10` `108765434` |
