# Smart card PIN: local L-PFR vs V-PFR

- Questions: When is the card PIN entered, by whom, may ESIR/L-PFR store it? Protocol (1500/2100/2110)? V-PFR authentication (PIN/PAC/pfx)? Practice of others?
- Checked: 2026-12-15T22:00Z

## Rules
- L-PFR must not store the PIN anywhere except working memory; after an L-PFR restart the operator/cashier must enter it again — guide v1.17 sec. 18 "Забрањене функције" П4, page 35 (sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:1625): "Л-ПФР не сме нигде да складишти ПИН код, осим у радној меморији. Када се Л-ПФР рестартује, оператер/касир мора поново да унесе ПИН код."
- L-PFR sends the PIN to the secure element together with the invoice data (ISO/IEC 7816-4), mandatory — guide v1.17 sec. 17, П5 (:1574).
- PIN is 4 digits, chosen by the taxpayer when requesting each card; needed at start of operation (until the card is removed from the reader), for SUF portal login, "sometimes when issuing an invoice (depending on POS setup)" — taxcore-en/Smart-card-PIN.txt.
- Verify PIN `POST /api/v3/pin`, body = 4 ASCII digits: "0100" ok, "2100" wrong (SE 0x6302/0x6303), "2110" tries exceeded, card locked, must be returned to the Tax Authority (0x6310), "2806" bad format, "1999" other, "1300" no card — taxcore-en/Verify-PIN.txt:36-45.
- After "0100" the E-SDC keeps the PIN in volatile memory "until the smart card is removed from the reader or the E-SDC is switched off"; POS need not resend. On "1500" (card removed, reader/E-SDC fault) POS must call /pin again, "ask the user for the PIN or other way as per the POS internal policy" — Verify-PIN.txt:2-3; Get-Status `isPinRequired` = true if PIN not entered or last attempt wrong — Get-Status.txt:36-37.
- The PIN of the PKI applet (client TLS certificate on the card, used for TaxCore.API token) is the same as the SE PIN; needed to read the certificate via PKCS#11 — taxcore-en/Authentication.txt:24.
- V-SDC: POS sends the invoice to the V-SDC with client certificate; "the cashier needs to provide a valid PIN (from smart cards) or PAC (for .pfx certificates)" — taxcore-en/Typical-Process-Flow.txt:10; header `PAC: <value>` only for V-SDC — Create-Invoice.txt:37; Developing-a-POS.txt:70-71 (pfx + PAC, or smart card + PIN).
- Law, pravilnik, uredba, obaveze obveznika: nothing on PIN (grep found no hit). Rule is only in the technical guide and TaxCore help.

## Practice of other systems (not a rule)
- Search found no public manual of another Serbian ESIR/L-PFR on PIN entry (Minimax ESIR is web-based, no PIN: https://rs-minimax.knowledgeowl.com/help/pdfexport/id/620a1404d72cc41c437b23c8).

## Open
- Number of wrong PIN tries before lock: not in the docs found (SE applet APDU docs not saved); ask PURS or test on sandbox card.
- Whether a V-PFR ESIR may store PAC/pfx password locally: P4 is stated for L-PFR only; documents say "cashier needs to provide" but give no storage rule. Not in PURS-QUESTIONS.
- "Dozvoljeno po isteku sesije": no session timeout rule for the PIN exists in the docs; only restart / card removal.
- Postponing the PIN dialog ("Kasnije") and selling meanwhile: no rule; technically L-PFR cannot sign without the PIN (status 1500), so no fiscal receipt until /pin returns "0100". Not in PURS-QUESTIONS.
