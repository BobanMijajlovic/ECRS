# feat(prodaja): the first slice, a cash sale from the screen to the stored receipt

- Status: approved by the user, 2026-12-29; not yet on GitHub (no repository yet)
- Area: Temelj
- Depends on: 3

## Goal

One sale through every layer, so that each later section only widens a path that already
works.

## Acceptance criteria

- The Prodaja screen in Compose, as on the Mali board: the receipt list, the keypad,
  quantity × PLU entry.
- One article entered by PLU goes on the receipt; the totals come from `pos-domain`.
- Naplata with cash only; the receipt is sent to `pfr-sim` and stored in `esir.db`
  (SQLCipher) with its journal text and verification URL.
- The issued receipt is shown on the screen and found again after the app and the core are
  restarted.
- A PFR error leaves the receipt unissued and says so in plain words.
- The screen matches the board in the screenshot test.

## Out of scope

- Printing and every external device.
- Other payment types, the buyer, refunds, advances, proformas, cashier login.
- The full Artikli section (issues/artikli): here the articles are seed data.

## ADR

0011, 0012, 0020, 0021, 0026, 0027, 0031, 0041
