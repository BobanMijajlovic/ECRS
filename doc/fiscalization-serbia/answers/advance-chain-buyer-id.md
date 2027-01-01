# Buyer ID across an advance chain (АП → АП → АР → ПП)

- Questions: Must buyerId be the same on all receipts of the chain? May a later АП/ПП carry another PIB, another document, or none? Does PFR check it? Is buyerId mandatory on АР and on the ПП after an АП that had one?
- Checked: 2026-12-26T22:30Z

## Rules
- No document requires the same buyerId across referenced receipts, and none forbids a different or added one (Zakon, Pravilnik 31/21, guide v1.17 §9, obaveze 2025-01, purs-help-sr, taxcore-en). Chain rules speak only of Референтни број — guide v1.17 §9.1.1 p.40-41.
- "Same buyer" appears only as the description of a series: "...део истог трансакционог низа (тј, је издато истом купцу, за исти производ/услугу), морају бити повезани Референтним бројем" — purs-help-sr/Референтни-број.txt:142. No field check follows from it.
- A fiscal receipt must contain the buyer's PIB when the buyer is a legal person or entrepreneur, expressly including received advances — Zakon čl. 5 st. 2 tač. 5, sources/zakon-...txt:44. So each АП and the ПП of a firm's deal needs its PIB; dropping it is a breach.
- Data of receipts issued to those buyers goes to SEF "по испуњењу техничких услова" — Zakon čl. 10а st. 1. No rule on matching buyers between receipts there.
- АР (refund): buyerId mandatory — purs-help-sr/ИД-купца.txt ("обавезна информација за рачуне рефундације"); guide v1.17 §9.6 p.50 (worded for money returned).
- ПП after an advance: no rule of its own; mandatory only by čl. 5 / legal identification duty, else optional — taxcore-en/Create-Invoice.txt:89.
- A wrong receipt is fixed by АР/ПР with the seller's own PIB and a new correct receipt. A missing buyer ID can be added this way only if cancelled immediately after the sale — guide v1.17 §9.3 p.45-46 (same in obaveze 2025-01). Changing the buyer on a later chain receipt does not correct an earlier АП.
- TaxCore: no chain consistency check and no error code for it is described — taxcore-en/Create-Invoice.txt, Status-and-Error-Codes.txt.

## Open
- Whether SUF/PFR rejects a different buyerId later in the chain: not documented, not tested. ADR-0029 "locked from chain" is a design choice, not a PURS rule.
- buyerId on a closing АР that is not given to the buyer: PURS-QUESTIONS 25. Reference chain variants: PURS-QUESTIONS 26.
- VAT / e-invoicing law consequences of differing PIBs in SEF: outside fiscal rules, not researched.
