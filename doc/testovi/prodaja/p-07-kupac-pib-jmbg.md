# P-07 Buyer: document type and number on the KUPAC key

A. Naplata · [all sale tests](README.md)

The white `KUPAC` button on the UKUPNO card opens the form `Kupac na računu` in the left column (no dialog); while it
is open the column shows only the form, no buyer bar, Avans card, payments or ŠTAMPAJ RAČUN:
**Vrsta dokumenta** (six types as buttons with their codes, `10` `14` `11` `20` `23` `30`, and
**OSTALO** for the other 13 of the codebook; the picked one green; one tap picks) and
**Broj dokumenta**, typed on the keypad on the right (**C** clears; the payment keys are greyed while the form is open); **ABC** beside the field opens the system keyboard. The document entry rule:
ADR-0025, ADR-0021. Design
`S11-Naplata-Kupac` (no buyer yet), `M-Naplata-Kupac` (buyer already set).

| Step | Result |
|---|---|
| `KUPAC`, no buyer yet | Vrsta dokumenta, Broj dokumenta and **Traži klijenta**; type `PIB`, number empty and focused, system keyboard closed, placeholder `9 cifara`; **Potvrdi** off |
| `KUPAC` with `Kartica 500,00` already entered and a buyer set | only the form in the payment column: no buyer bar, no payment list, no Preostalo, no **ŠTAMPAJ RAČUN**; the keypad and the card with `◂ Stavke` stay; after **Nazad** `Kartica 500,00` and the buyer bar are back |
| keys `1` `0` `1` `2` | the field shows `1012`, the keypad display does not change; `PIB ima 9 cifara.`; **Potvrdi** off |
| a 10th digit after 9 | ignored |
| **C** | the number is cleared, not the payment |
| `101234569` | `Prevoz Jović d.o.o.` (found in Klijenti) and hint `Na računu: ИД купца 10:101234569`; **Potvrdi** on |
| PIB `109876541` (not in Klijenti) | no name, only the hint; **Potvrdi** on |
| PIB `101234567` (wrong check digit) | `PIB nije ispravan: proveri cifre.`; **Potvrdi** off |
| **Potvrdi** | the form closes, the payments and ŠTAMPAJ RAČUN are back; bar with the `KUPAC` tag: `(10) PIB: 101234569`, below it small `Prevoz Jović d.o.o. · domaće pravno lice`, and the red trash icon (`Ukloni kupca sa računa`); the request has `buyerId` `10:101234569` |
| `KUPAC` again | type `PIB` and `101234569` prefilled, the number focused and selected (typing replaces it); **Ukloni kupca** shown |
| type `Pasoš` | the number is cleared and focused again; placeholder `samo cifre`; letters from the system keyboard are dropped |
| `0023456` (7 digits) | hint `ИД купца 23:0023456`; **Potvrdi** on (no fixed length) |
| type `PIB gazdinstva` (14), `107654324` | `Poljoprivredno gazdinstvo Marković`; hint `ИД купца 14:107654324`; after **Potvrdi** the bar `(14) PIB gazdinstva: 107654324`, below it small `Poljoprivredno gazdinstvo Marković · pravno lice, poljoprivredno gazdinstvo` |
| **OSTALO** | the list of 13 types over the screen, each with code, name and who it is for |
| `12` PIB i JBKJS | the list closes; the OSTALO button shows `12 PIB + JBKJS` (green); placeholder `PIB 9 + JBKJS 5 cifara` |
| keys `10234567512345` | the field shows `102345675:12345`; `OŠ „Vuk Karadžić“ Novi Sad`; hint `ИД купца 12:102345675:12345` |
| `12`, 12 digits | `PIB i JBKJS: 9 + 5 cifara.`; **Potvrdi** off |
| **OSTALO**, **Odustani** | the list closes, the type does not change |
| type `Strani pasoš` | the system keyboard opens by itself (full); placeholder `broj dokumenta (slova i cifre)` |
| `c01x00t47` | shown `C01X00T47`; hint `ИД купца 30:C01X00T47` |
| **ABC** on `PIB` | the numeric system keyboard opens; **ABC** again closes it, the keypad still types |
| type `JMBG preduzetnika`, 12 digits | `JMBG preduzetnika ima 13 cifara.`; **Potvrdi** off |
| **Ukloni kupca** | no buyer; the request has no `buyerId` |
| **Nazad** | the form closes, the payments as they were, nothing changes; the next `KUPAC` starts from the buyer set before |

Traži klijenta (a cashier who doesn't know the number):

| Step | Result |
|---|---|
| **Traži klijenta** in the Kupac form | modal `Traži klijenta` over the whole screen; the search field on top, focused, the system keyboard open (full); `Svi klijenti: 7` (the inactive `Agro Bačka d.o.o.` is not offered), sorted by name |
| `gradnja` | `Pronađeno: 1`; `Gradnja Plus d.o.o.` · `10 · PIB 108765434 · MB 21765430` |
| `nikolic` | `Petar Nikolić` · `16 · BPG 712345678901 · MB 55123457` |
| tap `Hans Müller` | the form has type `30` Strani pasoš, number `C01X00T47` |
| `7700012` (a corporate card) | `Gradnja Plus d.o.o.` found |
| `jovic` / `Jović` | `Prevoz Jović d.o.o.` both times (case and ć/c ignored) |
| `agro` | `Nema klijenta za „agro“. Novog dodaj dugmetom ＋.` (Agro Bačka d.o.o. is inactive, [K-09](../klijenti/k-09-aktivan.md)) |
| `xyz` | `Nema klijenta za „xyz“. Novog dodaj dugmetom ＋.`; ＋ opens `Novi klijent` ([K-11](../klijenti/k-11-novi-klijent-u-naplati.md)) |
| tap `Gradnja Plus d.o.o.` | the modal closes; the form has type `PIB`, number `108765434`, **Potvrdi** on |
| **Potvrdi** | bar `(10) PIB: 108765434`, below it small `Gradnja Plus d.o.o. · domaće pravno lice` |
| **Odustani** in the modal | the modal closes; the form as it was |
| 60 clients match | 50 rows and `… i još 10 — kucaj dalje da suziš.` |

- The keypad never guesses the type from the length: 9 digits typed then `KUPAC` is not a
  PIB (a 9-digit ID card number was read as one).
- System keyboard (ADR-0026 rule 9), on Android and on a Windows touch till:
  - Tapping Broj dokumenta on a domestic type does not open the system keyboard; only **ABC**
    does (numeric for PIB, JMBG, Lična karta, Pasoš).
  - With the system keyboard open, Broj dokumenta and **Potvrdi** stay visible on 10,1″ 1280×800.
- ADR-0026: the PIB and the JMBG are also checked by their check digit; the PIB check digit is
  in the design (`101234567` above), the JMBG check digit not yet.
