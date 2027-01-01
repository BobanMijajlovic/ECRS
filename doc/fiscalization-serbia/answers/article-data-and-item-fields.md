# Article catalogue data and the item line sent to the PFR

- Questions: which data must/may an ESIR keep per article; which fields has a Create Invoice item (required, lengths); may an article carry more than one tax label; is product code, unit, type, excise, age, origin prescribed?
- Checked: 2026-12-29T18:52Z

## Rules
- Item (v3, the protocol used in Serbia): name (required, <= 2048), quantity (required, decimal(14,3), >= 0.001), unitPrice (required, decimal(28,4), gross after discount), labels (required, >= 1, no duplicates), totalAmount (required, decimal(28,4), after discount), gtin (optional, 8-14). No discount, code, unit or type field — sources/taxcore-en/Create-Invoice.txt:140-190, 236-244
- `itemAdditionalFields.unit` (<= 5) and `.itemCode` (<= 20) are v4 only; v4 is deployed only in Eswatini — Create-Invoice.txt:449-451, 732-760
- At least 250 items per invoice (recommended 500) — Create-Invoice.txt ("items")
- Receipt must show name, article code "if the taxpayer uses it to mark the goods", quantity, unit, unit price, rate label, value — Zakon o fiskalizaciji čl. 5 st. 2 t. 6
- GTIN or another number uniquely identifying trade units under trade regulations MAY be given within the name data — Pravilnik 31/21 čl. 4
- Unit of measure is an integral part of the name — guide v1.17 changelog 1.7 (p. 2); name and unit separated by "/", unit may be left out for piece goods or a single service; receipt has optional GTIN — guide Deo 10 П8 (p. 27-28)
- GTIN support mandatory — guide П11 of operational functions (p. 24)
- Prices: П1 user can add product/service; П2 quantity chosen at issue; П3 price change mandatory for class 3; П4 at least 2 decimals, half up; П5 select by name or GTIN scan; П6 import or export of the product list — guide Deo 11 (p. 25)
- Name prefixes at sale: 00: free supply (p. 51-52), 10-13 advance, 20-23 single-purpose voucher, 30-34 real estate (p. 55); they are part of `name`
- Labels and rates come only from the PFR — guide Deo 12 П1, П6; Pravilnik 31/21 čl. 5
- Error codes: name required 2819 (reported as 2800), name > 2048 2818, gtin length 2817, label length 2820 (reported as 2803) — sources/taxcore-en/Status-and-Error-Codes.txt:190-212
- More than one label per item is allowed by the protocol (array). No Serbian source requires or forbids it; every guide sample and code table uses one.
- Article type goods/service, excise or special marks, age restriction, origin: not found as ESIR/receipt fields in the guide, Zakon, Pravilnik or v3 API (laws outside fiscalization not checked).

## Practice of other systems (not a rule)
- Minimax requires name, type, VAT rate and unit; GTIN goes in the "code" field (from search excerpt) — https://rs-minimax.knowledgeowl.com/help/pdfexport/id/620a1404d72cc41c437b23c8

## Open
- Whether and where the PLU code must be printed: PURS-QUESTIONS 32. v3 has no field, so to the PFR it can only go inside `name`.
- Shop-internal barcodes (20-29) as gtin: PURS-QUESTIONS 18.
- Sandbox `/api/v3/additional-fields` (whether Serbia defines item fields) could not be read: TLS certificate not trusted by this machine. The v3 invoice request has no collection for them anyway.
- Guide samples use gtin "98765" and "" against the API's 8-14.
