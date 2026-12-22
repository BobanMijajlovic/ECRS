# Predračun status after ПП po predračunu is cancelled or refunded

- Questions: (1) is anything sent to SUF for the РП when its ПП is cancelled; does TaxCore track РП open/used; (2) may a new ПП reference the same РП; does PFR check; (3) rules on reference of the corrected ПП; (4) does a refund (ПР) touch the РП
- Checked: 2026-12-15T10:45Z (from existing answers proforma-rp.md, proforma-payment-pp.md, refund-and-cancellation-pp.md, re-grepped taxcore-en Create-Invoice/Status codes/Invoice types, purs-help-sr Референтни-број)

## Rules
- Cancellation of a ПП (guide v1.17 sec. 9.3 pp. 45-46) is one ПР (buyerId 10:<own PIB>) referencing the ПП; nothing in it concerns a РП; no step "close/cancel the РП" — see refund-and-cancellation-pp.md
- РП/РР are "completely optional", no tax effect; no status/field for open/used РП in SUF — taxcore-en/Invoice-and-Transaction-Types.txt:41-44; Create-Invoice.txt (no such field); guide v1.17 sec. 7.4 (:1599-1600). So nothing is sent for the РП on cancel or refund of its ПП
- Reference ПП -> РП is optional ("У свим осталим случајевима (нпр. Промет Продаја се позива на Предрачун Продаје) ово поље је опционо") — guide sec. 7.4 :1060; purs-help-sr/Референтни-број.txt. Pravilnik 31/21 čl. 11 st. 1 tač. 4: ПП made from predračun data shows its unique number
- No rule found that one РП may be referenced by only one ПП, nor a PFR/SUF check of it. Error codes list no "already referenced" check (Status-and-Error-Codes.txt, grep); referentDocumentNumber is just a string MaxLength 50 (Create-Invoice.txt:224). Reference is mandatory only for refund/copy and Аванс chains (Референтни-број.txt:1)
- Corrected ПП after cancellation: guide says only "издаје нови исправан рачун"; no rule that it must or must not reference the cancelled ПП or the РП (refund-and-cancellation-pp.md). Note the cancelled ПП cannot be referenced by a ПП (only refund/copy/advance chain use reference to receipts)
- Refund (ПР) of ПП by predračun: reference is to the ПП only (Pravilnik čl. 11 st. 1 tač. 1; guide sec. 9.6); no rule links it to the РП

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether PFR rejects a second ПП with the same РП reference: undocumented (no error code); same for a ПП referencing a РП when a cancelled ПП already did. Candidate PURS question (not in PURS-QUESTIONS; related 29-31 on РП).
- Status Otvoren/Realizovan/Otkazan is purely ECRS internal; documents neither require nor forbid returning to Otvoren.
