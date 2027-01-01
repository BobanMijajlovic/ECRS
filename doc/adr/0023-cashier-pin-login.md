# ADR-0023: Cashiers: PIN login on the sale screen, to know who sold what

- Status: Accepted 2026-12-24
- Date: 2026-12-03
- Updated: 2026-12-10: cashier levels (Menadžer, Kasir), the cashier report only on the web,
  the Kasiri and Kasir screens on the till, login off means no cashiers at all, the default Menadžer (PIN 1111), a forgotten PIN reset on the web
- Updated: 2026-12-12: no cashier ID on the till (internal key only); the name on the receipt
  is required, at most 16 characters, and is a column in the Kasiri list; the Kasir page is
  the cashier form, read only except the PIN; PIN rules for sync and inactive cashiers; the
  login toggle moved from Podešavanja to the Kasiri list, which is always in the menu
- Updated: 2026-12-11: Zaključi dan removed (ADR-0024), so it no longer logs out
- Amended: 2027-01-01: the PIN is stored as it is, not hashed; the full name is at most 36
  characters
- Builds on: ADR-0020 (the cashier on the receipt, roles), ADR-0006 (sync)

## Context

- The shop wants to know which cashier worked when, and what each one sold: reports by
  cashier. ADR-0020 puts the logged-in cashier on the receipt, but doesn't say how
  cashiers are set up or how they log in.
- Cashiers work on touch screens without a keyboard, often in a hurry, and they change during
  the day on the same till.
- This is about **who is working and what they sold**. Access control is kept to two cashier
  levels (below); per-cashier permissions are not part of it.
- The till stays simple: it records every login and logout, and the detailed reports by
  cashier are on the web, from the same data.
- The design is on the Mali 1024×768 canvas ("ECRS · Mali 1024×768 (15″)"): `Prijava`,
  `PC-Kasiri` (the list with the login toggle, and one form for a new or changed cashier and,
  as `mode="kasir"`, for a Kasir's own data).

## Decision

- **Cashier login is a shop setting, on or off**: one toggle in the **Kasiri list header**,
  next to NOVI KASIR (user's decision 2026-12-12; Podešavanja no longer has Kasiri). **It is
  off by default.** While it is on, only a Menadžer sees the list, so only a Menadžer can turn
  it off.
  - **Turning it on needs at least one active cashier with level Menadžer.** Without one the
    toggle can't be switched on, and the list says why (user's decision, 2026-12-12).
  - **One cashier always exists** (user's decision, 2026-12-10):
    - It has the name `Menadžer` (also on the receipt), the level Menadžer and the default
      PIN `1111`. It is ADR-0020's first user, created with the shop.
    - Turning login on needs no extra step, since this cashier exists. The others are then
      added in Kasiri.
    - The Menadžer can change the default name and PIN at any time. While the PIN is still
      `1111`, the Kasiri list shows a warning to change it.
  - **On:** the sale screen starts with a PIN login, and every receipt stores the cashier.
    While it is on, the last active Menadžer cannot be deactivated.
  - **Off: the till works as if cashiers did not exist** (user's decision, 2026-12-10).
    - Whoever uses the till can open every screen.
    - Nothing asks for a PIN. **The Kasiri item stays in the menu** and opens the list
      straight away, so login can be turned on there (user's decision, 2026-12-12).
    - Receipts have no cashier, nothing is logged, and there are no reports by cashier.
    - The cashiers are kept, not deleted, and come back when login is turned on again.
  - **Every change of the setting is stored** with the time and the user who made it, and
    the web report uses it to show when login was off. The till doesn't list these changes.
- **Login is needed only for the sale screen** (sale and payment). Other screens do not ask
  for it, except **Kasiri**: opened from the menu while no one is logged in, it asks for a PIN
  first, to know whether to show the list (Menadžer) or the Kasir page.
- **A forgotten PIN** (user's decision, 2026-12-10):
  - A Menadžer resets it on the web back office, and the new PIN reaches the till by sync
    (ADR-0006). The web is the easier place for a manager, and it also works when the only
    Menadžer forgot their own PIN.
  - On the till, another Menadžer can change it in Kasiri.
- **A Menadžer defines cashiers**, in the web back office or on the till in **Kasiri**, synced
  both ways (ADR-0006). Per cashier:
  - **full name**, one field (e.g. `Jovan Nikolić`)
  - **name on the receipt: required, at most 16 characters** (e.g. `Jovan N.`), printed as
    `Касир` on the fiscal receipt (user's decision, 2026-12-12)
  - **no cashier ID on the till** (user's decision, 2026-12-12). The ESIR core keys each
    cashier internally, and receipts and logins store that key, but no screen shows a number.
    The fiscal rules don't ask for one: the `Касир` field is optional free text, at most 50
    characters, and a name is fine (guide v1.17, 16 П3; `answers/cashier-field.md`)
  - **PIN: exactly 4 digits, unique in the shop.** The PIN alone says who logs in, so on
    every save (new cashier or PIN change) the PIN is checked against all other cashiers, and
    a taken PIN is refused (`Ovaj PIN je zauzet`, without saying whose it is). The manager
    can change a PIN at any time or take a generated free one. (User's decisions, 2026-12-12:)
    - Unique in the shop, not per till, since cashiers sync to every till and the web.
    - **An inactive cashier's PIN stays taken**, so a cashier made active again never
      shares a PIN with someone else.
    - **Two tills offline can give the same PIN.** When they sync, the change that reaches
      the backend first wins. The other cashier keeps their old PIN, and their till shows a
      warning to choose a new one.
  - **active / inactive:** an inactive cashier cannot log in. Cashiers are deactivated, never
    deleted, so their receipts and work log stay.
  - **level:** Menadžer or Kasir (below).
  - **when the cashier was last changed** (time only). There is no history of changes for
    now (see Open).
- **Cashier levels** (user's decision, 2026-12-10). Two for now, more can be added later. They
  are ADR-0020's Manager and Cashier roles; Support is not a cashier level.
  - **For now, the levels differ only in cashiers**: the Kasiri list and what the
    form lets them change. A Kasir can open every other screen. What else is Menadžer-only is decided later
    (see Open).
  - **Menadžer** sees and changes all cashiers on the **Kasiri** page and can give the
    Menadžer level to another cashier.
  - A Menadžer **cannot change their own level or status**. So the shop always keeps at least
    one active Menadžer, as ADR-0020 requires ("never an ESIR without a manager").
  - **Kasir** sees only themselves, on the **Kasir** page: the same cashier form with their
    own data, **everything read only except their own PIN** (unique, as above).
- **Kasiri page (Menadžer only):** only the list, with full name, name on the receipt, level, last
  login and status. A cashier who never logged in shows `—`. Search, and a Status filter (Svi, Aktivni,
  Neaktivni).
  - Tapping a row, or its pencil icon, opens **Izmeni kasira**; **NOVI KASIR** opens the same
    form empty.
  - The form takes the place of the list; it is not a modal. It has ODUSTANI and SAČUVAJ, and
    Esc works as ODUSTANI.
  - Fields: full name, name on the receipt (required, at most 16 characters) next to a
    preview of the `Касир` line, PIN (Prikaži/Sakrij, Novi slobodan PIN), and Nivo and Status in one row.
  - The form fits 1024×768 without scrolling.
  - Nivo and the Status filter are our own drop-down lists, not the system `<select>`. A tap
    outside or Esc closes them.
- **The menu item Kasiri** opens the Kasiri list for a Menadžer and the Kasir page for a Kasir
  (user's decision, 2026-12-10). A shortcut from the sale screen header can come later.
- **Kasiri has two screens, the list and the cashier form** (user's decision, 2026-12-12).
  New cashier, change a cashier and the Kasir page are all that one form:
  - Menadžer, new or another cashier: every field can be changed.
  - Menadžer, their own data: everything except Nivo and Status.
  - Kasir, their own data (the **Kasir page**): only the PIN; the rest is shown read only,
    with the `Касир` preview. The earlier list of their last 10 logins and logouts is dropped.
- **Login on the till:** a numeric keypad (1–9, 0, C, ⌫) and four dots. **The fourth digit
  logs in**, no Enter. A wrong PIN clears the dots and shows `Pogrešan PIN`.
- **Changing the cashier:** the login screen is always open to the next cashier. When a
  cashier is logged in and another cashier enters their PIN, **the current cashier is logged
  out and the new one logged in**, in one step. The same PIN again just continues.
  - The sale screen header shows the logged-in cashier (initials and name on the receipt); tapping it
    opens the login screen to change the cashier. On the canvas it first opens the `Kasir`
    modal: all text in capitals, **ZATVORI** red with white bold text, a little apart from the
    buttons above it (user's decision, 2026-12-09).
  - The login screen shows who is logged in, since when, an **Odjava** button and
    **Nastavi na prodaju**.
- **What is stored (in the ESIR core, synced to the back office):**
  - **every receipt stores the cashier who issued it** (the internal key, and the name
    printed as `Касир`)
  - **every login and logout, with the time, the till and how it ended**: logout, or taken
    over by another cashier (named). This is required, always,
    while login is on; it is
    stored on the till first and synced like receipts, so it works offline. The till stores
    the till ID even where the till's screens don't show it, because the web report needs it.
  - from these: time worked per cashier, number of receipts and turnover per cashier.
- **The till has no reports by cashier** (user's decision, 2026-12-10). Detailed reports are
  only on the web, so the till stays simple. The Kasiri list shows no hours or receipts.
- **Report "Rad kasira"** (web back office only, not in Izveštaji on the till):
  - period: today, yesterday, this week, last month, or from–to dates
  - cashiers: all, one, or any selection
  - totals (turnover, receipts, time worked, average receipt) and one row per cashier: shifts,
    time worked, receipts, turnover, average receipt, receipts per hour
  - with one cashier selected, the list of their shifts (day, till, login–logout, duration,
    receipts, turnover, how it ended)
  - receipts issued while login was off are a separate row, **Bez kasira**, and the report
    says when in the period login was off
  - print and CSV export
- **The ESIR core checks the PIN** (`auth.login`) and keeps the session; the UI only sends
  the digits (ADR-0020).

## Consequences

- Reports by cashier (receipts, turnover, hours) come from data every receipt and every
  login already has, and they are built once, on the web, for all tills.
- The till needs no report screens for cashiers; the logins are seen only in the web
  report.
- Two levels cover who may change cashiers; adding a level later means a new entry in the
  Nivo list and in the ESIR core's role check, not a new screen.
- Changing cashiers is one PIN, with no separate logout first.
- 4 digits are quick to type but weak: a colleague who sees a PIN can sell under it. Fine for
  knowing who worked; not a security control. A lockout after wrong attempts can be added
  without changing the screen.
- Unique PINs per shop limit a shop to 10,000 cashiers, which is never a limit in practice.
- An open receipt is kept when the cashier logs out (amendment 2027-01-01 below). Open: who may
  continue it; automatic logout after inactivity; shifts and cash-up per cashier.
- Open, later: which other screens and functions are Menadžer-only, and whether ADR-0020's
  per-cashier permissions (price change, refunds) stay or levels replace them. Until then a
  Kasir can do everything except cashiers.
- Open, later: a history of changes to cashiers (who changed whose level, status or PIN, and
  when). For now only the time of the last change is kept, to keep the database small.

## Alternatives considered

- **Pick your name from a list, then the PIN:** one more tap, and PINs could repeat; but the
  list shows every cashier's name on the till.
- **Log out first, then log in:** an extra step at every change, and forgotten logouts put
  sales on the wrong cashier.
- **Longer PIN or password:** safer, but slower and needs a keyboard.
- **Cards or keys (RFID, iButton):** fast and safer, but needs hardware on every till.
  Possible later, next to the PIN.

## Amendment 2027-01-01: the PIN is stored as it is

A cashier's PIN is stored as typed, not as a hash (user, 2027-01-01).

- The table itself refuses a taken PIN, with a unique constraint on the PIN.
- Why: the PIN says who sold what; it doesn't guard money or the card. A 4-digit PIN has only
  10,000 values, so a hash of it is quickly guessed anyway. On the till `esir.db` is
  encrypted (ADR-0005).
- Unchanged: the PIN is in no answer and no event to the UI, and in no log.
- This is not about the card's PIN, which is never stored (ADR-0037).

## Amendment 2027-01-01: the full name is at most 36 characters

A cashier's full name has at most 36 characters (user, 2027-01-01). The name on the receipt
stays at most 16.

## Amendment 2027-01-01: a cashier deactivated while logged in

User's decision, 2027-01-01. It matters only while cashier login is on.

- **The till learns of it at the next sync** (ADR-0006). Offline, nothing changes until then.
- **No automatic logout.** The cashier goes on working, and issues receipts under their own name,
  until they log out or another cashier takes over. After that their PIN no longer logs in.
- **The till says so:** the status button on Prodaja turns red, and its dialog explains that the
  cashier is deactivated and can't log in again after logging out. Receipts are not blocked.
- Why: a logout in the middle of work stops the sale in front of the buyer, and deactivating is
  about who may log in, not about stopping a sale.

## Amendment 2027-01-01: an open receipt stays after logout

User's decision, 2027-01-01.

- **Logout is always allowed**, also with a receipt that isn't issued yet. No receipt is ever half
  issued: until it is sent to the PFR it is only a list of items on the till.
- **That receipt is kept as a held receipt** (ADR-0026, rule 4), and can be opened and finished later.
- Open: whether any cashier may continue it or only the one who started it. Proposal: any
  cashier, and the receipt carries the one who issues it, as every receipt does.
