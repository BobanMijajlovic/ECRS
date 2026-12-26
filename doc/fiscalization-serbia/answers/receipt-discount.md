# Discount on the whole receipt

- Questions: (1) Is a discount on the receipt total allowed, and how must it be done? (2) Negative or "discount" line? (3) Spreading: rounding, tax labels, items that may not be discounted. (4) How other ESIRs do it.
- Questions: (5) Item discount plus receipt discount: order, printing. (6) Money amount on the receipt total. (7) totalAmount vs unitPrice x quantity, decimals.
- Checked: 2026-12-26T12:34Z
- Paths: guide = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt (PDF pages); ME = sources/web/purs-help-esir-manual-testing.txt; CI = sources/taxcore-en/Create-Invoice.txt. See also line-discount-and-zero-price.md

## Rules
- Nothing found in Zakon o fiskalizaciji, Pravilnik 31/21, guide or TaxCore help that requires, forbids or describes a receipt-level discount
- Only item discount is named, optional: "примени попуст на изабрану ставку" — guide 7.4.2 part 10 П4, p.23. Manual test "Корисник може применити попусте на артикле": "најмање једним сниженим артиклом", visible discount, PFR records the reduced price — ME l.176-186
- Request has no discount field; unitPrice and totalAmount are after discount, "It must not include the value of the discount" — CI l.165, l.180. totalAmount of the response is the sum of items — CI l.324
- quantity minimum 0.001; no documented minimum for unitPrice/totalAmount and no text on negative or "discount" lines in the request — CI l.170-181
- No stated rule that payments must equal the sum of items; at least one payment, amount is what stays in the register (change excluded) — CI l.70-77
- Discounts granted at the time of supply are not part of the VAT base — Zakon o PDV cl.17 st.4 t.1 (sources/web/zakon-pdv-cl17.txt)
- Tobacco: "Zabranjena je prodaja duvanskih proizvoda po maloprodajnim cenama razlicitim od cena odredjenih na nacin iz stava 1." — Zakon o duvanu cl.67 st.3 (sources/web/zakon-o-duvanu-cl67.txt)
- Function must be described in the ESIR documentation; function or receipt changes after approval mean a new approval — guide p.23, 7.9 p.38
- No rule on distribution or its rounding. General rounding: ESIR rounds price to min 2 decimals, half up — guide part 11 П4, p.24; unitPrice/totalAmount are decimal(28,4), printed with 2 — CI l.166-182; PFR computes tax from totalAmount per item and label — CI l.240
- totalAmount is defined as "Gross price for the line item - unit price x quantity"; unitPrice "does not take part in tax calculation" — CI l.160-182. Whether the PFR rejects a mismatch is not stated
- No rule on the order of item and receipt discounts in Zakon o fiskalizaciji, Pravilnik 31/21, guide or CI

## Inference (not a stated rule)
- Sequential discounts are free to choose: the law sees only the final reduced price (15 % then 10 % = 23.5 %)
- ESIR cannot add lines to the PFR journal (see line-discount-and-zero-price.md): separate item and receipt discount lines go below КРАЈ, or discount text in the item name
- With quantity > 1 a distributed amount may give a unit price that does not multiply back at 2 decimals; send up to 4 decimals and keep the line total exact
- A receipt discount is lawfully expressible as reduced item prices: lowers each label's base in proportion, payments = sum of reduced totals
- A negative or separate discount line has no basis: items are products or services (CI name), and one line with one label set would shift tax between rates
- Undiscountable items (tobacco) must be left out of the base; the remaining amount is spread over the others

## Practice of other systems (not a rule)
- Teron: percent only on screen, every item lowered, notice at the end of the receipt "Ostvarili ste popust od [POPUST]% na celokupan iznos računa." ([IZNOS POPUSTA] also available); not added to promotions; rounding and exclusions not described — https://doc.teron.rs/maloprodaja.html
- ePOS (reseller blog): percent, spread proportionally over items, no single line at the bottom — https://www.pcoffice.rs/blog/kako-evidentirati-popust-na-fiskalnoj-kasi (its claim that original price and discount must be printed has no basis found in the rules)
- Minimax: for fiscalized invoices only a percentage, no amount — https://rs-minimax.knowledgeowl.com/help/pdfexport/id/62862b45b4bde0553a0e0ebd
- Softek: percent; dialog chooses: override item discounts, discount also already discounted items, or only undiscounted ones; price rounded to 2 decimals half up — https://www.softek.rs/baza-znanja/esir/esir-rad-u-programu/graficki-prikaz-prozora-za-prodaju-esir/
- Softkom (invoicing, wholesale): percent, applied to the sum after item discounts — https://www.softkom.rs/baza-znanja/popust-na-ceo-racun.html
- Tezga eKasa: item and receipt level each take percent or RSD (not both); receipt discount after item discounts, spread by line value, remainder to the largest line — https://tezgafiskal.com/api-za-fiskalizaciju (how it prints is unclear on the page)
- Not found: combination or amount handling for Galeb, SmartPos, IntelliPos, NEX, Logik, Elcom

## Open
- Whether PURS accepts or tests a receipt-level discount; how to declare it (under 10 П4 or own function). Not in PURS-QUESTIONS.md
- Whether L-PFR/V-PFR accept a negative unitPrice, or totalAmount differing from unitPrice x quantity: sandbox test card
- Other price-regulated goods besides tobacco: not checked
