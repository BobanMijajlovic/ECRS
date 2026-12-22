# Every issued receipt resets the sale screen; the header shows no state (design)

Approved by the user, 2026-12-07. Small change. Extends
`2026-12-07-povezan-avans-pozovi-avans-design.md`.

## Intent

The next customer always starts from an empty ordinary receipt. Nothing from the receipt just
issued (articles, a linked advance, Avans mode) may carry over and end up on someone else's
receipt.

## Rule 1: reset after issue (user's rule)

After **any** receipt is issued, ordinary (ŠTAMPAJ RAČUN) or advance (ŠTAMPAJ AVANS), linked
or not:

- the items are cleared;
- the linked advance is unlinked (no `Povezan avans` row, `Pozovi avans` shown again);
- the switch is back on **Račun**, also right after an advance was issued.

My calls, approved with the design:

- payments, the buyer (KUPAC) and the note are cleared as well;
- a failed issue (PFR error, no response) clears nothing: the cashier retries the same
  receipt (ADR-0011).

## Rule 2: the header shows no state (user's rule)

- The header holds only the title, the mode switch and actions. It never repeats state that
  the content shows (no badge such as `AVANS · K1-15 · Jelena Simić`).
- Anything linked to the receipt is one row in the content; a tap opens a dialog with all its
  details and its actions (open, remove, back, ✕).
- A "link" button exists only while nothing is linked.
- This is a rule for every screen from now on. Existing screens other than Prodaja are not
  reworked now; they follow it when they are next changed.

## Approaches

1. **Rules in ADR-0026** (cross-screen rules) plus a mention in ADR-0029, with test P-26
   (picked): one place for rules that hold on every screen.
2. A new ADR for screen layout: one more document for two rules that fit ADR-0026's
   "prevent wrong input" theme.
3. Rules only in the tests: the tests would carry decisions no ADR records.

## Where it lands

- `doc/adr/0026-guarded-input-and-plain-messages.md`: rules 1 and 2.
- `doc/adr/0029-advances.md`: one line pointing to rule 1 (the switch returns to Račun after
  an advance).
- Canvas `Main`, `M-Prodaja`: the reset already clears items, link, kind, payments, buyer and
  note; only a check is needed.
- `doc/testovi/prodaja/p-26-reset-posle-izdavanja.md` and the README index.
