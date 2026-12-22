# Predračun РП / РР: what it must, may and must not print

- Questions: (a) mandatory body elements of РП/РР, is "Важи до", payment data (account, poziv na broj), seller/buyer data, note required; (b) what may be printed below the end line (advert field П14) and what not; (c) any rule on "poziv na broj"/own number of a predračun besides the PFR number
- Checked: 2026-12-15T07:05Z

## Rules
Mandatory
- РП/РР is a "фискални документ" that is not a fiscal receipt, issued before sale/advance "ради обавештавања купца ... о подацима од значаја за будући промет" — Pravilnik 31/21 čl. 2 st. 4 tač. 3, st. 6 (pravilnik:28-29, 40-43)
- Must be visually clearly different from a fiscal receipt and contain the remarks „ПРЕДРАЧУН" and „ОВО НИЈЕ ФИСКАЛНИ РАЧУН", unalterable, font at least 2x the other text — Pravilnik čl. 2 st. 7 tač. 3-4, st. 8, st. 9 (pravilnik:44-59); guide v1.17 sec. 16 П10, p. 28
- The Pravilnik gives no list of body elements for a predračun. The elements of čl. 5 Zakona (vrsta/tip, seller name+location, PIB, buyer PIB if legal entity, items with name/qty/unit/price/tax label/value, tax breakdown, total, payment, date/time, PFR numbers, QR, reference) are bound to the "фискални рачун" (Zakon čl. 5 st. 1-2, zakon:37-56), so by wording not to РП. In practice the PFR/ESIR build the text of РП like a receipt: guide sec. 16 "Сва питања су обавезна ... примена свих елемената рачуна" with examples P5/P6 (РП/РР with buyer ID, mandatory class 2, 3, optional 4) and П13 (РП sale, mandatory 2, 3, optional 4) — guide:1232, 1212-1216; sample layout of other non-receipt documents (Копија) p. 50-51 shows header and footer line „ОВО НИЈЕ ФИСКАЛНИ РАЧУН", items, total, payment, tax, PFR time/number/counter, QR, buyer ID, reference (guide:2380-2500)
- QR code (print) is required by Pravilnik čl. 10 for "фискални рачун" (40-50 mm, not on image); guide examples of non-receipt documents carry QR too — pravilnik:150-165; guide:2362-2440
- Reference to РП from ПП/АП: Pravilnik čl. 11 st. 1 tač. 4, 5 (the receipt shows the unique number of the predračun); guide sec. П6: in "all other cases (e.g. ПП refers to РП) the field is optional" — pravilnik:176-215; guide:1055-1069
- ESIR must support entering the reference of the predračun/advance on the sale receipt — guide v1.17 П13 of the ESIR requirements list (guide:862-866)
- Payment: РП/РР "completely optional", no effect on tax — taxcore-en/Invoice-and-Transaction-Types.txt:41-44. PURS-QUESTIONS 29 (payment line on РП)

"Важи до", payment data, buyer/seller, note: not required
- No source (Zakon, Pravilnik 31/21, uredba, obaveze 2025-01, guide v1.17, PURS help) mentions „Важи до", rok važenja, tekući račun prodavca, poziv na broj for uplata, or note on a predračun: grep of all sources returned nothing for them
- Optional TaxCore API (generic, not Serbian guide): `invoiceAdditionalFields` with well-known keys `buyerName`, `buyerAddress`, `sellerBankAccount`, `invoiceNote`, `paymentDueDate` (string, "calendar deadline by which the Buyer must submit payment"), all Optional — taxcore-en/Create-Invoice.txt:630-665. The Serbian guide v1.17 does not mention these keys; whether the Serbian PFR accepts or prints them is not documented (see Open)

Allowed (below the end line / advert field)
- Fiscal receipt: "Фискални рачун може садржати рекламне поруке" — Zakon čl. 5 st. 3 (zakon:56); Pravilnik čl. 12: ads, phone numbers "и друге податке у текстуалном формату од значаја за обвезника и/или купца", but in a smaller font than the rest of the data — pravilnik:217-225; obaveze-2025-01:299-304
- Guide sec. 16: space above the title line and below „КРАЈ ФИСКАЛНОГ РАЧУНА" may be used "за додатно прилагођавање изгледа рачуна"; "Било шта што је одштампано после ње, не сматра се делом фискалног рачуна"; П14 advert field mandatory for class 3 (Napredni), optional 1, 2, 4 — guide:1000-1004, 1177-1186
- Pravilnik čl. 11 st. 2-3: if next to a fiscal receipt another receipt/similar document is issued, the fiscal receipt shows its "позив на број или другу идентификациону ознаку" — pravilnik:208-215

Forbidden
- Hiding/changing mandatory data from the PFR: ESIR must not omit or change any mandatory receipt data (П2, П3) — guide sec. 9 (:756-775)
- No source forbids specific content in the advert field except the font rule (Pravilnik čl. 12 st. 2) and the unalterable 2x remark (čl. 2 st. 9)

## Important for layout
- РП/РР frame in the guide sample (copy) is "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" at the top and at the bottom, not „КРАЈ ФИСКАЛНОГ РАЧУНА" (guide:2380-2500, p. 50-51). The П13/П14 "end line + advert field" items describe fiscal receipts; for РП/РР there is no documented "below the end line" zone. Whether the advert field under the closing line applies to РП: not settled.

## "Poziv na broj" and own number
- Zakon čl. 5 st. 2 tač. 16 / Pravilnik čl. 11 define "позив на број" only as a reference to ANOTHER document shown on a fiscal receipt (refund, advance-paid sale, copy, sale/advance based on predračun). Nothing defines a payment reference ("позив на број" for a bank transfer) on a predračun, and nothing prescribes or forbids one — grep of all sources
- Identification of the predračun is the PFR number (ЈИД-ЈИД-Број) and the counter "Бројач рачуна x/yРП" (Pravilnik čl. 8, 9 apply to all "фискални рачун"; guide П11 :1100-1115). The PFR number format is `XXXXXXXX-XXXXXXXX-N`; no rule on deriving other numbers from it; no rule for own numbering of predračun beyond it — pravilnik:105-130

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether the Serbian PFR accepts/prints `invoiceAdditionalFields` (sellerBankAccount, paymentDueDate, invoiceNote, buyerName): not in guide v1.17 or Serbian help. Candidate for PURS (not in PURS-QUESTIONS; related: buyer-name-on-receipt.md).
- Whether "Важи до", account, poziv na broj may be printed on the РП: not forbidden, not allowed explicitly; the safe place is the free text part (Pravilnik čl. 12, smaller font) if the РП layout has one.
- Advert zone under the end line on РП/РР: not settled (sample shows the "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" closing line).
- PURS-QUESTIONS 29, 30, 31 (payment on РП, АП -> РП reference, РР buyer ID/print).
