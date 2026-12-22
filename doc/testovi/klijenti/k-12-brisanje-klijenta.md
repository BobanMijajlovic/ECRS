# K-12 Deleting a client

A. Klijenti page · [all client tests](README.md)

A client is deleted only if `dodat_na_kasi` is true and the till's database has no receipt with it: then the card `Brisanje klijenta` under `Računi` holds only **OBRIŠI KLIJENTA**; in every other case the card is not shown at all (not disabled), and the client can only be turned off (K-09). A client with even one receipt stays; a new client is added instead ([ADR-0021](../../adr/0021-payment-screen.md) "A client is deleted only if it was added on this till and no receipt carries it", "A saved client keeps its identity"; PLANNING 38; [section](../../sekcije/klijenti.md) point 7); board `PC-Klijenti`.

The four cases:

| Case | `dodat_na_kasi` | Receipts | `Brisanje klijenta` | Client used |
|---|---|---|---|---|
| 1 | true | none | shown | `Hans Müller`; `Agro Bačka d.o.o.` (inactive); a client saved in this test |
| 2 | false | none | not shown | `Petar Nikolić` |
| 3 | true | one | not shown | `Taxi Sever d.o.o.`, saved in this test, then one receipt; `Gradnja Plus d.o.o.` (many) |
| 4 | false | yes | not shown | `Prevoz Jović d.o.o.` |

| Step | Result |
|---|---|
| **Case 1:** open `Hans Müller` | in the right column under `Računi (0)` the card `Brisanje klijenta`, holding only **OBRIŠI KLIJENTA** (dark red); no line in the card or under it |
| **OBRIŠI KLIJENTA** | dialog `Obrisati klijenta?`; under it `Hans Müller`, then its type and number (Strani pasoš `C01X00T47`), then `Ovaj klijent će biti izbrisan.`; **OTKAŽI**, **OBRIŠI** |
| **OTKAŽI** | the dialog closes; nothing deleted; the form as it was |
| **OBRIŠI KLIJENTA**, **OBRIŠI** | the list again with `Obrisano: Hans Müller`; no row `Hans Müller`; `7 klijenata · 25 korporativnih kartica` |
| search `c01x`, then `ambasada` | `Nema klijenta za „c01x“. Proveri naziv ili broj dokumenta, ili dodaj novog klijenta.`; the same for `ambasada` |
| Naplata, **KUPAC**, **TRAŽI KLIJENTA**, `müller` | `Pronađeno: 0`; the Kupac form, `30`, `C01X00T47`: no name under the number |
| Klijenti, **NOVI KLIJENT**, `30 · Strani pasoš`, `C01X00T47`, Ime i prezime `Hans Müller`, **SAČUVAJ** | no duplicate message; saved: the deleted client's number is free again (a mistake is fixed by delete and add) |
| open `Agro Bačka d.o.o.` (inactive, case 1) | `Brisanje klijenta` with **OBRIŠI KLIJENTA**: being inactive does not matter |
| **NAZAD**; **NOVI KLIJENT**, PIB `111222339`, Naziv firme `Kartice d.o.o.`, account `170-555777-16`, card `4200042`, **SAČUVAJ** | row `Kartice d.o.o.`, `1 račun`, `1 kartica` |
| open `Kartice d.o.o.` | `Brisanje klijenta` with **OBRIŠI KLIJENTA**: saved on this till, so `dodat_na_kasi` is true |
| **OBRIŠI KLIJENTA**, **OBRIŠI** | `Obrisano: Kartice d.o.o.`; no row |
| open `Gradnja Plus d.o.o.`, add the account `170-0000000555777-16` and the card `4200042` | no message for either: the deleted client's account and card are free again; **NAZAD**, nothing saved |
| **Case 2:** open `Petar Nikolić` | no `Brisanje klijenta` card and no **OBRIŠI KLIJENTA** anywhere, not even greyed; only `Aktivan` in the header |
| **Case 3:** **NOVI KLIJENT**, PIB `109876541`, Naziv firme `Taxi Sever d.o.o.`, **SAČUVAJ**; open it | `Brisanje klijenta` with **OBRIŠI KLIJENTA** |
| **NAZAD**; Naplata, an article, **KUPAC**, **TRAŽI KLIJENTA**, tap `Taxi Sever d.o.o.`, **Potvrdi**, pay cash | one receipt with the buyer `10:109876541` |
| Klijenti, open `Taxi Sever d.o.o.` | no `Brisanje klijenta` card: one receipt is enough; `Aktivan` on |
| open `Gradnja Plus d.o.o.` (true, receipts) | no `Brisanje klijenta` card |
| **Case 4:** open `Prevoz Jović d.o.o.` | no `Brisanje klijenta` card |
| **NOVI KLIJENT** | no `Brisanje klijenta` card: a client not saved yet is dropped with **NAZAD** |
