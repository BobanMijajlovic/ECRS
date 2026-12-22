# Refund after a VAT rate change

- Questions: What does the ESIR send per item on a ПР after a rate change (label + gross price x quantity, or also rate/amount)? Who computes tax, with which rate (original's time or today's)? What if the original's label no longer exists? What does the printed ПР show?
- Checked: 2026-12-14T20:24Z

## Rules
- The invoice request item has only: gtin, name, quantity, labels[], unitPrice, totalAmount. No rate, no tax amount — taxcore-en/Create-Invoice.txt:236-244 (items model).
- labels: "Tax Items are calculated based on totalAmount and applied labels"; label is mandatory, non-empty — Create-Invoice.txt:168-176.
- totalAmount = "Gross price for the line item - unit price x quantity", after discount, without the discount value; unitPrice "does not take part in tax calculation" — Create-Invoice.txt:161-165, 180.
- The SDC (PFR) computes the tax, not the ESIR — taxcore-en/How-SDC-Calculates-Taxes.txt ("Taxes are calculated by an SDC after a POS has sent a valid request"); LPFR.md:133.
- referentDocumentDT: "It is used to calculate taxes on the date of issue of the original document that is refunded or copied. If it is not provided in the request, SDC uses the currently active tax rates." Only with referentDocumentNumber — Create-Invoice.txt:113-118 (hence: rate valid at the original's PFR time, if sent; otherwise today's).
- Serbian help: Референтно време "је ПФР време оригиналног рачуна"; optional; only on Refund or Copy; only together with Референтни број — purs-help-sr/Референтно-време.txt.
- Old groups stay available: allTaxRates "All tax rate groups ever used ... can be used for reference when issuing refunds" — taxcore-en/Tax-Rates.txt:22 (ESIR can read them from PFR; Guide part 12 П1).
- ESIR may use only rates/labels returned by the PFR: "ЕСИР мора применити само оне стопе које ПФР враћа у одговору" — Guide v1.17 part 12 П2 (lines ~918-925). Printed tax rows (label, rate, amount) come from the PFR response, not from ESIR.
- Printed rate column: the ESIR prints what the PFR returns in the response (taxItems: label, rate, amount) — Create-Invoice.txt response section (~333-420); Guide part 12 П2/16 П8-П9. With referentDocumentDT these are the original's rates.

## Practice of other systems (not a rule)
- none searched

## Open
- Label of the original no longer in today's currentTaxRates (changed/removed): no document says what the PFR does (accept via referentDocumentDT, or reject) or which label the ESIR must send — PURS-QUESTIONS 20.
- Whether the PFR/SUF validates a label against the group valid at referentDocumentDT or against the current group: not documented (the "Calculate Taxes" page is not in sources).
- Till journal: label per line is what the request needs; storing the original's rate and tax amounts is not required by the request but they come back in the original's response (the PFR response/journal copy). Whether to keep them is our design choice.
