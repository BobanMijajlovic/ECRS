# ESIR Napredni: complete requirement list (transferable, software, Windows + Android, L-PFR and V-PFR)

- Questions: Every mandatory and optional requirement for an ESIR of class Napredni, with source; what the earlier answers missed; where sources disagree; what changed on the PURS servers since our saved copies.
- Checked: 2026-12-24T20:31Z

Tags: O = obligatory, opt = optional, decl = declaration only. NEW = not in the seven earlier answers (esir-napredni-class-requirements, esir-optional-items-and-market-features, pfr-requirements-audit, optional-buyer-field, ib-mrc-codes, reprint-after-print-failure, paper-out-during-print); it may be in another answer.

Sources: G = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt (line); ME = sources/web/purs-help-esir-manual-testing.txt; P = Pravilnik 31/21 (article; consolidated 49/22: sources/web/pravilnik-31-21-preciscen-49-22-cl2a-11-12.txt); Z = sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt; Ob = sources/obaveze-obveznika-fiskalizacije-2025-01.txt; tc = sources/taxcore-en/; H = PURS help saved 2026-12-24: sources/web/purs-help-advance-ref-2026-12-24.txt, purs-help-receipt-pages-2026-12-24.txt, purs-help-esir-pages-2026-12-24.txt.

## Rules

### A. Approval, documents, product
1. O Class Napredni = АП, АР, ПП, ПР, КП, КР, РП, РР, ОП, ОР — G 7.2.3, l.565-602
2. O Approval before delivery; only the approved model; change of function or receipt look = new application, new version, new samples — G l.381-387, 1745-1750; Z čl. 6 st. 1, 6, 8
3. O Product description/brochure, user manual, install manual, configuration manual (transferable), in Serbian — G l.400-402, 675-694
4. O User manual content: supplier contacts, SW/HW version, configuration, safety warnings incl. "no receipt without PFR", system parameters, issuing receipts and reports, peripherals, error messages and remedies; install manual: tools, steps, damage/injury warnings; configuration manual: install, load SE/certificate, operating parameters, connect L-PFR/V-PFR — ME
5. O The three forbidden functions and each operational function documented, with a section reference — G l.756-779
6. decl ESIR types (computer software, smart-device app), installation way, OS (Windows, Android), test kit, print widths, printer types (every one prints QR), delivery forms — G l.695-760, 961-993
7. O L-PFR support; V-PFR by card/pfx is opt; Wi-Fi mandatory — G l.717-734
8. O Software: manufacturer, serial number, software version easily reachable — G l.798-803
9. O ЕСИР број = ИБ/version on every kind, nothing else — G l.1042-1056; ME; H ЕСИР-број
10. O Supplier: maintain the product to rules, report misuse, stop sale and withdraw on revocation, adapt to law/guide changes — G l.376-387, 1680-1692, 1751-1766

### B. PFR link
11. O ESIR and L-PFR/V-PFR authenticate at start (every start; PIN or PAC; a "connected" notice) — G l.782; ME "аутентификација"
12. O HTTP to L-PFR, HTTPS to V-PFR per the Technical guide — G l.868-879
13. O No receipt of any kind without PFR data; tested with link cut, card pulled, pfx unavailable; the user gets a message — G l.761; ME
14. O PFR data and issuer header neither dropped nor changed — G l.766-773
15. O(protocol) GET /attention before invoice and PIN; PIN entry on isPinRequired/1500; PAC header for V-PFR; show or print `messages`; RequestId + query before repeating; handle gsc/400/406 — tc/Attention, Verify-PIN, Create-Invoice, Get-Last-Signed-Invoice, Status-and-Error-Codes
16. O(protocol) URLs not hardcoded (from certificate or configurable) — tc/Get-Status
17. NEW Journal language from `supportedLanguages` via Accept-Language; receipt data must be Serbian, Cyrillic and/or Latin — P čl. 13 (last st.); tc/Create-Invoice.txt:33-36
18. O Peripherals must not disturb the PFR — G l.848-852

### C. Operations, items, taxes
19. O All payment types 0-6 — G l.804-815; P čl. 6 st. 1
20. O Function disabling Card, Check, Instant (entered as cash; types 0,1,4,5); one mode per installation; mandatory by law for food/drink on premises and bakeries — G l.816-839; P čl. 6 st. 2 (57/22)
21. O Each payment method with its amount when several — P čl. 6; G l.1116-1124
22. opt Split payment (ME repeats a type) — G l.840-847; ME
23. opt Operator commands; remove items before issue; item discount (ME: visible on the receipt); file import of transaction — G l.779-793, 885-889; ME
24. O GTIN support; add by name and by GTIN; at least one sample item with GTIN visible on the portal — G l.856, 920; ME
25. O Issue electronically and print — G l.853; P čl. 13 st. 1
26. O Reference number demanded on refund and copy; supported on a sale from advance or proforma — G l.859-867
27. O Electronic journal with search, at least last 30 days — G l.880-884
28. O User creates products/services; chooses quantity (ME: 3 decimals); changes price (class 3); select by name or GTIN; import or export of the item list — G l.890-923; ME
29. O Price rounding half-up to at least 2 decimals (ME cases 5,1 / 10,267 / 20,143 / 0,123x9,90 / 0,123x9,95) — G l.911-917; ME
30. O Unit of measure part of the item name, separated by "/" (none for pieces) — G l.1094-1097; ME
31. O Tax rates only from PFR/SUF; extendable label count; active rates shown on command with 2 decimals; label, name, rate, tax on the receipt; a non-existent rate blocks the receipt with a message — G l.924-960; ME
32. O(protocol) Limits: name 2048, cashier 50, buyerId 20, cost center 50, invoiceNumber 60, reference 50, gtin 8-14, quantity >= 0.001, at least one label and no duplicates; amounts after discount — tc/Create-Invoice.txt
33. O(if jurisdiction asks) Report of recorded turnover (presek stanja) for Promet and Аванс over a chosen period — ME
34. O Electronic delivery of every supported kind where printing is not an option; try every offered channel — ME

### D. Receipt content and form
35. O Title line, header from PFR, cashier, type line, items (name/unit, label, unit price, qty, total), total, payments, change, tax table and total tax, PFR time/number/counter, QR, end line — G l.1006-1182; Z čl. 5 st. 2
36. O ИД купца where the buyer must be identified; optional buyer field only when needed — G l.1032-1041
37. NEW O Buyer's PIB on the receipt when the buyer is a legal entity or self-employed — Z:44 (čl. 5 st. 2 tač. 5)
38. NEW O Total payable "with a note if paid by advance" — Z:50 (čl. 5 st. 2 tač. 11)
39. NEW O Date/time format dd.mm.yyyy HH:mm:ss, 24 h (matters for ЕСИР време and anything the ESIR formats) — P čl. 7
40. O QR square 40-50 mm, not inside an image or logo, no logo in it; electronic form: verification hyperlink; QR must be the PURS one (1-year ban otherwise) — P čl. 10; G l.1160-1173; law 80/26
41. O КП, РП/РР, ОП/ОР: "КОПИЈА"/"ПРЕДРАЧУН"/"ОБУКА" and "ОВО НИЈЕ ФИСКАЛНИ РАЧУН", at least double font, not removable — P čl. 2; G l.1130-1141
42. O Advert field below the end line (class 3) — G l.1183-1186
43. NEW O Advert/extra text must be in a different AND smaller font than the receipt data — P čl. 12 st. 2
44. NEW O If the buyer also gets another invoice or similar non-fiscal document (e.g. e-invoice, delivery note), the fiscal receipt shows its number or ID — P čl. 11 st. 2-3
45. O One copy of a fiscal receipt — P čl. 13
46. O Printed receipt in a shop; electronic only in addition and with the buyer's consent; electronic-only for internet-only sellers — P čl. 13

### E. Reference number and time
47. O Format JID-JID-counter; old system XXXXXXXX-XXXXXXXX-<no>; old cash register XXXXXXXX-<IBFM>-<BI> — G l.1058-1086
48. NEW Matrix "must / may / must not" (H Референтни-број, colours decoded from the HTML):
    - ПП: must -> АР (after advance); may -> РП, РР; must not -> ПП, ПР, АП, КП, КР, ОП, ОР
    - ПР: must -> ПП; must not -> anything else
    - АП: must -> previous АП or АР of the series; must not -> everything else, incl. РП
    - АР: must -> АП or previous АР; must not -> other
    - РП: may -> РП, РР. РР: must -> РП
    - КП: must -> ПП or АП. КР: must -> ПР or АР (no copy of РП or ОП)
    - ОП: never a reference. ОР: must -> ОП
49. opt Reference time: only with a number; refunds and copies; it makes the PFR use the old rates — H Референтно-време; tc/Create-Invoice.txt:105-117

### F. Kinds: cases
50. NEW O Advance items `10:Аванс (Ђ)`, `11:(Е)`, `12:(Г)`, `13:(А)`, quantity always 1, cashier changes price — G l.1800-1816
51. NEW O АП no later than next working day; wire payment: payment date in ЕСИР време (also sent as dateAndTimeOfIssue in the guide sample); may be labelled "Уплаћено на дан" — G l.1891-1925; P čl. 11 st. 4-5; Ob p.21
52. NEW O Before the final ПП an АР (last АП), then ПП referencing the АР; АР is not handed to the buyer; final ПП advert field: number and date of last АП; АП advert: goods list on request — G l.1817-1830; H
53. NEW Advances taken before eFiskalizacija: АР/АП with XXXXXXXX reference and reference time — G l.1838-1890
54. NEW O Cancel a wrong receipt: ПР/АР, buyerId `10:<own PIB>`, reference, the complete receipt; B2B buyer: proof of notice; a missing buyer ID may be added only immediately by cancel and reissue — G l.1960-2059
55. NEW O Money refund: buyer ID + reference; cash: КР right after, with "Потпис купца" line, stays with cashier; card/non-cash: no КР — G l.2279-2442; H
56. KR must reference the ПР (not the КП) — ME common errors
57. NEW Corporate card: only ПП (no АП even if prepaid), payment Ваучер, buyerId + `50:`; monthly ПР optional with `60:` period and reference to the last receipt — P čl. 2a; G l.2060-2226
58. NEW Single-purpose voucher: items `20:`-`23:`, one rate per receipt, no fiscal receipt on redemption, refund as ПР with same item — G l.2228-2275
59. NEW Free supply that counts as turnover: `00:` before the name, payment "other non-cash", and the advert field MUST tell the buyer it is free of charge — G l.2443-2492 ("У рекламном делу обавезно уписати")
60. Codes: buyerId 10-16, 20-23, 30-36, 40; cost center 20, 21, 30-33, 50, 60; cashier `10:`JBKJS for public-funds sellers; item names 00, 10-13, 20-23, 30-34 (real estate) — G l.2495-2658
61. O Training records no turnover; signed by PFR; ОР supported — P čl. 2; G l.584-602

### G. Time, offline, storage, outside ESIR
62. O Receipt at the moment of sale; no lawful paper fallback if no PFR signs — Z čl. 4, 6, 8
63. O V-PFR only as addition: at least one L-PFR per premises; unsent L-PFR data within 5 days — Z čl. 6 st. 4, čl. 8 st. 2
64. O New tax rates apply from validFrom; ESIR refreshes from status — G l.933-960, 1387-1394; ME "ажурирање"
65. Approved ESIR classes must work at the taxpayer as approved; no rule on auto-update mechanism — G l.1751-1766

### H. Sample set (O, Napredni)
66. ПП, ПР, КП, КР, РП, РР, ОП, ОР, АП, АР with buyer ID; ПП, КП, РП, ОП, АП without (15), real PFR numbers, scannable QR, optional field where buyer ID — G l.1187-1234
67. At least one L-PFR and one V-PFR signed; ПП closing an АП; АП with ЕСИР време at least one day before PFR time; GTIN; ПП with optional buyer field; all payment types; several labels; rounding repeat — ME end
68. Test sets: 5 items, different rates, decimal prices, change — ME "Издавање рачуна"

## Sources disagree
- АП -> РП: help matrix forbids; P čl. 11 st. 1 tač. 5 requires it, G П13 requires support (PURS-QUESTIONS 30)
- Cancelling a wrong ПР/АР: G 9.3 references the wrong refund; help matrix forbids ПР -> ПР
- Buyer ID on refunds: H ИД-купца "обавезна информација за рачуне рефундације", G 9.6 the same generally; Ob p.31: not required when money goes back by card/non-cash (PURS-QUESTIONS 21)
- Optional buyer field: G item 17 on every sample with buyer ID; ME: on a non-ПП it is a mistake (41)
- Journal: G П16 mandatory; ME heading "опционо"
- ЕСИР време outside АП: G/H optional; ME "мора бити искључено"
- Cash payment amount with change: tc sends the kept amount; G sample prints given amount and change
- buyerCostCenterId length: tc 50, status-code text 15
- Partial advance: G same АП; H previous АР (26)
- Report: ME conditional requirement; Ob p.32: no duty to print daily or periodic reports
- E-delivery: P čl. 13 st. 2 "may deliver electronically" with consent does not say paper still needed; MoF opinion (secondary) says it is (receipt-by-email.md)
- sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt is the original text: lacks čl. 2a, čl. 11 st. 4-5, čl. 13 st. 2 and still has the traveller VAT refund in čl. 3

## Changes on the PURS servers (re-check 2026-12-24)
- Guide page: same 4 documents, no dates; Zakoni 153/20, 96/21, 138/22, 80/26; Pravilnik 31/21...57/22; no new Uredba on registry found
- Help manual-testing page: same test cases and sample conditions as our 2026-12-22 copy (headings and conditions compared, not byte for byte)
- Newly read, not new on the server: help pages Референтни-број (matrix), ИД-купца, Фискални-рачун, proveru system (saved 2026-12-24)
- PURS user guides listed but body/attachment not readable, so NOT read: traveller VAT refund recording (9651), SE renewal (10377), production tax labels (8067), PURS Android ESIR (8061)

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether a guide newer than v1.17 exists behind the portal login
- PURS-QUESTIONS 21, 26, 30, 41; candidates: matrix vs P čl. 11 tač. 5; cancelling a wrong refund; scope of P čl. 11 st. 2 (which "similar document")
