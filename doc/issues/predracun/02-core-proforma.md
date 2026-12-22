# feat(proforma): predračun record and rules in the core

- Status: approved by the user, 2026-12-15; change approved 2026-12-15 (poništavanje); not yet on GitHub (no repository yet)
- Area: Predračun
- Depends on: 1, the PFR core (ADR-0011, no issue yet), artikli 1, klijenti 3

## Goal

Issuing and cancelling a predračun, and its record and statuses, in `pos-domain` and `esir.db`, so the UI only sends commands (ADR-0032). Scenarios: [testovi/predracun.md](../../testovi/predracun.md).

## Acceptance criteria

- Table `proformas`:
  - the РП's PFR number and time, items and prices, buyer, `vazi_do`;
  - the account used and the note, the stored journal text;
  - the РР's number and time and the status (`otvoren`, `u_avansu`, `realizovan`, `otkazan`);
  - links to the ПП and АП made from it.
- `Otvoren · istekao` is computed, not stored.
- **`proforma.issue`:**
  - sends `invoiceType: Proforma`, `transactionType: Sale`, the items and the optional `buyerId`;
  - payment: one element `{ amount: 0, WireTransfer }`, decided in one place; if the PFR refuses amount 0, the same place sends the total (PURS 29, P-07);
  - refused without a valid account, with its own code (P-06);
  - Važi do is a number of days or a date; the default comes from Firma;
  - stock, sales, cash, tax and presek are not changed (P-40).
- **`proforma.cancel`:**
  - allowed only while the predračun is `otvoren` and nothing is linked (P-31);
  - sends an РР: `Proforma` + `Refund`, a reference to the РП (number and time), the same items, and the same `buyerId` or none (P-30, P-30a);
  - without the PFR's answer, nothing changes (P-30c).
- **`proforma.list`:**
  - the list for this till only (P-34);
  - search by PFR number, firm, PIB or a scanned QR, and a period;
  - the count of open, not expired predračuni (P-33).
- **`proforma.load`:** loads the items (read-only) and the buyer into a sale linked to the predračun; when `vazi_do` has passed, it returns a warning code (P-14).
- **The ПП from a predračun:**
  - carries `referentDocumentNumber` / `referentDocumentDT` of the РП;
  - payment is whatever was actually paid;
  - the status becomes `realizovan` (P-10, P-11);
  - changing the buyer keeps the link (P-13).
- **`sale.clear`** drops the link, and the predračun stays open (P-12).
- **Refund and poništavanje of a ПП from a predračun** (ADR-0032 "Refund or cancellation of a receipt made from a predračun"):
  - poništavanje puts the predračun back to `otvoren` (after an advance, `u_avansu`), with the ПП and its ПР in its history;
  - a refund leaves it `realizovan`;
  - the correct ПП references the same РП, decided in one place (SANDBOX-TESTS 37) (P-42–P-44).
- Every refusal returns its own code, which the UI turns into the ADR's message.
- Unit tests for the rules above (scenarios A, B and D).

## Out of scope

The advance from a predračun (issue 3), printing (issue 4), screens (issues 5–7), another till (PLANNING 28).
