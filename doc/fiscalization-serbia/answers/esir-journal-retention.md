# ESIR electronic journal retention

- Questions: How long must an ESIR keep issued receipts (and PFR responses) locally? May older ones be deleted once our server has them? Does any rule require per-item sales data to be kept?
- Checked: 2027-01-01T17:48Z

## Rules
- ESIR must list all receipts issued on the device with search for one receipt (electronic journal): "Обавезно за последњих 30 дана" — guide v1.17 §7.4.2, ESIR item П16, page 23 (sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:878-884).
- No longer ESIR retention period and no per-item retention rule found in guide, zakon, pravilnik, uredba or obaveze.
- Duty to keep fiscal data in the EFD's internal memory ends at transfer: "након чега нема обавезу даљег чувања података" — Zakon o fiskalizaciji čl. 8 st. 5; Pravilnik o čuvanju i zaštiti podataka u internoj memoriji 31/21, 99/21, čl. 2-3. Successful transfer = SUF verified and issued the proof of audit (čl. 3 st. 2). This is the transfer to SUF, not to our server.
- The uredba gives that storage duty to the PFR ("чува податке ... у интерној меморији све до безбедног преноса у СУФ", Uredba 32/21 čl. 3 st. 1 tač. 7); the EFD as a whole (ESIR + PFR + card) "чува податке о свакој трансакцији" (čl. 2).
- The E-SDC puts the journal into the audit package sent to PURS (sources/taxcore-en/Create-Invoice.txt:136).
- So deleting receipts older than 30 days from the ESIR conflicts with no fiscalization rule found. A server copy does not replace П16: the last 30 days must be listable on the device.
- PURS ESIR manual test "Листа рачуна и претрага (опционо)" expects a list of "све претходно издате рачуне" (sources/web/purs-help-esir-manual-testing.txt:245-262); test page, the guide's 30 days is the requirement.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Retention of sales records for accounting/tax purposes (zakon o računovodstvu, porez) is outside the fiscalization documents; not checked (pfr-requirements-audit.md R35). Not in PURS-QUESTIONS.
