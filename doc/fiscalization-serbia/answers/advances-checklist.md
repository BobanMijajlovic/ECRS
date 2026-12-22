# Advances (АП/АР/ПП): checklist of what the documents require of an ESIR

- Questions: complete list of required / allowed / not-in-docs items for advances, processes 1-13 (first АП, extra payment, goods change, partial delivery, closing, refund, predračun link, cancellation, rate change, pre-eFisk advances, copy, training, questionnaire/samples). Built from existing answers plus a re-read of the sources.
- Checked: 2026-12-15T14:05Z

Abbreviations: G = guide v1.17 (sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt), O = obaveze-obveznika-2025-01.txt, P = pravilnik 31/21, H = purs-help-sr/.

## Rules (REQUIRED)
1. First АП
- Every received advance must be recorded on the ESIR; ban on activity otherwise — Zakon čl. 4 st. 2, čl. 12 (zakon:33, 104, 126); O p. 20.
- Deadline: "најкасније наредног радног дана од дана пријема авансне уплате"; wire payment not noticed the same day: next working day, АП "садржи датум уплате" — O p. 21 (:810-815); G §9.2 p. 43; H Евидентирање-вирманске-уплате. Same day allowed if payer known.
- ESIR time (ЕСИР време) = payment date, mandatory only on АП when payment date differs from PFR date; otherwise optional; may be renamed "Уплаћено на дан" — G §7.4.2 Q16 П5 (:1040-1052); O p. 21; H ЕСИР-време.
- Items: name `10:Аванс (Ђ)` / `11:Аванс (Е)` / `12:Аванс (Г)` / `13:Аванс (А)`, quantity always 1, price = gross advance amount at that rate — G §9.1.1 p. 40; O p. 22 (table 1). Cashier must be able to change the price of these items — G p. 40; O p. 20; Q11 П3 mandatory for class 3. Sample: invoiceType 4, transactionType 0, payment type 4 (wire) — G p. 43.
- Receipt must show the kind "аванс-промет / аванс-рефундација" — O p. 20 (:775-777); Zakon čl. 5 st. 2 (kind: промет/аванс, zakon:~44-50).
- Advert field below the end line: mandatory (class 3). On АП "по захтеву купца" the cashier lists the advance items (goods) — G p. 40 (:1825-1828); O p. 21. Free text, no length limit in docs (ap-receipt-number-format.md).
- Sample АП with buyer (Q17 П9) and without (П15) mandatory for class 3 — G :1224-1234.
2. Extra payment: each next АП carries the reference (PFR number + time) of the previous АП (after an АР: of the АР, case 3) — G p. 40; O p. 20; H Референтни-број cases 2, 3. Series = same buyer, same goods (H :132, no field check).
4-5. Partial delivery / closing
- Before the final ПП an АР is issued; АР references the last АП (G p. 40; O p. 21); ПП references the АР — mandatory, Реф. број printed (Q16 П6; P čl. 11 st. 1 tač. 2; H case 1). АР "се не издаје купцу".
- Final ПП: advert field must contain number and date of the last АП — G p. 40 (:1829-1830); O p. 21.
- ПП shows "плаћено авансом" (zakon čl. 5 st. 2 tač. 11: "уз напомену ако је плаћање извршено путем аванса"); the examples: payment 0 when the advance covers everything, only the rest otherwise — G p. 42 (:1855, 1884); ПДВ on the advance goes through the АР/ПП labels (no separate VAT field).
- Partial realization: "могуће је више пута евидентирати ... са позивом на исти рачун Аванс Продаја" — G p. 43 (sic Промет). H case 4: АР references previous АР. Both texts differ: PURS-QUESTIONS 26.
- АР/ПП buyer: ESIR must support entering the reference on a sale from advance (Q10 П13 mandatory class 2/3) — G :864, 1228.
6. Refund of an advance to the buyer
- Refund of "целог или дела аванса" is a refundation: АР referencing the АП — P čl. 3 st. 3, čl. 11 st. 1 tač. 1; G §9.6 pp. 49-50; O p. 31.
- Cash back: buyerId (ID document) mandatory, then КР with buyer signature line; card/wire back: ID document not needed, buyer's account/receipt number enough — O p. 31 (:1160-1182), G §9.6; PURS-QUESTIONS 21. "Одустајање од куповине у случају претходно плаћеног аванса" named explicitly — O :1166.
7. Advance from predračун: АП "који се односи на плаћање извршено на основу података из предрачуна" must show the predračun number — P čl. 11 st. 1 tač. 5; ESIR must support entering it (Q10 П13). Conflict with H table: PURS-QUESTIONS 30.
8. Cancellation of wrong receipt
- Wrong АП: АР with buyerId `10:<own PIB>`, referentDocumentNumber = wrong АП, ALL items, quantities and prices; then the correct АП — G §9.3 pp. 45-46; O pp. 26-27 ("Обавеза поништавања"). Buyer who is entrepreneur/legal entity: taxpayer must have proof of informing. ID added later only "непосредно након" — O p. 27.
- Cancelling the final ПП after advance: not in docs (PURS-QUESTIONS 35 is the refund; see refund-and-cancellation-pp.md).
10. Advances before eFiskalizacija: АР for the sum of all old advances, reference `XXXXXXXX-XXXXXXXX-<no>` + reference time of the last old advance document (own number of the old document), then ПП referencing the АР; advert field: reference and date of the last old advance document. Mixed (old + new АП): first new АП references the last old one; АР references the last АП with the SUM of all advances — G §9.1.2-9.1.3 pp. 42-43; O p. 23 (refers to the guide); Q16 П6 format.
11. Copy: copy of an АП exists ("копија рачуна за аванс"), references the АП, text КОПИЈА and ОВО НИЈЕ ФИСКАЛНИ РАЧУН (font >= 2x) — P čl. 2 st. 4-9, čl. 11 tač. 3; see copy-receipt-kp.md. Sample КП with buyer mandatory (Q17 П3).
12. Training: ОП/ОР are fiscal documents with "ОБУКА" and ОВО НИЈЕ ФИСКАЛНИ РАЧУН; mandatory for class 2/3; a training document does not record an advance — P čl. 2 st. 4 tač. 2, st. 6, st. 8; G §7.2.3 (:584-600). Nothing advance-specific.
13. Questionnaire (class Napredni): Q10 П13 reference on sale from advance/proforma; Q11 П3 price change; Q16 П5, П6, П14; Q17 samples П9 АП+buyer, П10 АР+buyer, П15 АП (plus П1 ПП with buyer, П11 ПП) — G :774-1234; esir-napredni-class-requirements.md. v1.13 removed plain АР sample. Mandatory samples are all printed from real PFR responses, QR legible.

## ALLOWED / not prescribed
- Own advance number: neither required nor forbidden; printing it in the advert field not excluded — advance-own-number.md.
- Buyer ID on АП/АР/ПП: no equality rule across the chain; Zakon čl. 5 obliges ID only where a legal duty exists — advance-chain-buyer-id.md.
- Non-fiscal "Kartica avansa" print: no ban, no wording; do not mimic the fiscal end line/QR — nonfiscal-statement-kartica-avansa.md (design inference).
- Series "open until all goods delivered": not a legal concept; ordinary ПП without reference after advance used up: pravilnik wording favours it, not stated — advance-series-end-partial-delivery.md.
- Removing/changing agreed goods during an advance: no rule anywhere (the АП item is only "Аванс" qty 1; goods list is only advert text on request). Item removal before issue is "optional" (Q10 П3) and concerns ordinary receipt editing. The goods list is the till's own record.

## NOT in the documents (gaps)
- Payment type/amount on the closing АР and on the final ПП (PURS-QUESTIONS 24).
- Buyer ID on the closing АР (25). Reference variants for several АР (26). Cancelled АП inside a chain: next reference (27).
- Rate change between advance and delivery (9): no text. Guide §9.1: АР "по стопи Ђ" per rate of the advance; Q12 says use only rates from PFR; refund-after-rate-change.md for referentDocumentDT. Advance at Ђ, goods at Е: PURS-QUESTIONS 28.
- АП -> РП reference allowed or not (30). Refund of ПП that followed an advance (35); cancelling such a ПП.
- Whether SUF checks the referenced АП is the last/open one, an advance sum cap, a deadline for the final ПП/АР after advance, a maximum number of АП in a chain.
- Advert field maximum length.
- Whether a deadline exists for refunding an advance: none found.

## Practice of other systems (not a rule)
- Nothing found on how other ESIRs handle goods changes or advance statements (advance-own-number.md).

## Open
- See "NOT in the documents". Version note: G v1.17 p. 43-44 quote "Промет Рефундација" in partial realization (typo); v1.15 same.
