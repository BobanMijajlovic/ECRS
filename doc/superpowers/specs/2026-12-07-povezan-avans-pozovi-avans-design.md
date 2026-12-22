# Povezan avans hides Pozovi avans (design)

Approved by the user, 2026-12-07. Small change.

## Intent

**Pozovi avans** on the sale screen exists only to link an advance to what is being rung up.
Once an advance is linked, it is shown as the `Povezan avans` row at the top of Stavke računa,
so the button has nothing left to do and must not be there. The cashier gets the button back
only by taking the advance off the receipt.

## The rule

- **Pozovi avans** is shown only when no advance is linked and the screen is not Naplata.
- A linked advance hides it in both modes:
  - **Račun:** the advance is spent on this receipt, partly or fully;
  - **Avans:** this payment is added to the old advance.
  Switching Račun / Avans keeps the link, so the button stays hidden.
- It comes back when:
  - the cashier removes the link: tap the `Povezan avans` row → dialog → **Ukloni sa računa**;
  - any receipt is issued: everything resets and the next receipt starts with no linked
    advance (user's confirmation, 2026-12-07).
- The dialog's ✕ and **Vrati se na račun** change nothing: the link stays, the button stays
  hidden.

## Goals and non-goals

- Goal: one way in (Pozovi avans) and one way out (Ukloni sa računa) for a linked advance.
- Non-goal: changing what a linked advance does to the receipt (ADR-0029).
- Non-goal: the header badge `AVANS · …` and `Nazad u Avanse` (not part of this ask).

## Approaches

1. **Hide when any advance is linked** (picked): one condition, the same in both modes.
2. Keep the button and let it replace the linked advance: two ways to change the link, and a
   replace step the cashier never asked for.
3. Disable the button instead of hiding it: the user asked for it not to exist.

## Where it lands

- ADR-0029, "Finding a chain (Pozovi avans)": the rule above.
- Canvas "ECRS Sale Screen Concepts": `Main` (16″, 11″, 9″) and `M-Prodaja` (phone). Today
  the button hides only for a link on Račun; it must also hide for a link on Avans. After a
  receipt is issued the mock must clear the link.
- UI tests in `doc/testovi/prodaja/`: new P-25 for this rule; P-22 and P-24 brought in line
  with the current screen (no `Veži za`, no panel under the header, no ISPORUKA badge).

## Left to the builder

- Wording of the test steps, following the P-xx files.
