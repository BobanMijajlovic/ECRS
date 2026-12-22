# Refund (ПР) vs cancellation (poništavanje) of a ПП; whole vs partial

- Questions: What is sent for a refund of a whole ПП vs some lines; refundacija vs poništavanje; partial/multiple refunds, time limit, PFR check against original; КР after cash; Serbian wording
- Checked: 2026-12-14T20:35Z (cancellation section re-read against guide p. 45-46 and Obaveze p. 26-27)

## Rules
- Transaction types are only "продаја" and "рефундација, односно поништавање рачуна": one transaction type (Refund) covers both — Pravilnik 31/21 čl. 3 st. 1 tač. 2 (pravilnik:70)
- Рефундација = return of the whole or part of a payment for retail sale, or of the whole or part of an advance, for any reason; also return and replacement of goods; also VAT return to a traveller — čl. 3 st. 3 (pravilnik:74-80)
- Поништавање рачуна = correcting an error in issuing a fiscal receipt, which cannot be considered a refund — čl. 3 st. 4 (pravilnik:82-84)
- Refund must show the ПФР number of the ПП it refers to (рефундација -> "продаја"): "повраћај уплате или дела уплате ... враћање и замену добара" — Pravilnik čl. 11 st. 1 tač. 1 (Obaveze obveznika 2025-01 p. 31, lines 927-935); ESIR must require the reference (П12) — Guide v1.17 sec. 5 (line 859)
- Refund request (money back to buyer): invoiceType 0 (Normal), transactionType 1, buyerId e.g. "20:0023456" (mandatory), referentDocumentNumber = PFR number of the ПП, referentDocumentDT = its PFR time, payment, items (sample repeats the original line, quantity 1, price 7000, same label Ђ), printed as "ПРОМЕТ - РЕФУНДАЦИЈА", item total with minus sign, Реф. број / Реф. време lines — Guide v1.17 sec. 9.6, pp. 49-50 (lines 2279-2365). Ref DT is optional by PURS help but used to compute tax at the original's date — purs-help-sr/Референтно-време.txt; taxcore-en/Create-Invoice.txt:115
- Cash refund: right after the ПР issue a КР (invoiceType 2, transactionType 1, reference = the ПР number/time, same buyerId and items, signature line of the buyer), kept by the cashier as proof "уместо Налога за Исправку" — Guide v1.17 sec. 9.6, pp. 49-50
- Non-cash refund (card/account): no ID document or JMBG needed, the buyer's receipt/account number is enough — Obaveze obveznika 2025-01 p. 31 (lines 1175-1182). Whether PFR then accepts a ПР without buyerId: not settled (PURS-QUESTIONS 21)
- Поништавање (error) = same invoice kind: ПР (or АР) with buyerId "10:<seller's own PIB>", referentDocumentNumber = the wrong receipt, ALL items, quantities and prices of the wrong receipt ("комплетан рачун"); then issue the correct ПП — Guide v1.17 sec. 9.3, p. 45 (lines 1960-1967); Obaveze obveznika 2025-01 p. 26-27 (lines 959-1007). Sample: payment amount equals the receipt, paymentType 1 (cash)
- Buyer ID missing on the wrong receipt: may be cancelled and reissued with ID only immediately after the sale; later reissue with buyer ID is invalid — Obaveze obveznika 2025-01 p. 27 (lines 1001-1010)
- Buyer that is entrepreneur/legal entity: the taxpayer must have proof the buyer was told of the cancellation (VAT) — guide p. 45-46 (line 2043ff)
- Partial refund: allowed by definition ("дела уплате"), a ПР with only the returned items; the sample shows an item-level ПР, no rule that lines or quantities must equal the original — Pravilnik čl. 3 st. 3
- TaxCore help (not in Serbian guide): cancellation exists as Buyer ID = seller TIN, or documentFunction=CancellationInvoice (field is in Create-Invoice request); only for Normal/Advance; "Issue a cancellation invoice only if no payment has been received. If payment has already been received ... issue a standard Refund invoice" — taxcore-en/Cancellation-of-a-Fiscal-Invoice.txt:1-6, Create-Invoice.txt:807. Serbian guide prescribes the own-PIB method only.
- Cancellation, exact text (guide sec. 9.3 pp. 45-46): sample ПР has invoiceType 0, transactionType 1, buyerId 10:<own PIB>, referentDocumentNumber + referentDocumentDT (original's PFR number and time), payment = cash, amount = whole receipt, all items; print "ПРОМЕТ - РЕФУНДАЦИЈА", "ИД купца: 10:<PIB>", "Реф. број", "Реф. време", items with minus total, a free remark line under the item; no КР is shown or mentioned for a cancellation (КР only in sec. 9.6). Applies to АП and ПП alike ("Аванс-Продаја или Промет-Продаја" -> "Аванс-Рефундација или Промет-Рефундација").
- Guide wording says "may" ("може да поништи"); Obaveze p. 26 headline is "Обавеза поништавања" (obligation). No deadline in either text, except buyer-ID reissue: only "непосредно након извршеног промета".
- Buyer ID: on the cancelling ПР it is always the seller's own PIB (not the original's buyer). Reissued correct ПП may carry a buyer ID the original lacked only immediately after the sale; otherwise the new receipt is "неисправан" (čl. 5 st. 2 in vezi čl. 15 st. 1 tač. 2 and st. 2-4 Zakona) — guide p. 46; Obaveze p. 27.
- Correct receipt afterwards: a new ПП (sale); no reference to the cancelled one prescribed (the example only says "издаје нови исправан рачун"). Cancelling a wrong ПР: guide p. 45 text (another ПР with own PIB referencing the wrong ПР, then the correct refunds) — the sentence says the correct ones are "Аванс-/Промет-Рефундација са референцом на ... Продаја" — PURS-QUESTIONS 22.
- Informing the buyer: only for buyer that is entrepreneur / legal entity (income/profit-tax payer): taxpayer must HAVE PROOF of informing; may reduce VAT by VAT on the cancelled receipt under the VAT law. Natural-person buyer: no proof required — guide p. 45-46; Obaveze p. 27. Form of proof not prescribed.
- Cancelling a ПП after an advance (АП -> АР -> ПП): not in docs (PURS-QUESTIONS 35).

## Practice of other systems (not a rule)
- Not searched.

## Open
- Several partial refunds on one ПП, sum <= original: documents neither allow nor forbid explicitly (partial refund is allowed by čl. 3 st. 3); no cumulative-limit rule found.
- Time limit for a refund: none found in Pravilnik, guide v1.17, TaxCore help, Obaveze 2025-01. The reference may be to a receipt of a previous fiscal system (format XXXXXXXX-<module id>-<no>) — purs-help-sr/Референтни-број.txt:3.
- Whether PFR/SUF checks that refunded items/amount do not exceed the original: not documented; TaxCore error codes contain no such check (Status-and-Error-Codes.txt). Not an existing PURS-QUESTIONS item.
- Must payment type/amount match the original: not stated. Samples use the same payment as the original; the "money back the way it came" is only implied by the card note above. Not settled.
- Must item names/prices/labels equal the original in a partial refund: not stated; only full cancellation (sec. 9.3) requires all items, quantities, prices. Tax label rate at refund: PURS-QUESTIONS 20.
- Wrong ПР cancelled by another ПР with own PIB: PURS-QUESTIONS 22. Reference across other PFR/card: PURS-QUESTIONS 15.
