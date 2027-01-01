# feat(receipts): buyer and corporate card on the receipt

- Status: approved by the user, 2026-12-12; first criterion changed by the user 2026-12-29; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

A receipt points to its buyer in the client list, and a corporate card pays a receipt as guide §9.4 and Pravilnik 49/22 čl. 2a require (ADR-0021 "Korporativna kartica").

## Acceptance criteria

- The buyer is stored apart from the receipt, in `receipt_buyers`, only when the receipt has one (`doc/DATABASE.md` §6): the kind of ID as sent, the `customer_id`, the optional buyer field. No name and no number as text; they are read from the client, whose number never changes (issue 1).
- A buyer typed only by PIB is saved as a client without a name, with no step for the cashier, and the receipt points to it.
- A buyer who may not be a client (JMBG, kinds 11 and 15) is the one case with the ID as text in `receipt_buyers`; whether it is kept at all is decided with the `receipts` table.
- Deactivating a client changes no receipt already issued; a changed name shows on the list of receipts, not on the fiscal text.
- The first receipt with a client sets its `has_receipts`.
- Paying with a corporate card:
  - Promet Prodaja, one payment Vaučer for the whole receipt;
  - the buyer is the client's own ID (`10:PIB`, `12:PIB:JBKJS`, `14:PIB`; a company typed new: `10:PIB`);
  - the optional field is `50:` with the card number;
  - a blocked card or an inactive client is refused;
  - payments entered before are dropped;
  - not on an advance or a receipt from one.
- Tests for each case.

## Out of scope

The Korporativna kartica dialog (Naplata issues), the monthly Promet Refundacija (PLANNING 20).
