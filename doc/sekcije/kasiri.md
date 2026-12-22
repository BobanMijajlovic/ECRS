# Kasiri: what the section contains

- Status: decided and drawn, 2026-12-12 (ADR-0023 and ADR-0020 still Proposed)
- For: anyone reviewing the section, and the coding agent that implements it
- Canvas: "ECRS · Mali 1024×768 (15″)", page **Kasiri** (the small info icon before the page title opens this text, in Play mode)

This is the point-by-point summary of the Kasiri section. Each point says what the user can do,
the rules, where it is decided, where it is drawn, and which issue builds it. The ADRs are the
source of truth: if this text and an ADR disagree, the ADR wins and this text is fixed.

To review: read point by point and write what is missing or wrong next to the point's number
(a comment on the canvas board, or in the chat). A change is decided first, then written into
the ADR, the canvas and this text together.

## 1. Opening Kasiri

- **What the user can do:** open Kasiri from the menu, to manage cashiers (a Menadžer) or to see
  their own data (a Kasir).
- Kasiri has two screens: the list (point 2) and one cashier form (points 5 to 7). A new
  cashier, changing a cashier and a Kasir's own data are all that one form.
- The menu item `Kasiri` is **always there**, also while login is off. Podešavanja has no
  Kasiri.
- **Login off:** Kasiri opens the list straight away, without a PIN.
- **Login on:** a Menadžer gets the list, a Kasir gets their own form (`Moj nalog`, point 7).
  When no one is logged in, Kasiri first asks for a PIN, to know which of the two to show. That
  is the `Prijava` keypad; it has no board of its own on the Kasiri page.
- A shortcut from the sale screen header can come later.
- Decided: ADR-0023 "Login is needed only for the sale screen", "The menu item Kasiri", "Kasiri
  has two screens". Drawn: boards **Kasiri**, **Kasir**, **Prijava kasira** (the keypad, on the
  Prodaja page). Built by: no issue yet.

## 2. The cashier list (Menadžer only)

- **What the user can do:** see every cashier of the shop; open one to change it; add a new one.
- Header: `Prijava kasira` (the login toggle, point 3) next to `NOVI KASIR`.
- Columns: `Ime i prezime`, `Ime na računu`, `Nivo`, `Poslednja prijava`, `Status`, and a
  pencil. A cashier who never logged in shows `—` under `Poslednja prijava`.
- An inactive cashier's row is grey, with the status `Neaktivan`.
- **Search** by name (`Ime kasira`). **Filter** `Status:` `Svi`, `Aktivni`, `Neaktivni`, each with
  its count. It is our own drop-down list, not the system `<select>`; a tap outside or Esc closes
  it. Beside them: `N kasira · M aktivnih`.
- Tapping a row, or its pencil, opens `Izmeni kasira`; `NOVI KASIR` opens the same form empty.
- The list shows no hours, receipts or turnover: reports by cashier are only on the web (point 11).
- Messages above the list: the PIN 1111 warning (point 4), why login can't be turned on
  (point 3), and after a save `Kasir <ime> je dodat. Prijavljuje se PIN-om na ekranu prodaje.`
  or `Kasir <ime> je izmenjen.`
- The text under the list says what login does in its current state (point 3).
- Decided: ADR-0023 "Kasiri page (Menadžer only)", "The till has no reports by cashier". Drawn:
  board **Kasiri**. Built by: no issue yet.

## 3. Prijava kasira: login on or off

- **What the user can do:** turn cashier login on or off for the whole shop.
- The switch `Prijava kasira` in the list header, next to `NOVI KASIR`. **Off by default.**
- **On:** the sale screen starts with a PIN login, and every receipt stores the cashier. Only a
  Menadžer sees the list, so only a Menadžer can turn login off. The last active Menadžer can't
  be made inactive. Message on turning it on:
  `Prijava kasira je uključena. Ekran prodaje počinje prijavom PIN-om.`
- **Off: the till works as if cashiers did not exist.** Anyone opens every screen, nothing asks
  for a PIN, receipts have no cashier, nothing is logged, and there are no reports by cashier.
  The cashiers are kept and come back when login is turned on again. Message:
  `Prijava kasira je isključena. Kasa radi bez kasira: računi nemaju kasira i ništa se ne beleži.`
- **Turning it on needs at least one active Menadžer.** Without one the switch is disabled and the
  list says `Za uključivanje prijave uključite ili dodajte bar jednog aktivnog menadžera.`
- Every change of the setting is stored with the time and the user who made it; the web report
  uses it to show when login was off. The till doesn't list these changes.
- Decided: ADR-0023 "Cashier login is a shop setting, on or off". Drawn: boards **Kasiri**,
  **Kasiri · jedini menadžer je neaktivan**. Built by: no issue yet.

## 4. The default cashier Menadžer

- **One cashier always exists**, created with the shop: the name `Menadžer` (also on the
  receipt), the level Menadžer and the PIN `1111`. It is ADR-0020's first user ("never an ESIR
  without a manager").
- So turning login on needs no extra step. The others are then added in Kasiri.
- A Menadžer can change its name and PIN at any time. While an active cashier still has the PIN
  `1111`, the list warns: `<ime> još koristi početni PIN 1111. Promeni ga u izmeni kasira.`
- A fresh till shows only this cashier, login off, and the PIN warning.
- Decided: ADR-0023 "One cashier always exists", ADR-0020 "By role". Drawn: board
  **Kasiri · nova kasa**. Built by: no issue yet.

## 5. A new cashier and changing one

- **What the user can do:** a Menadžer adds a cashier (`NOVI KASIR` → `Novi kasir`) or changes
  one (`Izmeni kasira`).
- The form takes the place of the list; it is not a modal. It fits 1024×768 without scrolling.
  `ODUSTANI` and `SAČUVAJ`; Esc works as `ODUSTANI` (it first closes an open drop-down list).
- `Ime i prezime`, required, one field (`Jovan Nikolić`).
- `Ime na računu`, required, at most 16 characters (`Jovan Nikolić` → `Jovan N.`), with the
  counter `n/16`. Beside it the preview `Na fiskalnom računu` · `Касир: Jovan N.`. Left empty, it
  is refused on `SAČUVAJ` with `Upišite ime na računu`.
- `PIN (4 cifre)`, required (point 6), with `Prikaži` / `Sakrij` and `Novi slobodan PIN`.
- `Nivo` (`Menadžer`, `Kasir`, each with a line saying what it may do) and `Status`
  (`Aktivan` | `Neaktivan`) in one row. `Nivo` is our own drop-down list, not the system
  `<select>`; a tap outside or Esc closes it.
- `SAČUVAJ` stays disabled until the full name and a free 4-digit PIN are entered.
- **No cashier ID on the till.** The ESIR core keys each cashier internally, and receipts and
  logins store that key, but no screen shows a number (point 10).
- **Inactive:** the cashier can't log in. Cashiers are made inactive, never deleted, so their
  receipts and work log stay.
- Only the time of the last change is kept, no history of changes.
- Changes reach the other tills and the web by sync, both ways.
- Decided: ADR-0023 "A Menadžer defines cashiers", "Kasiri page (Menadžer only)", "Kasiri has two
  screens". Drawn: board **Kasiri** (tap a row or `NOVI KASIR`). Built by: no issue yet.

## 6. The PIN

- **Exactly 4 digits, unique in the shop** (not per till, since cashiers sync to every till and
  the web). The PIN alone says who logs in.
- On every save (new cashier or a changed PIN) the PIN is checked against all other cashiers. A
  taken PIN is refused without saying whose it is. Under the field: `Unesi PIN od 4 cifre.`,
  `PIN mora imati tačno 4 cifre.`, `PIN je slobodan.`
- `Novi slobodan PIN` puts in a generated free PIN and shows it.
- **An inactive cashier's PIN stays taken**, so a cashier made active again never shares a PIN.
- **Two tills offline can give the same PIN.** When they sync, the change that reaches the
  backend first wins. The other cashier keeps their old PIN, and their till shows a warning to
  choose a new one (the warning is not drawn yet).
- **A forgotten PIN:** a Menadžer resets it on the web, and the new PIN reaches the till by sync;
  this also works when the only Menadžer forgot their own. On the till another Menadžer can
  change it in Kasiri.
- 4 digits are quick but weak: a colleague who sees a PIN can sell under it. It is for knowing
  who worked, not a security control.
- Decided: ADR-0023 "PIN: exactly 4 digits, unique in the shop", "A forgotten PIN". Drawn: board
  **Kasiri** (the form). Built by: no issue yet.

## 7. Levels: who changes what

- Two levels, `Menadžer` and `Kasir` (more can be added later). They are ADR-0020's Manager and
  Cashier roles; Support is not a cashier level.
- **For now the levels differ only in cashiers.** A Kasir can open every other screen; what else
  is Menadžer-only is decided later (point 12).
- **Menadžer, a new or another cashier:** every field can be changed, including giving the
  Menadžer level.
- **Menadžer, their own data:** everything except `Nivo` and `Status` (shown disabled, with
  `Svoj nivo ne možeš da menjaš.` and `Sebe ne možeš da isključiš.`). So the shop always keeps at
  least one active Menadžer.
- **Kasir, their own data** (`Moj nalog`): the same form, only the PIN can be changed. Name, name
  on the receipt (with the `Касир` preview), `Nivo` and `Status` are read only, with
  `Ime i ime na računu menja samo menadžer.`, `Nivo menja samo menadžer.`,
  `Status menja samo menadžer.` No list, and no list of their logins and logouts.
- On `Moj nalog`: `SAČUVAJ` says `Sačuvano · kase dobijaju izmene pri sledećoj sinhronizaciji`;
  `ODUSTANI` says `Izmene su poništene`.
- The ESIR core checks the level on every command; the UI only hides what the user can't do.
- Decided: ADR-0023 "Cashier levels", "Kasiri has two screens", ADR-0020 "By role". Drawn:
  boards **Kasiri**, **Kasir**. Built by: no issue yet.

## 8. Logging in and changing the cashier

- Login is needed only for the sale screen (sale and payment), and for Kasiri when no one is
  logged in (point 1).
- A numeric keypad (1–9, 0, C, ⌫) and four dots. The fourth digit logs in, no Enter. A wrong PIN
  clears the dots and shows `Pogrešan PIN`.
- Another cashier's PIN logs the current one out and the new one in, in one step; the same PIN
  again just continues. The login screen shows who is logged in, since when, `Odjava` and
  `Nastavi na prodaju`.
- The sale screen and its header belong to the Prodaja section; they are here only because
  Kasiri uses the same keypad.
- Decided: ADR-0023 "Login on the till", "Changing the cashier". Drawn: board **Prijava kasira**
  (Prodaja page). Built by: no issue yet.

## 9. What is stored while login is on

- Every receipt stores the cashier who issued it: the internal key and the name printed as
  `Касир`.
- Every login and logout, with the time, the till and how it ended: logout, or taken over by
  another cashier (named). Required, always, while login is on. Stored on the till first and
  synced like receipts, so it works offline; the till ID is stored even where no screen shows it.
- From these the web gets time worked, receipts and turnover per cashier.
- Decided: ADR-0023 "What is stored", ADR-0006. Built by: no issue yet.

## 10. The cashier on the receipt

- The fiscal receipt's `Касир` line is the logged-in cashier's `Ime na računu`. With login off
  receipts have no cashier.
- The fiscal rules don't ask for a cashier ID: the `Касир` field is optional free text, at most
  50 characters, and a name is fine (guide v1.17, 16 П3). Our limit of 16 is stricter.
- Decided: ADR-0023 "A Menadžer defines cashiers", ADR-0020 "The cashier on the receipt",
  `answers/cashier-field.md`. Drawn: board **Kasiri** (the `Касир` preview). Built by: no issue yet.

## 11. Data

- `cashiers`: the internal key, full name, name on the receipt, PIN, level, active, the time of the
  last change. Server-owned and also changed on the till, synced both ways (ADR-0006).
- `cashier_sessions`: logins and logouts (time, till, how it ended). The till's own data, pushed
  right after each event.
- The login setting and every change of it (time, user).
- The ESIR core checks the PIN (`auth.login`) and keeps the session; cashiers are changed through
  `users.*`. The UI only sends the digits and commands (ADR-0020).
- Decided: ADR-0023, ADR-0020, ADR-0006. Built by: no issue yet.

## 12. Not in this section, or later

| What | Where |
|---|---|
| Report `Rad kasira` (period, one or more cashiers, shifts, `Bez kasira`, print, CSV) | the web back office, ADR-0023, ADR-0024 |
| Cashiers on the web: adding, changing, resetting a forgotten PIN | the web back office, ADR-0023 |
| The sale screen with login, the cashier in its header, the `Kasir` modal | the Prodaja section, ADR-0023 |
| An open receipt when the cashier changes; logout after inactivity; shifts and cash-up per cashier | ADR-0023 Consequences, open |
| Which other screens are Menadžer-only; whether ADR-0020's per-cashier permissions (price change, refunds) stay | ADR-0023 Consequences, open; PLANNING 29 b |
| A history of changes to cashiers | ADR-0023 Consequences, open, later |
| A lockout after wrong PINs; cards or keys (RFID, iButton) | ADR-0023 Consequences and Alternatives, later |
| The warning to a cashier whose PIN lost an offline clash | ADR-0023, not drawn yet |

## 13. Where everything is

| What | File |
|---|---|
| Login, the setting, the list, the form, levels, PIN rules, what is stored | `doc/adr/0023-cashier-pin-login.md` |
| Roles, the first user, the cashier on the receipt, `auth.login`, `users.*` | `doc/adr/0020-five-parts.md` |
| The `Касир` field in the fiscal rules | `doc/fiscalization-serbia/answers/cashier-field.md` |
| Sync of cashiers and logins | `doc/adr/0006-sync-outbox-and-delta-pull.md` |
| `Rad kasira` on the web, reports on the till | `doc/adr/0024-sales-reports-and-day-closing.md` |
| One-line summary | `doc/adr/central-adr.md` "Cashiers and login" |
| Screen rules (48 px, capitals, colours) | `doc/adr/0031-screen-sizes-and-scaling.md`, the `ecrs-screens` skill |
| The issues that build it | none yet (`doc/issues/`) |
| Open items | ADR-0023 Consequences; `doc/PLANNING.md` 29 b |
