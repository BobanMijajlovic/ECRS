# P-09 Vaučer

A. Naplata · [all sale tests](README.md)

Paying with a voucher and selling a single-purpose voucher (ADR-0021 "Vaučer"; guide §9.5).
Receipt: `Hleb beli 500 g` × 1 (Е 10%), `Banane` 1 kg (Ђ 20%), 239,98.

| Step | Result |
|---|---|
| `Naplati` | right group: KARTICA, INSTANT, ČEK, PRENOS / VAUČER, DRUGO, KORP. KARTICA, BEZ NAKNADE; no OSTALO |
| **Vaučer** (nothing typed) | the modal closes; row `Vaučer 239,98`; `Kusur 0,00`; ŠTAMPAJ RAČUN on |
| the request | one payment `Voucher` 239,98; items with their own labels Е and Ђ; no rate, number or buyer for the voucher |
| `300`, **VAUČER** | `Kusur je moguć samo za gotovinu`; no payment added |
| `100`, **VAUČER**, then **GOTOVINA** | rows `Vaučer 100,00` and `Gotovina 139,98`; ŠTAMPAJ RAČUN on |
| Sale: `Jednonamenski vaučer 20%`, price `3000` | one line `Jednonamenski vaučer` 3.000,00 (Ђ) |
| add `Jednonamenski vaučer 10%` | refused: `Na jednom računu vaučer može biti samo po jednoj stopi` |
| add `Hleb beli 500 g` | refused: `Vaučer se prodaje na posebnom računu` |
| Naplata of the voucher receipt, **VAUČER** | refused: `Vaučer se ne plaća vaučerom` |
| **GOTOVINA**, ŠTAMPAJ RAČUN | Promet Prodaja; item name `20: Једнонаменски ваучер`, label Ђ, 3.000,00; VAT Ђ 500,00 |
| Receipt 239,98, `Naplati`, **KORP. KARTICA** | dialog `Korporativna kartica` (green), only `Ceo račun (239,98 RSD) ide na račun firme i odmah se štampa.` (no monthly text); search `Firma ili kartica`; **PLATI KARTICOM FIRME** off |
| type `6666666` (a full card number) | at once `Prevoz Jović d.o.o. · PIB 101234569` with **Ukloni** and the card `6666666` picked; PLATI on |
| **Ukloni**, type `666666` (part of a number) | `Pronađeno: 1`; one row `Prevoz Jović d.o.o.`, `PIB 101234569 · 2 kartice`; the blocked `6666667` is not offered |
| 100 firms in Klijenti, type `d.o.o` | `Pronađeno: 100`, 5 rows, `… i još 95 — kucaj dalje da suziš.` |
| `666666`, tap the hit | `Prevoz Jović d.o.o. · PIB 101234569` with **Ukloni**; Broj kartice `6666666`; PLATI on |
| type `6666667` as the card | `Kartica 6666667 je blokirana.`; PLATI off |
| **Ukloni**, search `jović`, tap `Prevoz Jović d.o.o.` | `Izaberi karticu`: chips `6666666` / `Kamion NS-123-AB` and `6666668` / `Milan Jović` (number, under it the registration or the name), none picked; the blocked `6666667` is not shown; **+ Nova kartica** |
| tap the chip `6666666` | the chip turns green; `Na računu: ИД купца 10:101234569 · Опционо поље купца 50:6666666 · Ваучер 239,98`; **PLATI KARTICOM FIRME** on; no save box (the card is known) |
| **+ Nova kartica**, type `6666670` | box `Sačuvaj karticu uz firmu u Klijentima` (off); turn it on |
| **PLATI KARTICOM FIRME** | the receipt is printed and closed at once (no ŠTAMPAJ RAČUN); message `Račun izdat · kartica firme 6666670 · Prevoz Jović d.o.o.`; next time `6666670` is among the firm's cards |
| search `taksi`, tap `Taksi Beograd d.o.o.` (20 cards, 2 blocked) | filter `broj, registracija ili ime`, `Aktivnih kartica: 18`, 6 chips, `… i još 12 — kucaj broj, registraciju ili ime.` |
| filter `ilić` | `Pronađeno: 1 od 18`; chip `8800104` / `Ana Ilić` |
| filter `8800107` (blocked) | `Nema aktivne kartice za „8800107“.` |
| **Ukloni**, scan the card `8800110` into the search | at once `Taksi Beograd d.o.o.` and chip `8800110` picked; PLATI on |
| search `BG 138` | one row `Taksi Beograd d.o.o.`; a tap picks it with card `8800102` |
| search `agro` | `Pronađeno: 0`; `Nema sačuvane firme ni kartice za „agro“.` (Agro Bačka d.o.o. is inactive, K-09) |
| search `markovi`, tap `Poljoprivredno gazdinstvo Marković` (no cards) | `Firma nema sačuvanu karticu. Unesi novu.`; Broj kartice empty |
| **+ Upiši PIB i karticu**, PIB `12345` | `PIB ima 9 cifara.`; PLATI off |
| PIB `109876541`, kartica `4200042` | PLATI on (no name needed), nothing to save |
| **PLATI KARTICOM FIRME** | `buyerId` `10:109876541`, `50:4200042`; receipt printed and closed; message `Račun izdat · kartica firme 4200042 · PIB 109876541`; nothing saved |
| again, search `taxi`, **+ Dodaj klijenta** | modal `Novi klijent`, type fixed `10 · PIB · domaće pravno lice`, Naziv firme `taxi`; **SAČUVAJ KLIJENTA** off |
| PIB `109876541`, Naziv firme `Taxi Sever d.o.o.`, kartica `4200042`, **SAČUVAJ KLIJENTA** | the modal closes; `Taxi Sever d.o.o. · PIB 109876541` picked, the chip `4200042` picked; message `Klijent sačuvan: Taxi Sever d.o.o.`; PLATI on; the firm is in Klijenti |
| the request | `buyerId` `10:101234569`, `buyerCostCenterId` `50:6666666`, one payment `Voucher` 239,98 |
| another firm picked after a card | the card is cleared; type or pick again |
| `Gotovina 100` already entered, **Korporativna kartica** | the dialog adds `Unete uplate se poništavaju.`; after **PLATI KARTICOM FIRME** the receipt has only the payment Vaučer 239,98 |
| Naplata of an advance | **KORP. KARTICA** is not shown |

Klijenti screen (`PC-Klijenti`): moved to the [client tests](../klijenti/README.md): a PIB already saved
[K-04](../klijenti/k-04-duplikati.md), a new firm with a card [K-02](../klijenti/k-02-novi-klijent-po-vrsti.md),
the matični broj [K-03](../klijenti/k-03-formati-i-provere.md), `Računi` [K-07](../klijenti/k-07-racuni.md), cards and
**Blokirana** [K-08](../klijenti/k-08-korporativne-kartice.md), the Naplata modal `Novi klijent`
[K-11](../klijenti/k-11-novi-klijent-u-naplati.md).
