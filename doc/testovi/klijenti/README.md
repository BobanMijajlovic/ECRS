# Testovi: clients (Klijenti)

UI scenarios of the Klijenti section: the list on the Klijenti page, the client form by its
document type, accounts, corporate cards, deleting a client or turning it off, and the two Naplata
dialogs that find and add clients ([ADR-0021](../../adr/0021-payment-screen.md) "Client form by
type", "A saved client keeps its identity", "A client is deleted only if it was added on this till
and no receipt carries it", "Klijenti", "Novi klijent from the search", "TRAŽI KLIJENTA",
"Korporativna kartica", "Formats"; the codebook in
[ADR-0025](../../adr/0025-refunds-returns-and-exchanges.md); PLANNING 35, 37, 38; the matični
broj of a saved client stays editable, user's decision 2026-12-13). What the section
contains: [klijenti.md](../../sekcije/klijenti.md). Design: `PC-Klijenti` (page Klijenti) and
`Main` (Naplata) on the canvas "ECRS · Mali 1024×768 (15″)".

Clients used (every test starts from them unless it says otherwise):

| Client | Document | Matični broj / Dodatno | Računi | Korporativne kartice | Receipts | `dodat_na_kasi` |
|---|---|---|---|---|---|---|
| Prevoz Jović d.o.o. | 10 · PIB 101234569 | MB 20123450 | 160-0000000123456-54 Banca Intesa, 265-1040310000123-77 Raiffeisen banka | 6666666 Kamion NS-123-AB, paid with; 6666667 Kombi NS-456-CD, blocked, paid with; 6666668 Milan Jović, never paid with | yes | false |
| Taksi Beograd d.o.o. | 10 · PIB 103456781 | MB 21456780 | 340-0000000098765-67 Erste Bank | 20: 8800101–8800120 (8800104 Ana Ilić); 8800107 and 8800114 blocked | yes | false |
| Gradnja Plus d.o.o. | 10 · PIB 108765434 | MB 21765430 | 205-0000000045678-18 NLB Komercijalna banka | 7700012 Marko Petrović, paid with | yes | true |
| Agro Bačka d.o.o. | 10 · PIB 106543219 | MB 21543216 | — | — | no; **inactive** | true |
| Poljoprivredno gazdinstvo Marković | 14 · PIB 107654324 | MB 08654328 | 325-0000000900200-97 OTP banka | — | yes | false |
| Petar Nikolić | 16 · BPG 712345678901 | MB 55123457 | — | — | no | false |
| OŠ „Vuk Karadžić“ Novi Sad | 12 · 102345675:12345 | MB 17654327 | — | 9900101 Kancelarija, never paid with | yes | false |
| Hans Müller | 30 · Strani pasoš C01X00T47 | Dodatno `ambasada Nemačke` | — | — | no | true |

`dodat_na_kasi` is true for a client added on a till and false for one that came down from the
server (ADR-0006); a client saved by a test on the till has it true.

Other numbers (check digits valid unless said): PIB not in Klijenti `109876541`, `111222339`; a wrong
PIB `101234567`; a matični broj not in Klijenti `21987653`, a wrong one `20123451`; accounts
`170-0000000555777-16` (short `170-555777-16`, UniCredit Bank), `155-0000000004242-88` (Halkbank),
`160-0000000777777-80` (Banca Intesa), `265-0000000333333-78` (Raiffeisen banka),
`999-0000000012345-73` (bank code not in the list); cards `8600000000017` (13 digits), `4200042`,
`4300043`.

Buttons are written as the screen shows them (the page's buttons are capitals); messages are quoted
as the screen shows them. "Off" means the button is greyed and does nothing. "No line" means no
explanatory text under a field or card: the hints come back later behind an info icon
(PLANNING 37), so a test fails if one is shown.

## Every unique number: three duplicate checks

A number that must be unique is tested for a duplicate in three places: **on the same record**,
**on another record**, and **on an inactive record** (an inactive client keeps all its numbers).
A test that adds such a number points here and covers the three, or says which test does.

| Unique number | On the same record | On another record | On an inactive record | Tests |
|---|---|---|---|---|
| Card number, across all cards of the shop | `Kartica … je već na spisku ove firme.` (a blocked card too; the Naplata modal: `Ista kartica je upisana dva puta.`) | `Kartica … već pripada firmi …. Proveri broj.` | the same message, with the inactive client's name | K-08, K-11, K-13 |
| Bank account, across all clients | `Isti račun je upisan dva puta.` | `Račun … već postoji kod klijenta …. Isti račun ne može da bude kod dva klijenta.` | the same message, with the inactive client's name | K-07, K-11 |
| PIB, across 10, 12 and 14 | not a duplicate: the client's own PIB, kept when its type moves between 10, 12 and 14, shows no message | `Klijent sa ovim PIB-om već postoji. Nađi ga u listi klijenata.` | the same message | K-04, K-06, K-11 |
| Type and number, the other types | not a duplicate: the client's own number | `Klijent sa ovim dokumentom već postoji. Nađi ga u listi klijenata.` | the same message | K-04 |

A number that was removed is free again: a deleted client's numbers, accounts and cards (K-12), a
deleted card (K-13), a removed account (K-07).

| Part | Test | What it checks |
|---|---|---|
| A. Klijenti page | [K-01](k-01-lista-i-pretraga.md) | The list, its search (name, document, matični broj, Dodatno, card), an inactive client greyed |
|  | [K-02](k-02-novi-klijent-po-vrsti.md) | A new client (the page `Klijenti / Novi klijent`): the five groups of the form by the document type, JMBG not saved, no hint lines |
|  | [K-03](k-03-formati-i-provere.md) | Formats and checks: PIB and matični broj check digits, JBKJS, BPG 12 digits, letters, card numbers |
|  | [K-04](k-04-duplikati.md) | Duplicates: one PIB across 10, 12 and 14; other types by type and number; same, other and inactive client |
|  | [K-05](k-05-promena-vrste.md) | A saved client, with or without receipts: the number locked, matični broj and name by group, type only among 10, 12, 14; the type free before the first save |
|  | [K-06](k-06-klijent-sa-racunima.md) | A client with receipts: the same locks, the name changed while receipts keep theirs, no delete |
|  | [K-07](k-07-racuni.md) | Bank accounts: mod-97, bank from 3 digits (optional), not on two clients (an inactive one too), always removable |
|  | [K-08](k-08-korporativne-kartice.md) | Corporate cards: only 10, 12, 14; digits ≤ 13; unique in the shop; status as text, the note with 0 or 1 card |
|  | [K-09](k-09-aktivan.md) | `Aktivan` in the header: an inactive client stays in the list and is not offered at the till |
|  | [K-12](k-12-brisanje-klijenta.md) | Deleting a client: only with `dodat_na_kasi` and no receipt; the four cases; the confirmation and `Obrisano: …` |
|  | [K-13](k-13-izmena-kartice.md) | `Izmena kartice`: Opis, the number read-only, block and unblock, delete only an unused card, duplicate numbers |
| B. Naplata | [K-10](k-10-trazi-klijenta.md) | `Traži klijenta`: search by anything a client has, inactive clients left out, ＋ |
|  | [K-11](k-11-novi-klijent-u-naplati.md) | The `Novi klijent` modal from Traži klijenta and from the corporate card |

The buyer on the receipt (KUPAC, type buttons, keypad) is P-07; paying with a corporate card is P-09.
