# feat(receipts): buyer and corporate card on the receipt

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

A receipt keeps its own copy of the buyer, and a corporate card pays a receipt as guide §9.4 and Pravilnik 49/22 čl. 2a require (ADR-0021 "Korporativna kartica").

## Acceptance criteria

- The receipt stores `buyer_id` exactly as sent, `buyer_name` at the time of issue, `buyer_cost_center`, and an optional `customer_id`. Changing or deactivating a client changes no receipt already issued.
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
