# Klijenti: what the section contains

- Status: decided and drawn, 2026-12-13 (ADR-0021, ADR-0025, ADR-0029 and ADR-0020 still Proposed; ADR-0006 and ADR-0034 Accepted)
- For: anyone reviewing the section, and the coding agent that implements it
- Canvas: "ECRS · Mali 1024×768 (15″)", page **Klijenti** (the small info icon before the page title opens this text, in Play mode)

This is the point-by-point summary of the Klijenti section. Each point says what the user can do,
the rules, where it is decided, where it is drawn, and which issue builds it. The ADRs are the
source of truth: if this text and an ADR disagree, the ADR wins and this text is fixed.

To review: read point by point and write what is missing or wrong next to the point's number
(a comment on the canvas board, or in the chat). A change is decided first, then written into
the ADR, the canvas and this text together.

## 1. Opening Klijenti and the list

- **What the user can do:** open Klijenti from the main menu (the item after Artikli), see every
  client of the shop, find one, open it to change it, add a new one.
- Klijenti is the shop's base of clients: **every buyer with its document** (a company with a PIB,
  a school with PIB and JBKJS, a farm, a foreigner with a passport). They are the same clients that
  `Traži klijenta` finds and `Novi klijent` adds in Naplata (point 8).
- Header: `Klijenti`, the counts `N klijenata · M korporativnih kartica`, and `NOVI KLIJENT`
  (point 3).
- **Search** in one field: `Naziv, broj dokumenta, matični broj ili kartica`. It finds any document
  number. A row found by something other than its name or number says what matched under the name
  (`Matični broj …`, `Dodatno: …`, `Kartica … · <opis>`). Nothing found:
  `Nema klijenta za „…“. Proveri naziv ili broj dokumenta, ili dodaj novog klijenta.`
- Columns: `Naziv`, `Dokument`, `Računi`, `Korporativne kartice`.
  - `Dokument` is the type and the number: `10 · PIB 101234569`, `30 · Strani pasoš X1234567`;
    a `12` shows as `PIB:JBKJS`.
  - `Računi` and `Korporativne kartice` are counts (`2 računa`, `2 kartice · 1 blokirana`), or `—`.
- The rows are sorted by name. A tap anywhere on a row opens the client (point 4).
- **An inactive client stays in the list**, greyed, with `neaktivan` after its name (point 7).
- Under the list: `Dodir na red otvara klijenta za izmenu · KUPAC i korporativna kartica u Naplati
  biraju iz ove liste`.
- Decided: ADR-0021 "Klijenti", "A client is deleted only if it was added on this till and no
  receipt carries it". Drawn: boards **Klijenti**, **PC-Klijenti** (all three layouts). Built by:
  issues 1 (search), 4.

## 2. The client form by type

- **What the user can do:** fill in a client; the form shows only the fields its document type
  needs.
- **One form.** The document type decides the fields by its group; the group's name is the label
  of the form's first card:

| Card label | Types | Number | Name field | Matični broj / Dodatno | Računi | Korp. kartice |
|---|---|---|---|---|---|---|
| `Firma` | 10 | PIB, 9 digits | `Naziv firme` | `Matični broj` | yes | yes |
| `Budžetski korisnik` | 12 | PIB 9 and JBKJS 5, two fields | `Naziv ustanove` | `Matični broj` | yes | yes |
| `Poljoprivredno gazdinstvo` | 14, 16 | PIB 9 / BPG 12 | `Naziv gazdinstva` (14), `Nosilac gazdinstva` (16) | `Matični broj` | yes | 14 only |
| `Fizičko lice` | 13, 20, 21, 22, 23 | the document's number | `Ime i prezime` | `Dodatno` | no | no |
| `Strano lice` | 30–36, 40 | the document's number | `Ime i prezime` (40: `Naziv`) | `Dodatno` | no | no |

- `Vrsta dokumenta *` is one field that opens the modal `Vrsta dokumenta` (point 3); never a
  native dropdown.
- A field label too long for its column (`Diplomatska legitimacija *`) wraps to a second line,
  still left of the field; it is never cut with `…`.
- **Formats** of the number (the type's codebook, guide v1.17 §9.8):
  - PIB 9 digits (`10`, `14`) with its check digit (ISO 7064 MOD 11,10);
  - `12` PIB 9 (with the same check digit) and JBKJS 5 digits, in two fields (`PIB *`,
    `JBKJS *`), shown and sent as `12:PIB:JBKJS`;
  - `16` BPG exactly 12 digits;
  - `13`, `20`, `21`, `23` digits only, no fixed length;
  - `22`, `30`–`36`, `40` letters and digits, up to 20, letters upper case.
  - A wrong number says why under the field (`PIB ima 9 cifara.`,
    `PIB nije ispravan: proveri cifre.`, `JBKJS ima 5 cifara.`, `BPG ima 12 cifara.`,
    `Samo cifre.`, `Samo slova i cifre.`).
- **Required: type, number, name** (`Naziv firme`, `Ime i prezime`… by the group).
- **One slot, two meanings:** `Matični broj` (8 digits with its check digit, mod 11, optional;
  `Matični broj ima 8 cifara.`, `Matični broj nije ispravan: proveri cifre.`) for 10, 12, 14, 16; `Dodatno` (free text, up to 50, optional) for the others. `Dodatno` is a note for
  the shop, never printed or sent to the PFR. In `esir.db` they are two columns, `maticni_broj` and
  `dodatno`. Changing the type to one whose slot is the other one clears it; between types with
  the same slot it stays.
- **No JMBG is saved.** `11` JMBG preduzetnika and `15` JMBG fizičkog lica are shown in
  `Vrsta dokumenta` but disabled, with `JMBG se ne čuva — upiši ga na računu.` The Kupac form still
  takes them for one receipt (point 8). A refund never identifies a natural person by JMBG
  (ADR-0025).
- **The same type and number can't be saved twice** (`Klijent sa ovim dokumentom već postoji.`).
- **One PIB is one client across 10, 12 and 14**, an inactive one included: a PIB already saved
  under any of them can't be saved again under another (`Klijent sa ovim PIB-om već postoji. Nađi
  ga u listi klijenata.`).
- **No explanatory line on the form** (what goes on the receipt, which fields can't change): these
  hints come back later behind an info icon (PLANNING 37).
- Decided: ADR-0021 "Client form by type", "Novi klijent from the search", "Formats", "A saved
  client keeps its identity", ADR-0025 "The buyer's ID". Drawn: boards **Izmena klijenta**, **Novi klijent · ista strana, prazna**.
  Built by: issues 1, 5.

## 3. A new client

- **What the user can do:** add a client, from Klijenti or from any place in Naplata that needs
  one.
- **Two layouts, one set of rules:** on Klijenti, `NOVI KLIJENT` opens the client form as its own
  page (the same form as Izmena, empty); in Naplata, the modal `Novi klijent` (title a green chip)
  is opened by the add button in `Traži klijenta` (point 8) and `+ Dodaj klijenta` in the
  Korporativna kartica dialog. Both have the same fields, rules and messages: the modal also shows
  the type's group and cleans the number as the page does.
- **The document type comes first**, as one field (`Izaberi vrstu dokumenta ▾`). A tap opens the
  modal `Vrsta dokumenta`: all nineteen types in four columns, each with its code and who it is
  for, on one screen without scrolling; `◂ NAZAD` in the last row closes it without a pick. `11` and
  `15` are disabled (point 2).
- The type starts on **10 · PIB**. From the Kupac form the buyer's type is preselected, unless it is
  11 or 15, then 10 · PIB. From the corporate card the type is fixed to PIB
  (`10 · PIB · domaće pravno lice`, no picker).
- Then the fields of the type's group (point 2), with `Računi` (`+ Dodaj račun`) only for 10, 12,
  14, 16 (point 5) and, for the types with cards, `Korporativne kartice`
  (`+ Dodaj korporativnu karticu`). A new client whose type changes to one without accounts drops
  the accounts typed so far. The same on the page and in the Naplata modal.
- What was typed in the search comes along: digits as the number, text as the name.
- The modal: `OTKAŽI` / `SAČUVAJ KLIJENTA`, 20 px apart (the page: `NAZAD` / `SAČUVAJ`, point 4).
  `SAČUVAJ KLIJENTA` stays off until type, number and
  name are valid and nothing repeats.
- **Saved from a receipt**, the client is picked at once (the Kupac form gets its type and number)
  and the search closes. From the corporate card the company is picked in the dialog with its first
  card.
- The bank of an account is the same in both (point 5).
- Decided: ADR-0021 "Novi klijent from the search", "Klijenti", "Korporativna kartica". Drawn:
  boards **Novi klijent · ista strana, prazna**, **Naplata** (`KUPAC` → `TRAŽI KLIJENTA` → add,
  in Play). Built by: issues 1, 5 (the page), 6 (the modal).

## 4. Changing a client

- **What the user can do:** open a client from the list and change it.
- The form takes the place of the list, as a full page: `Klijenti / Izmena klijenta` and the name
  on top, the switch `Aktivan` (point 7), `NAZAD` and `SAČUVAJ`. Then the cards: the group's card
  (point 2), in the right column `Računi (N)` (point 5, types 10, 12, 14, 16) with the card
  `Brisanje klijenta` under it when the client can be deleted (point 7), and, for the types with
  cards, `Korporativne kartice (N)` (point 6).
- A form with neither `Računi` nor `Brisanje klijenta` has no right column: its first card spans
  the full width.
- `SAČUVAJ` is off until something changed and the form is valid. After it the list comes back with
  `Sačuvano: <naziv>`. `NAZAD` goes back to the list.
- **A saved client keeps its identity**, with or without receipts: once saved, its number (PIB,
  BPG or the document's number) never changes; the form shows it read-only, drawn like the name
  field (label above, a full-width field under it).
  - The types with `Matični broj` (**10, 12, 14, 16**) may still change the name and the
    `Matični broj` (optional, often entered later, checked as on a new client; PLANNING 35, decided
    2026-12-13).
  - A **12** may also change its `JBKJS`: still required, 5 digits, checked as on a new client. The
    PIB is the client's key and stays read-only.
  - The type moves only between the PIB types **10, 12 and 14**, because the PIB stays the same (12
    then asks for the JBKJS; leaving 12 drops it); the other types are disabled in the picker,
    with `Sačuvan klijent menja vrstu samo između 10, 12 i 14.` A saved **16** keeps its type,
    shown read-only.
  - The other types (**13, 20–23, 30–36, 40**: no PIB, no matični broj) keep their type and
    number but may change the name (`Ime i prezime`, 40: `Naziv`): the fiscal receipt carries only
    the buyer ID, never the name.
  - Always editable: `Matični broj` (10, 12, 14, 16), `Dodatno`, bank accounts (10, 12, 14, 16),
    corporate cards (add, edit, block) and `Aktivan`.
  - **A PIB typed wrong** stays with its client: that client can be renamed (name, matični broj,
    JBKJS) to the real holder of that PIB, and the right PIB is added as a new client.
  - Any other mistake is fixed by deleting the client while it can be deleted and adding it again;
    otherwise it is turned off and a new client is added (point 7).
- A client with corporate cards can't move to a type without cards: those types are disabled with
  `Klijent ima korporativne kartice.`
- Receipts already issued keep their own buyer ID and name, whatever is changed here.
- Decided: ADR-0021 "Klijenti", "A saved client keeps its identity", "Client form by type",
  PLANNING 35. Drawn: boards **Izmena klijenta**, **Izmena klijenta · budžetski korisnik (12)**,
  **Izmena klijenta · strano lice (30)**. Built by: issues 1, 5.

## 5. Bank accounts

- **What the user can do:** add any number of bank accounts to a client of the types **10, 12, 14
  and 16**, and remove them.
- **No bank account is kept for a natural or foreign person** (13, 20–23, 30–36, 40): no fiscal
  document needs the buyer's account, and it is personal data. Their form has no `Računi` card
  (on Izmena klijenta, Novi klijent and the Naplata modal `Novi klijent`), and the list shows `—`
  in `Računi`.
- A wire refund of an advance takes the account from the client's `Računi` for 10, 12, 14, 16;
  for the others it is typed in the refund dialog, for that refund only, never saved on the
  client (ADR-0029).
- `+ DODAJ RAČUN` opens `Novi račun`: `Broj računa *` and `Banka`, `NAZAD` / `POTVRDI`. An
  account is never edited in place: it is added or removed.
- **The number:** 3-13-2 digits; the short form (`160-123456-54`) is padded with zeros; the last two
  digits are the mod-97 control, checked before it is saved
  (`Neispravan broj računa: proveri cifre, poslednje dve su kontrolni broj.`).
- **Not twice**, on this client or any other: `Ovaj račun je već upisan kod ovog klijenta.`,
  `Račun … već postoji kod klijenta …. Isti račun ne može da bude kod dva klijenta.`
- **The bank is filled from the first 3 digits** (the bank code), from the list of banks that every
  till gets from the web. **It is optional:** the user types it only when the code is not in the
  list, and may leave it empty. The same on the page and in the Naplata modal `Novi klijent`.
- `OBRIŠI` on an account asks `Obrisati račun?` (`NAZAD` / `DA, OBRIŠI`); it is removed when
  `SAČUVAJ` is pressed. An account can always be removed, also one used before and from a client
  with receipts, since no receipt carries it.
- Decided: ADR-0021 "Klijenti", "Client form by type", "A client is deleted only if it was added
  on this till and no receipt carries it", ADR-0029 "Buyer ID on Otkaži avans and on the trash
  icon", PLANNING 31, 39. Drawn: boards **Izmena klijenta**, **Izmena klijenta · strano lice (30)**
  (no `Računi`). Built by: issues 1, 5 (the page), 6 (the Naplata modal).

## 6. Corporate cards

- **What the user can do:** give a client cards its people pay with, change a card's note, block
  a card, and delete a card that was never used for a payment.
- **Only for the types with a PIB: 10, 12 and 14** (not 16), because the monthly Promet
  Refundacija gathers the receipts by the company's PIB.
- `+ DODAJ KARTICU` opens `Nova korporativna kartica`: `Broj kartice *` and `Opis` (the vehicle
  or the employee, e.g. `Kamion NS-123-AB`), `NAZAD` / `POTVRDI`.
- **The card number is digits only, up to 13** (an EAN-13 barcode fits).
- **Unique across all cards of the shop**, because the shop itself issues the cards (Pravilnik
  49/22 čl. 2a): `Kartica … je već na spisku ove firme.`, `Kartica … već pripada firmi …. Proveri
  broj.`, the same words on the page and in the Naplata modal `Novi klijent`. So a scanned or
  typed number always finds one company in Naplata.
- The list: `Broj kartice`, `Opis (vozilo ili zaposleni)`, `Status`; each card one row, its status
  `Aktivna` or `Blokirana` as text. A tap on the row opens `Izmena kartice`. No cards:
  `Klijent nema korporativnih kartica.` `+ DODAJ KARTICU` is at the bottom of the card.
- **A blocked card is not offered at the till**, and typed by hand it is refused (point 8).
- **`Izmena kartice`:** the number is shown, never changed (`Broj se ne menja. Ako je pogrešan,
  obriši karticu i dodaj je ponovo.`); `Opis` can always be changed; `Aktivna` is a switch
  (`Blokirana kartica se ne nudi na kasi.`); `OBRIŠI`; `OTKAŽI` / `SAČUVAJ`.
- **A card is deleted only while no payment was made with it:** `OBRIŠI` is on
  (`Kartica nije korišćena za plaćanje, može da se obriše.`); a card used for a payment can only be
  blocked, `OBRIŠI` is off (`Kartica je korišćena za plaćanje — može samo da se blokira.`), so the
  receipts, the monthly refund and the history keep it.
- The cards keep their saved order.
- Decided: ADR-0021 "Klijenti", "Client form by type", "Korporativna kartica". Drawn: boards
  **Izmena klijenta**, **Izmena kartice · bez plaćanja**,
  **Izmena kartice · korišćena za plaćanje**. Built by: issues 1, 5.

## 7. Deleting a client, or turning it off

- **What the user can do:** delete a client that was added on the till and that no receipt
  carries; stop any other client from being offered at the till, without losing it.
- **Every client has the flag `dodat_na_kasi`:** true when it was added on a till, false when it
  came down from the server (point 9).
- **A client is deleted only if it was added on this till and no receipt carries it:** it is
  there only to fix a mistake made while entering a client, right after it. When `dodat_na_kasi`
  is true and the till's database has no receipt with the client, the form shows the card
  `Brisanje klijenta` in the right column under the `Računi` card. It holds only
  `OBRIŠI KLIJENTA` (dark red), with the help text
  `Klijenta je moguće obrisati samo dok mu nije izdat nijedan račun.` to its right.
- In every other case the card is not shown at all (not disabled), and the client can only be
  turned off.
- `OBRIŠI KLIJENTA` asks first: `Obrisati klijenta?`, the name, type and number,
  `Ovaj klijent će biti izbrisan.`, `OTKAŽI` / `OBRIŠI`. Then the list comes back with
  `Obrisano: <naziv>`.
- The switch `Aktivan` is in the page header, left of `NAZAD` / `SAČUVAJ`, with no hint line under
  it.
- An inactive client stays in the Klijenti list (greyed, `neaktivan`) and can be turned on again.
- It is not offered in `Traži klijenta`, in the Korporativna kartica dialog, or in the lookup of a
  number typed by hand in the Kupac form.
- Receipts keep their own buyer ID and name.
- Decided: ADR-0021 "A client is deleted only if it was added on this till and no receipt carries
  it", "A saved client keeps its identity", PLANNING 38. Drawn: boards **Klijenti**,
  **Izmena klijenta**, **Izmena klijenta · dodat na kasi, bez računa**,
  **Izmena klijenta · dodat na kasi, bez računa · potvrda brisanja**. Built by: issues 1, 4, 5.

## 8. Where Klijenti is used

- **The Kupac form** (Naplata, `KUPAC`): the type as buttons with `OSTALO`, the number on our
  keypad. A number typed by hand is looked up in Klijenti: when the type and the number are there,
  the form shows the client's name under the number, and the buyer bar shows the name with the
  document. 11 and 15 can be typed here, for this receipt only.
- `TRAŽI KLIJENTA` opens the modal `Traži klijenta`, one for every place that needs a client:
  - over the whole screen, the search field on top and focused, the system keyboard;
  - it searches by anything a client has: name, document number, PIB, matični broj, account,
    corporate card;
  - at most 50 rows of 64 px (name; code, type and number) with `Svi klijenti: N` (empty search)
    or `Pronađeno: N`, and `… i još N — kucaj dalje da suziš.`;
  - a tap fills the caller's type and number and closes it; `ODUSTANI` only closes it;
  - the add button at the end of the search row (`Dodaj novog klijenta`) opens `Novi klijent`
    (point 3); nothing found: `Nema klijenta za „…“. Novog dodaj dugmetom ＋.`
- `Podaci avansa` (an advance) and `Podaci predračuna` (a predračun) are the same form,
  with the same `TRAŽI KLIJENTA` and lookup; the document stays optional there.
- **The Korporativna kartica dialog** (Naplata, `KORP. KARTICA`):
  - the search `Firma ili kartica` (name, PIB, card number, registration or name on the card)
    shows `Pronađeno: N` and at most 5 companies, then `… i još N — kucaj dalje da suziš.`;
  - a picked company shows its name and PIB with `Ukloni`, and its active cards as chips under
    `Izaberi karticu` (number, under it the card's note); over 6 active cards a filter and
    `Aktivnih kartica: N`;
  - a card's full number, scanned or typed, picks the company and the card at once;
  - `+ Nova kartica` types a new one; `Sačuvaj karticu uz firmu u Klijentima` (off by default)
    keeps it with the company; then the number is checked against all saved cards of the shop,
    not only the company's (point 6): `Kartica … već pripada firmi ….`;
  - `+ Upiši PIB i karticu`: a PIB and a card number are enough to pay, nothing is saved;
  - `+ Dodaj klijenta` opens `Novi klijent`, type fixed to PIB;
  - a blocked card is refused: `Kartica … je blokirana.`
- **Paying with a corporate card** (`PLATI KARTICOM FIRME`): the whole receipt, one payment Vaučer,
  the buyer set to the client's own ID (`10:PIB`, `12:PIB:JBKJS` or `14:PIB`; a company typed new:
  `10:PIB`) and `50:<broj kartice>` in the buyer's optional field
  (`buyerCostCenterId`). Payments entered before are dropped (`Unete uplate se poništavaju.`). The
  receipt is printed and closed at once: `Račun izdat · kartica firme … · …`. Not on an advance or a
  receipt from one.
- Decided: ADR-0021 "Buyer", "TRAŽI KLIJENTA", "Novi klijent from the search", "Korporativna
  kartica", ADR-0029 (`Podaci avansa`), ADR-0032 (`Podaci predračuna`). Drawn: boards **Naplata**,
  **Naplata · Korporativna kartica**, **Podaci predračuna**. Built by: issues 3 (the receipt),
  6 (the modals); the Kupac form and the Korporativna kartica dialog themselves: Naplata issues,
  not yet.

## 9. Sync and data

- Clients, their accounts and cards are in `esir.db` (the customers table, with `maticni_broj` and
  `dodatno`).
- Every client carries the flag `dodat_na_kasi` (point 7); articles get the same flag
  (ADR-0034). How it behaves after sync is open (PLANNING 38).
- **Klijenti is edited on the till and on the web.** A client changed on both: the later change
  wins, by the record's `updated_at`, wherever it was made.
- **The list syncs only through our server**, never from till to till: a change made on the till
  goes up through the outbox right after it is saved, and comes down to the shop's other tills like
  the catalog. Offline a till uses its last copy and sends its changes later.
- Every synced record has `synced_at`: empty means not sent yet.
- v1 has one till per shop; several tills come in a later version.
- The list of banks (point 5) comes down from the web the same way.
- The UI writes clients through the ESIR core (`data.upsert`), which checks them; a buyer ID on a
  receipt is checked again by the core (`BUYER_ID_INVALID`).
- Decided: ADR-0021 "Klijenti", "A client is deleted only if it was added on this till and no
  receipt carries it", ADR-0006 (with the amendment of 2026-12-04; Consequences), ADR-0020 "How we
  change data", ADR-0025, ADR-0034, PLANNING 20, 31, 38. Built by: issues 1 (the tables), 2 (the sync), 3 (the buyer on
  the receipt).

## 10. Not in this section, or later

| What | Where |
|---|---|
| A copy of the client's name on the receipt (Računi searches by it) | proposed: audit A.5; ADR-0021 already says receipts keep their own buyer ID and name |
| Whether a matični broj may repeat across clients | open: audit A.11 |
| The monthly Promet Refundacija per company (screen, menu, v1 or not); optional by law (Pravilnik 49/22 čl. 2a st. 3) | PLANNING 20, `answers/korporacijske-kartice.md` |
| The contract with a card-holding company; the VAT invoice to it, an e-invoice in SEF, made outside the till | PLANNING 20, `answers/korporacijske-kartice.md` |
| Checking the PIB online and filling the name (a wrong PIB sends the receipt to another company through SEF) | PLANNING 12 |
| The banks screen on the web, the first list (NBS), a bank typed on the till | PLANNING 31 |
| Import of clients | not decided |
| Contact data: address, phone | open: audit A.7 (not in v1). **E-mail is in v1** (2026-12-22): the client gets an `E-mail` field and a choice `Račun kupcu`: `Samo štampan` (default), `Samo elektronski`, `Elektronski i štampan`, the last two only with a valid e-mail (ADR-0021) |
| A fixed optional field per client (an embassy `31:` with `20:`/`21:`, a refakcija `11:`) | PLANNING 23, 26 |
| A corporate card of a `12` or `14` client: which buyer ID; cards for buyers without a PIB | open: `answers/buyer-data-klijenti.md`, `answers/korporacijske-kartice.md`; no PURS question yet |
| Buyer ID on a refund to a card or account | PURS-QUESTIONS 21 |
| The flag `dodat_na_kasi`: whether it stays true after the client has synced and other tills have it, how a delete reaches the server and the other tills, "no receipt" counted only in this till's database (a receipt on another till must not be missed), the column in `esir.db` and on the server | PLANNING 38 |
| Bank accounts of natural and foreign persons: back only if the web starts matching bank statements to predračuni by the payer's account, then how they are stored and protected as personal data | PLANNING 39 |
| Hints behind one info icon in the header (what goes on the receipt, which fields can't change) | PLANNING 37 |
| Not drawn: the empty list, the sync state, a save error, leaving with unsaved changes, a long list | audit C |

## 11. Where everything is

| What | File |
|---|---|
| Klijenti, the form by type, identity, deleting and deactivating, Novi klijent, Traži klijenta, corporate cards | `doc/adr/0021-payment-screen.md` |
| The buyer ID codebook, JMBG never on a refund, the core's checks | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| `Podaci avansa`, the account of a wire refund | `doc/adr/0029-advances.md` |
| `Podaci predračuna` | `doc/adr/0032-proforma.md` |
| Sync | `doc/adr/0006-sync-outbox-and-delta-pull.md` |
| Customers in `esir.db`, how data is changed | `doc/adr/0020-five-parts.md` |
| The flag `dodat_na_kasi` on articles | `doc/adr/0034-articles-screen.md` |
| The fiscal rules: buyer ID, optional field, corporate cards, SEF | `doc/fiscalization-serbia/answers/buyer-data-klijenti.md`, `answers/korporacijske-kartice.md` |
| What we have and what is missing | `doc/audit/2026-12-12-klijenti-gaps.md` |
| Tests | `doc/testovi/klijenti/` (K-01–K-11, written 2026-12-12, before the changes of 2026-12-13), `doc/testovi/prodaja/p-07-kupac-pib-jmbg.md`, `p-09-vaucer.md` |
| Screen rules (48 px, capitals, colours) | `doc/adr/0031-screen-sizes-and-scaling.md`, the `ecrs-screens` skill |
| The issues that build it | `doc/issues/klijenti/` (01 core model, 02 sync, 03 buyer on receipt, 04 list, 05 form, 06 modals); index `doc/issues/README.md` |
| Open items | `doc/PLANNING.md` (12, 20, 23, 26, 31, 35 decided, 37, 38, 39), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (21) |
