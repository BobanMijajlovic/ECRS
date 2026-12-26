# Line discount on the receipt, zero price, declaring the function

- Questions: (1) Where and how must a discount be printed? (2) May a line or receipt be 0.00; is 100% discount a free supply (00:)? (3) May an approved ESIR have an undeclared operative function?
- Checked: 2026-12-24T21:50Z
- Paths: guide = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt (PDF pages); ME = sources/web/purs-help-esir-manual-testing.txt; CI = sources/taxcore-en/Create-Invoice.txt

## Rules
- Item discount is optional: "П4: Подржава могућност да примени попуст на изабрану ставку - Опционо" — guide §7.4.2 part 10, p.23 (l.789)
- Manual test: issue with a discounted item, "Визуелно потврдите да је попуст присутан на рачуну", check the PFR recorded the reduced price — ME l.176-186. Place and wording are not given
- unitPrice and totalAmount are after discount; "It must not include the value of the discount" — CI l.165, l.180. There is no discount field in the request
- Zakon (čl. 5 lists price per unit and value), Pravilnik 31/21 and the guide never mention printing a discount; no discount sample found in guide, local TaxCore help or PURS help pages
- ESIR may not omit or change PFR data — guide part 9 П2, П3, p.23. A discount note therefore goes outside the journal (below КРАЈ) or into the item name sent to the PFR. The part below КРАЈ is used by the guide itself ("У рекламном делу") — guide 9.7, p.52
- Item name carries the unit after "/" — guide p.27; no rule forbids or allows discount text in the name
- Zero price: unitPrice/totalAmount have no minimum (quantity has 0.001); labels are required "even when the price is 0.00" — CI l.174, l.240-243. No error code for a zero amount — sources/taxcore-en/Status-and-Error-Codes.txt
- payment list needs at least one element; no rule on amount 0 or a receipt total of 0.00 — CI "payment"
- Free supply equal to paid supply under the VAT law: "00:" before the name, payment "Други безготовински начин плаћања", note for the buyer below the receipt; the sample keeps the full value (6.000,00), not 0 — guide 9.7, p.51-53
- Samples in usual quantities, advertising material and small gifts: not a supply, no obligation to record — guide 9.7, p.51
- No minimum price or maximum discount found
- Part 10 covers "Све оперативне функције које ЕСИР подржава, који су детаљно описани у корисничкој документацији" — guide p.23 (l.774). A supported function is to be declared and described in the manual
- Changes to function or receipt appearance must be reported and approval repeated — guide 7.9, p.38
- Approval can be revoked if the product at the taxpayer lacks the same fiscalization-relevant functions as the approved model — guide 7.10, p.38. The words "hidden function" and a ground "undeclared optional function" do not appear

## Practice of other systems (not a rule)
- Teron: receipt discount lowers every item and prints a notice at the end of the receipt (default "Ostvarili ste popust od [POPUST]% na celokupan iznos računa.") — https://doc.teron.rs/maloprodaja.html ; API: printed only when no item has its own discount — https://api.teron.rs/
- Item-discount print and 100% discount: not found for Teron, Galeb, Sparkom, ePOS

## Open
- Where the discount must appear to pass the 10 П4 test
- Whether a 100% discount is a free supply (00:) or an ordinary 0.00 line; VAT law text is not in sources
- Whether L-PFR/V-PFR accept a 0.00 line and a 0.00 receipt: test on the sandbox card
- Not yet in PURS-QUESTIONS.md
