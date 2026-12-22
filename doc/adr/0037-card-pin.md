# ADR-0037: The card PIN: when it is asked, where it lives, the PIN screen

- Status: Accepted 2026-12-15. Amended 2026-12-16 (the PIN dialog blocks the till; keypad),
  2026-12-17 (the PIN also on L-PFR Monitor)
- Date: 2026-12-15
- Builds on: ADR-0011 (L-PFR and V-PFR), ADR-0015 (L-PFR, PIN in RAM, error codes), ADR-0020
  (`pfr.pin`, `pfr.status`, `pfr.status_changed`), ADR-0026 (rule 5: the PIN once per start;
  plain messages), ADR-0028 (changing the card), ADR-0031 (screen rules)
- Amends: ADR-0026 rule 5 (its last line, the V-PFR)
- Sources: [card-pin-lpfr-vpfr.md](../fiscalization-serbia/answers/card-pin-lpfr-vpfr.md),
  [pfr-mode-lpfr-vs-vpfr.md](../fiscalization-serbia/answers/pfr-mode-lpfr-vs-vpfr.md)

## Context

- **The law, the pravilnik and the uredba say nothing about the PIN.** The rule is only in the
  technical guide and the TaxCore pages.
- **Guide v1.17, sec. 18 „Забрањене функције“ П4:** „Л-ПФР не сме нигде да складишти ПИН код,
  осим у радној меморији. Када се Л-ПФР рестартује, оператер/касир мора поново да унесе ПИН
  код.“
- **The protocol between the ESIR and the L-PFR already covers the PIN** (TaxCore, Verify PIN
  and Get Status):
  - `GET /api/v3/status` has `isPinRequired`.
  - Any call made without a PIN returns `1500`.
  - The ESIR sends the PIN with `POST /api/v3/pin`: 4 ASCII digits.

  | Code | Meaning |
  |---|---|
  | `0100` | PIN correct |
  | `1300` | No card in the reader |
  | `1500` | PIN required |
  | `2100` | Wrong PIN |
  | `2110` | Too many wrong tries: the card is locked for good |
  | `2806` | PIN in the wrong format |

- **The PIN is valid until the card is taken out or the L-PFR is switched off.** The ESIR
  doesn't send it again before each receipt.
- **Not in the documents:** how many wrong tries lock the card, and any time limit on an
  entered PIN (SANDBOX-TESTS 40, 41).
- We found no public manual of another Serbian ESIR or L-PFR that describes PIN entry or a
  "remember the PIN" option.

## Decision (user's decisions, 2026-12-15)

### The rule

1. **The PIN is never stored:** not on disk, in a database, in settings or in a log. There is
   no "remember the PIN" option.
   - The L-PFR keeps it in RAM while it runs (ADR-0015).
   - The ESIR keeps it only until it has sent it to the L-PFR. The UI clears the typed digits
     as soon as they are sent.
2. **The ESIR asks for the PIN only when the L-PFR says so,** in the standard way, the same as
   every other L-PFR error:
   - `/status` returns `isPinRequired: true`, or
   - any call returns `1500`.

   This covers the start of the PC or the L-PFR, a restart of the L-PFR and a card put in
   again. Closing our UI or logging a cashier out doesn't ask again (ADR-0026 rule 5).
3. **The same rule works with a third-party L-PFR,** because it uses only the official
   protocol.
4. **Any cashier may type the PIN** (ADR-0020).
5. **The V-PFR:**
   - With the `.pfx` file there is no card PIN. The certificate, its password and the PAC stay
     as ADR-0011 decided (imported once, OS key store): they are stored, for now (user's
     decision, 2026-12-15). The guide has no storage rule for them.
   - With a card as the V-PFR's certificate (later, open in ADR-0011), the card's PIN follows
     rules 1–4: the same PIN unlocks the card's secure element and its PKI applet.

### The PIN screen

- **When it opens:** a dialog over whatever screen is open, when the ESIR core reports that
  the PIN is required (`pfr.status_changed`). On the start of the till it shows before the
  first sale.
- **What it has:**
  - The title `PIN kartice` and one line: `Unesi PIN bezbednosne kartice (4 cifre).`
  - Four places that fill with dots. The digits are never shown.
  - Our keypad with digits only, `⌫` and `C` (ADR-0003). A hardware keyboard's digits work too.
  - `POTVRDI`, enabled only with 4 digits. The PIN is not sent on the fourth digit by itself:
    every wrong try counts toward locking the card, so the cashier confirms.
  - `KASNIJE` (and Esc) closes the dialog.
- **Without the PIN no receipt is issued on the L-PFR:** `NAPLATI` and the other issuing
  buttons are disabled with `Unesi PIN kartice` next to them, and a tap on that line opens the
  dialog again. The rest of the till (lists, reports, articles) works.
- **While the PIN is checked:** the keypad and buttons are disabled, with `Proverava se…`.
- **Outcomes** (ADR-0026 rule 10; codes only behind `Detalji`):

  | L-PFR answer | What the cashier sees |
  |---|---|
  | `0100` | The dialog closes. Nothing else |
  | `2100` | The dots are cleared. `PIN nije tačan. Pokušaj ponovo. Posle više pogrešnih pokušaja kartica se trajno zaključava.` |
  | `2110` | No keypad. `Kartica je zaključana zbog pogrešnih PIN-ova. Računi se ne mogu izdavati. Zatraži novu karticu od Poreske uprave.` with a button to Podešavanja → `L-PFR` (ADR-0028; the Kartica page until 2026-12-17) |
  | `1300` | No keypad. `Kartica nije u čitaču. Ubaci karticu.` The PIN entry comes back by itself when the card is in |
  | `2806` | Can't happen: the field takes only 4 digits (ADR-0026 rule 1) |
  | No answer | `L-PFR nije povezan.` as on the other screens (ADR-0025) |

- We don't show how many tries are left: the number isn't in the documents (SANDBOX-TESTS 40).

## Amendment 2026-12-16: the PIN dialog blocks the till

User's decisions, 2026-12-16. They replace the parts of "The PIN screen" above that say otherwise.

- **With the L-PFR, the PIN dialog blocks everything until the PIN is in.**
  - There is no `KASNIJE`, and Esc doesn't close it.
  - The "work on, `NAPLATI` disabled, `Unesi PIN kartice`" state is gone.
  - It still opens only when the L-PFR asks (`isPinRequired` / `1500`), over any screen, and
    the PIN is still never stored.
- **The keypad is the sale screen's keypad:** the same key size and look; `1`–`9`, `C` and a
  double-width `0`; no `⌫`. A fifth digit clears the four places and starts a new PIN.
  `POTVRDI` looks like `NAPLATI`, and the title is a green chip.
- **The PIN dialog has only its PIN states:** entry, checking, wrong PIN. Every other L-PFR
  error (`1300` no card, no answer, `2110` locked, …) is not a PIN matter. It locks every
  section except Podešavanja and shows a banner with `PODEŠAVANJE PFR` (ADR-0011, amendment
  2026-12-16). This replaces the outcome table above for those codes; the locked card no
  longer has a button to the Kartica page.
- **No L-PFR button in any header.** The PFR's state and setup live only in the PFR tab of
  Podešavanja (ADR-0011, amendment 2026-12-16).

## Amendment 2026-12-17: the PIN can also be typed on L-PFR Monitor

User's decision, 2026-12-17. Nothing in the rules says where the operator types the PIN: the
guide only requires RAM-only storage and a new entry after a restart (18 П4), and the protocol
gives `/pin` to the ESIR. Both ways are allowed, and both end in the same place: the L-PFR
sends the PIN to the card and keeps it in RAM.

- **Two ways in, one state.** The ESIR sends `/pin` as above. L-PFR Monitor (Windows, Linux)
  and the L-PFR's own screen on Android send the PIN to the service over the local channel
  (named pipe or Unix socket, ADR-0015), never over the network. Neither stores it.
- **Whoever is first unlocks.** The ESIR sees `isPinRequired: false` on its next `/status`
  poll, within 3 s (ADR-0011 amendment 2026-12-17), and its PIN dialog closes by itself; the
  same for Monitor when the ESIR typed it.
- **A wrong PIN counts toward the lock wherever it comes from,** so Monitor has the same
  four places, the same warning text, and `POTVRDI` instead of sending on the fourth digit.
- **Why keep both:** with a third-party ESIR that does not call `/pin` after a restart,
  Monitor is the only way; with our ESIR, the cashier never has to leave the till.

## Consequences

- One trigger (`isPinRequired` / `1500`) instead of our own rules for "start", "morning" or
  "card changed": the ESIR can't ask too often or too rarely, and it behaves the same with any
  L-PFR.
- A cashier who closes the dialog can't issue receipts until the PIN is typed, but is not
  locked out of the till.
- A locked card stops sales on the L-PFR until a new card comes. A V-PFR set up as the second
  PFR still works (ADR-0011).
- ADR-0026 rule 5 no longer says "With the V-PFR, no card PIN is used".

## Open

- **Wrong tries before the lock, and whether a correct PIN resets the count:** SANDBOX-TESTS
  40.
- **One card for both the L-PFR and the V-PFR:** SANDBOX-TESTS 42.

## Alternatives considered

- **"Remember the PIN" (encrypted on disk or in the OS key store):** forbidden by 18 П4.
- **Ask at every start of our UI:** more typing than the guide asks for. The L-PFR is a
  service that keeps running, and typing the PIN every morning is a known complaint
  (ADR-0026).
- **Send the PIN on the fourth digit:** one tap fewer, but a slip of the finger is a spent
  try on a card that locks for good.
