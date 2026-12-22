# Refund / copy / advance chain across a replaced PURS card or another till

- Questions: May a ПР/КП/АР signed by a new secure-element card reference a ПП/АП signed by the old card? Must a refund be signed by the same PFR/card as the original? Refund on same premises, other ESIR/till?
- Checked: 2026-12-12T22:07Z

## Rules
- A refund references the sale by its unique receipt number (позив на јединствени редни број); no condition on the issuing PFR or card — Pravilnik 31/21 čl. 11 st. 1 tač. 1 (refund -> ПП), tač. 2 (sale from advance -> АП), tač. 3 (copy -> ПП/АП)
- ESIR must require the reference number of the sale for refund and copy (П12), and support it for sale from advance/proforma (П13) — Guide v1.17 p. 24, sec. 5
- Reference fields: referentDocumentNumber (string, max 50) + referentDocumentDT; DT is used to compute taxes on the original's issue date, "refunded or copied" — taxcore-en/Create-Invoice.txt:105-117
- Advance chain: each next АП references the previous receipt; АР references the last АП; final ПП references the АП/АР — Guide v1.17 ~line 1817-1822; Obaveze obveznika 2025-01 lines 782-794
- Card change: L-PFR must not stop internet/local reading of data from internal memory when the card is changed (П22) — Guide v1.17 p. 32
- Nothing in the sources says the refund must be issued by the same PFR/card/ESIR as the original, nor forbids a different one. Nothing defines "same till" via card UID/signedBy.
- Nothing found about a refund on same premises but another ESIR/till; no prohibition and no permission.

## Practice of other systems (not a rule)
- Not searched on the web; documents give no hint of a restriction.

## Open
- Not settled by documents whether the PFR/SUF validates the reference against its own journal or the issuing card (the request only carries the number as a string). Related: PURS-QUESTIONS 15 (L-PFR vs V-PFR, other PFR for refund/copy), 23 (audit packages of a replaced card).
