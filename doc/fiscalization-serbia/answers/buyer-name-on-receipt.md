# Buyer name on the fiscal receipt

- Questions: is buyer ID / buyer name printed; does Create-Invoice have a buyer name field; may ESIR print the name outside the fiscal part; effect of renaming a client on issued receipts.
- Checked: 2026-12-13T10:55Z

## Rules
- Buyer ID is printed when the receipt has one: "ИД купца" line (e.g. "ИД купца: 10:512456789"), mandatory on receipts for a person who must be identified, optional buyer field only if needed — guide v1.17 Deo 12 П4, p.26-27 (tehnicko-uputstvo-esir-lpfr-v1.17.txt:1032-1041); examples with "ИД купца: 20:0023456" lines 2322, 2406.
- The Serbian guide's receipt layout and request samples have no buyer name / surname line (grep of buyer name terms: none; only seller name, contact person П3 in the approval form).
- Law čl. 5 st. 2 lists mandatory receipt content: buyer data only as tač. 5 (PIB of legal entity / entrepreneur if the recipient is one); no name of a natural-person buyer — zakon-o-fiskalizaciji-preciscen-*.txt, čl. 5.
- Create-Invoice fields: buyerId (max 20), buyerCostCenterId (max 50, needs buyerId) — taxcore-en/Create-Invoice.txt:85-97. A generic optional name exists only as `invoiceAdditionalFields.buyerName` (max 256) and `buyerAddress` — Create-Invoice.txt:644, 837; Additional-Fields.txt:101. These are enabled per jurisdiction via GET /api/v3/additional-fields; Serbia's guide does not use them (not confirmed enabled in Serbia).
- Space above "ФИСКАЛНИ РАЧУН" and below "КРАЈ ФИСКАЛНОГ РАЧУНА" may be used "за додатно прилагођавање изгледа рачуна" (ESIR part); the fiscal part must contain all required elements — guide v1.17, p.25-26 (lines 1001-1005). Law čl. 5: receipt may contain advertising messages. Nothing forbids or regulates a buyer name there.
- Consequence: buyerId is signed into the fiscal receipt and cannot change after issue; a buyer name is not a fiscal element, so renaming a client changes no issued fiscal receipt. Only ESIR-part text (if printed) or copies reprinted by the till would show the new name.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether Serbian TaxCore returns buyerName in /additional-fields and whether it is signed/printed in the fiscal part: not in documents; not in PURS-QUESTIONS (item 33 asks the same for `unit`).
- Explicit rule on printing buyer name in the ESIR part: not in documents.
