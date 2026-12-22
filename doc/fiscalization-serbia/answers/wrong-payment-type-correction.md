# Wrong payment type on a ПП (cash vs card) - how to correct

- Questions: Is a wrong payment type a "грешка" cancelled by ПР (own PIB) + new ПП? Which payment type does the cancelling ПР carry? Other prescribed correction? КР? Daily report / cash totals?
- Checked: 2026-12-14T20:45Z

## Rules
- Guide v1.17 sec. 9.3 p. 45 (lines 1960-1967) and Obaveze 2025-01 p. 26-27 (lines 959-1010) speak of "грешка у рачуну" in general; no list of errors, wrong payment type is neither named nor excluded. Remedy is only cancellation ПР/АР (own PIB, reference, all items, quantities, prices) then "нови исправан рачун".
- Payment type of the cancelling ПР: not stated in text. The only sample has payment = cash, whole amount (guide p. 45-46). No rule says "same as original".
- No other correction of a receipt exists in docs: no edit, no payment-type-only correction; a ПП is final once PFR signs it. Transaction types only sale and refund/cancel (Pravilnik 31/21 čl. 3 st. 1 tač. 2).
- КР: not mentioned for cancellation; КР only in sec. 9.6 pp. 49-51 for a cash ПР as proof "уместо Налога за Исправку". Not required by cancellation text.
- TaxCore help warning: cancellation only if no payment was received; otherwise a standard Refund — taxcore-en/Cancellation-of-a-Fiscal-Invoice.txt:3. Here payment was received (only by another means), so it is borderline; Serbian guide does not carry this warning. The jurisdiction guide wins ("always check your jurisdiction's Technical Guideline").
- Daily report / cash totals: nothing in guide v1.17, Pravilnik, Obaveze, taxcore-en on how a drawer total relates to PFR payment totals; the PFR sums per payment type from signed receipts. Reconciliation of drawer vs PFR is our own matter, not prescribed.
- Pravilnik čl. 6 st. 2: ESIR must be able to disable Card/Check/Instant (then entered as cash) - a prevention measure, not correction (refund-full-requirements.md).

## Practice of other systems (not a rule)
- Not searched.

## Open
- Which payment type the cancelling ПР carries when the original was card (and a fortiori when the error is the payment type itself): PURS-QUESTIONS 36.
- Whether a wrong payment type counts as "грешка у рачуну" for cancellation, versus requiring a plain refund (TaxCore warning): not an open question yet. Suggest adding to PURS-QUESTIONS 36.
- Whether PFR checks payment type of ПР against the original: not documented (refund-and-cancellation-pp.md).
