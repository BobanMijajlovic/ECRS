# K-11 Novi klijent in Naplata

B. Naplata · [all client tests](README.md)

The one modal that adds a client, opened by ＋ in `Traži klijenta` and by **+ Dodaj klijenta** in the corporate card dialog ([ADR-0021](../../adr/0021-payment-screen.md) "Novi klijent from the search", "Korporativna kartica", "Client form by type", "Klijenti"; [section](../../sekcije/klijenti.md) points 3, 8); board `Main`. The form by type and its checks: K-02 to K-04; the duplicates: [README](README.md) "Every unique number: three duplicate checks".

| Step | Result |
|---|---|
| Klijenti, open `Agro Bačka d.o.o.` (inactive), add the account `265-0000000333333-78` and the card `4300043`, **SAČUVAJ** | saved; still inactive (for the duplicate rows below) |
| **KUPAC**, **TRAŽI KLIJENTA**, `Taxi Sever`, ＋ | modal `Novi klijent` (title a green chip) over the search; `Vrsta dokumenta *` `10 · PIB · domaće pravno lice`; card `Firma`; `Naziv firme *` `Taxi Sever` (the typed text); `PIB *` empty; **OTKAŽI**, **SAČUVAJ KLIJENTA** off |
| **OTKAŽI**; search `109876541`, ＋ | `PIB *` `109876541` (digits go to the number), `Naziv firme *` empty |
| **OTKAŽI** twice; the Kupac form on `30` Strani pasoš, **TRAŽI KLIJENTA**, ＋ | `Vrsta dokumenta *` `30 · Strani pasoš · strano fizičko lice` (the form's type) |
| the Kupac form on `11` JMBG preduzetnika, **TRAŽI KLIJENTA**, ＋ | `10 · PIB · domaće pravno lice`: a JMBG is not saved |
| tap `Vrsta dokumenta` | the same `Vrsta dokumenta` as on Klijenti: 19 types, `11` and `15` greyed with `JMBG se ne čuva — upiši ga na računu.`; **◂ NAZAD** |
| **◂ NAZAD**; PIB `109876541`, Naziv firme `Taxi Sever d.o.o.`, Matični broj `21987653` | **SAČUVAJ KLIJENTA** on |
| `Računi`: `170-555777-16` | the bank `UniCredit Bank` filled, read-only |
| **+ Dodaj račun**, `999-0000000012345-73` | the bank empty, placeholder `banka (nije obavezno)`; **SAČUVAJ KLIJENTA** on |
| the second account `170-0000000555777-17` | `Neispravan broj računa: proveri cifre, poslednje dve su kontrolni broj.`; off |
| the second account `170-0000000555777-16` | `Isti račun je upisan dva puta.`; off |
| the second account `160-0000000123456-54` (Prevoz Jović's) | `Račun 160-0000000123456-54 već postoji kod klijenta Prevoz Jović d.o.o. Isti račun ne može da bude kod dva klijenta.`; off |
| the second account `265-0000000333333-78` (Agro Bačka's, inactive) | `Račun 265-0000000333333-78 već postoji kod klijenta Agro Bačka d.o.o. Isti račun ne može da bude kod dva klijenta.`; off |
| the second account back to `999-0000000012345-73`; `Korporativne kartice`: `4200042`, **+ Dodaj korporativnu karticu**, `4200042` | `Ista kartica je upisana dva puta.`; off |
| the second card `6666666` | `Kartica 6666666 već pripada firmi Prevoz Jović d.o.o. Proveri broj.`; off |
| the second card `4300043` (Agro Bačka's, inactive) | `Kartica 4300043 već pripada firmi Agro Bačka d.o.o. Proveri broj.`; off |
| remove the second card, **SAČUVAJ KLIJENTA** | the modal and the search close; the Kupac form: type `PIB`, `109876541`, under it `Taxi Sever d.o.o.`; **Potvrdi** on |
| Klijenti | row `Taxi Sever d.o.o.`, `10 · PIB 109876541`, `2 računa`, `1 kartica` |
| **KORP. KARTICA**, `nova`, **+ Dodaj klijenta** | modal `Novi klijent`; the type fixed: `10 · PIB · domaće pravno lice`, no picker; `Naziv firme *` `nova` |
| PIB `111222339`, Naziv firme `Nova Firma d.o.o.`, kartica `5500001`, **SAČUVAJ KLIJENTA** | the modal closes; in the dialog `Nova Firma d.o.o.` with PIB `111222339` and **Ukloni**, the chip `5500001` picked; message `Klijent sačuvan: Nova Firma d.o.o.`; **PLATI KARTICOM FIRME** on |
| **Ukloni**, **+ Dodaj klijenta**, PIB `111222339` | `Klijent sa ovim PIB-om već postoji. Nađi ga u listi klijenata.`; **SAČUVAJ KLIJENTA** off |
