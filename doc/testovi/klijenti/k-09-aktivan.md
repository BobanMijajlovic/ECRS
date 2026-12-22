# K-09 Turning a client off

A. Klijenti page · [all client tests](README.md)

A client that can't be deleted (K-12) is turned off: `Aktivan` off keeps it in the list and takes it out of every offer at the till ([ADR-0021](../../adr/0021-payment-screen.md) "A client is deleted only if it was added on this till and no receipt carries it", "TRAŽI KLIJENTA", "Korporativna kartica"; [section](../../sekcije/klijenti.md) point 7); boards `PC-Klijenti`, `Main`.

| Step | Result |
|---|---|
| Naplata, **KUPAC**, PIB `108765434`, **Potvrdi**; leave the receipt open | bar `(10) PIB: 108765434`, below it small `Gradnja Plus d.o.o. · domaće pravno lice` |
| Klijenti, open `Gradnja Plus d.o.o.` | the switch `Aktivan` on, in the page header, with no line under it; no `Brisanje klijenta` card (it has receipts, K-12) |
| tap `Aktivan` | off; **SAČUVAJ** on |
| **SAČUVAJ** | the list: `Gradnja Plus d.o.o.` greyed, `neaktivan` after the name; `8 klijenata · 25 korporativnih kartica` unchanged |
| search `gradnja` | still found, greyed |
| Naplata, the open receipt | the bar still `Gradnja Plus d.o.o. · domaće pravno lice`: the buyer was picked before |
| **KUPAC**, **TRAŽI KLIJENTA** | `Svi klijenti: 6`: neither `Agro Bačka d.o.o.` nor `Gradnja Plus d.o.o.` |
| `gradnja` | `Pronađeno: 0`; `Nema klijenta za „gradnja“. Novog dodaj dugmetom ＋.` |
| `7700012` (its card) | the same: nothing found |
| **ODUSTANI**, **Ukloni kupca**; **KUPAC**, type `PIB`, `108765434` | no name under the number (the lookup leaves the inactive client out); **Potvrdi** on (the number is valid) |
| **KORP. KARTICA**, `gradnja` | `Pronađeno: 0`; `Nema sačuvane firme ni kartice za „gradnja“.` |
| scan `7700012` into the search | nothing is picked |
| Klijenti, open `Agro Bačka d.o.o.` (inactive) | `Aktivan` off, in the header, no line under it |
| tap `Aktivan`, **SAČUVAJ** | the row no longer greyed, no `neaktivan` |
| Naplata, **TRAŽI KLIJENTA**, `agro` | `Agro Bačka d.o.o.` · `10 · PIB 106543219` |
| **KORP. KARTICA**, `agro`, tap `Agro Bačka d.o.o.` | `Firma nema sačuvanu karticu. Unesi novu.` |
| a receipt issued to Gradnja Plus before it was turned off | keeps `10:108765434` and the name it was issued with |
| Gradnja Plus: `Aktivan` on, **SAČUVAJ** | offered again in `Traži klijenta` and the corporate card dialog, with its card `7700012` |
| open `Petar Nikolić`, then `Hans Müller`, then `OŠ „Vuk Karadžić“ Novi Sad` | each has the switch `Aktivan` in the header: every saved client, of any type |
| **NOVI KLIJENT** | no `Aktivan` switch: a new client is saved active |
