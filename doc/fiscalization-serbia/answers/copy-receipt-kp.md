# Copy receipt (Копија: КП / КР)

- Questions: What must a КП contain, how is it issued/printed (request fields, ОВО НИЈЕ ФИСКАЛНИ РАЧУН, size), copy limit, КР vs КП, reprint without PFR vs new signed document
- Checked: 2026-12-13T08:19Z

## Rules
- A copy is a fiscal document that is NOT a fiscal receipt; it is a copy of a ПП or АП, issued at the same time as the original or later ("издаје, односно преузима накнадно"), for the taxpayer's or buyer's needs — Pravilnik 31/21 čl. 2 st. 4 tač. 1, st. 5 (sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:28-35)
- Must be visibly different from a fiscal receipt: remarks „КОПИЈА" and „ОВО НИЈЕ ФИСКАЛНИ РАЧУН"; the latter cannot be changed or erased and uses a font at least twice the size of the other text — Pravilnik čl. 2 st. 8 tač. 1 and 4, st. 9 (pravilnik:46-57); Guide v1.17 sec. 7.4 П10 (~line 1130) with sample line "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" below the totals (guide:2412-2425)
- Reference to the original is mandatory: КП references the ПП/АП, КР references the ПР (позив на јединствени редни број) — Pravilnik čl. 11 st. 1 tač. 3; Guide v1.17 П12 "Копија Продаја: обавезно" (guide:1231), П6 (~1060)
- Request: invoiceType Copy (2); transactionType Sale (КП) or Refund (КР); referentDocumentNumber mandatory for all copies, = SDC invoice number of the original in format requestedBy-signedBy-Ordinal (max 50); referentDocumentDT optional, = PFR time of the original, only together with the number, used to calc taxes at the original's date (else current rates) — taxcore-en/Create-Invoice.txt:105-117; purs-help-sr/Референтно-време.txt
- Printed: Реф. број and Реф. време lines; header "КОПИЈА - ПРОДАЈА" / "------ КОПИЈА - РЕФУНДАЦИЈА ------"; items, total, payment, tax table; ПФР време, ПФР број, a new number; QR — guide:2398-2430 (sample КР)
- A copy gets a NEW SDC invoice number, is signed by the PFR, does not affect tax liability — taxcore-en/Invoice-and-Transaction-Types.txt:39
- Buyer ID on a copy: the ESIR must support it. П3 (КП with buyer ID): mandatory for ESIR classes 2 (basic) and 3 (advanced), optional for 4 (own use); П4 (КР with buyer ID): mandatory for 2, 3, 4, optional for 1 (vending); П12 (КП): mandatory for 2, 3, optional for 4 — Guide v1.17 sec. 7.4 (guide:1206-1231). Class numbers 1-4 read as vending, basic, advanced, own use (inferred from the order in sec. 7.2.3).
- Items/payments: samples repeat the original's items, quantities, amounts, payment and tax (КР sample shows the same items and Готовина as the ПР). No document states a rule that they must be identical, but a copy of a ПП/ПР is meant to reproduce it — guide:2398-2428 (inference from sample)
- КР specifics: after a cash ПР/АР a КР with a buyer signature line ("Потпис купца: ____") is issued at once and stays with the cashier as proof; for card/non-cash refunds no КР — Guide v1.17 sec. 9.6 (guide:2363, 2439-2442, 2286)
- Copy support is required in the Basic and Advanced ESIR classes (КП, КР); not in vending — Guide v1.17 sec. 7.2.3 (guide:570-600)
- Reprint: TaxCore says the copy "needs to be processed by either E-SDC or V-SDC if one is available"; the fix for printer failure is a reprint option (manual or automatic) or a QR on the customer display — taxcore-en/Issuing-Copy-Invoice-In-Case-of-Power-Outage-or-Printer-Spooler-Failure.txt

## Practice of other systems (not a rule)
- Not searched.

## Open
- No limit on the number of copies found in any source (Pravilnik, guide v1.17, TaxCore help); every copy is a new signed document, so none is needed.
- Whether a plain reprint of the stored original journal, without the PFR, is allowed: not settled. Only the TaxCore remark above (copy is processed by the PFR) and PURS-QUESTIONS 17 (reprint after printer failure = КП/КР?).
- Whether the PFR checks that a copy's items/payments match the original: not documented.
- Pravilnik čl. 2 st. 5 "накнадно ... за потребе обвезника" — nothing says who may ask or how often.
