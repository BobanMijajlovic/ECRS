# Buyer ID on ПП/АП made from a predračun (РП)

- Questions: Must ПП/АП based on a РП carry the РП's buyerId? May it differ or be absent? Is the РП buyer binding for receipts referencing it? Does PFR/SUF check? Same for later АП/ПП in an АП chain started from РП.
- Checked: 2026-12-14T12:54Z

## Rules
- No rule says the buyer (buyerId) of a ПП/АП must equal that of the РП it references, and none forbids a different or missing one. Grep of Zakon, Pravilnik 31/21, guide v1.17, obaveze 2025-01, purs-help-sr, taxcore-en: no hit.
- The РП link is only a shown reference: Pravilnik čl. 11 st. 1 tač. 4 (ПП) and tač. 5 (АП) "када се исказује позив на јединствени редни број тог предрачуна" — pravilnik:196-207; obaveze-obveznika-2025-01.txt:944-949. They speak of "података из предрачуна", not of buyer; the buyer is not listed as data that must carry over.
- ESIR duty is only to support entering the reference: guide v1.17 П13 "ЕСИР мора подржати унос референтног броја" (:863-866, p. 24-25); ПП -> РП reference "опционо" (:1069). A binding buyer/items lock is not in the text.
- buyerId is required only where law demands identification, else optional: taxcore-en/Create-Invoice.txt:89; guide §9.6 (see buyer-data-klijenti.md). PFR/SUF validation of referentDocumentNumber is not described beyond the field itself (Create-Invoice.txt:105-117: it serves refund/copy tax-date); no buyer comparison documented. РП is "completely optional", no tax effect — taxcore-en/Invoice-and-Transaction-Types.txt:41-44.
- Advance chain: rules are about Референтни број only; the "same buyer" appears only as definition of the series ("издато истом купцу, за исти производ/услугу") — purs-help-sr/Референтни-број.txt:142. No field check, no ID rule (see advance-chain-buyer-id.md). If АП came from a РП, the same holds for later АП/АР/ПП.
- Related rule: a receipt that should have had a buyer ID can only be fixed by immediate cancel + reissue; later it is "неисправан" — guide v1.17 §9 (:2050-2058). So the buyer must be right at issue; it can't be added afterwards.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether SUF/PFR rejects ПП/АП whose buyerId differs from the referenced РП: not documented, not tested.
- Locking buyer (and items) from the РП is a design choice of ADR-0032/0029, not a PURS rule; ADR-0032 "changing buyer keeps the link" is consistent with the documents. Candidate PURS question if certainty needed (next to 30, which also concerns АП -> РП reference).
