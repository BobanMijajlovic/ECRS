# L-PFR approval, item by item

- Questions: What does PURS require to approve our L-PFR (questionnaire 7.4.3, documents, technical review, sandbox tests, registration as an approved element)?
- Checked: 2026-12-22T20:40Z

Sources: G = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt (same md5 as the PDF on purs.gov.rs today); MT = sources/web/purs-help-lpfr-manual-testing.txt (manual testing guide v1.0); HP = sources/web/purs-help-approval-pages.txt; SDC = sources/web/purs-help-sdc-analyzer.txt; TC = sources/taxcore-en/.

## Rules: questionnaire G 7.4.3 (l.1235-1637). M = обавезно; no mark in guide = declaration

- 1 Applicant: П1 contact name
- 2 Documents, electronic: П1 product description M; П2 user manual (card, configuration, Local and Internet audit) M; П3 install/integration manual M (may be part of the user manual)
- 3 Product type: П1 hardware, П2 software, П3 integrated ESIR+L-PFR, П4 other
- 4 Installation: П1 on premises, П2 cloud, П3 self-install, П4 other
- 5 Display: must show device status, smart card information and running processes: П1 LED, П2 screen, П3 app notifications, П4 other
- 6 Link to ESIR: П1 Wi-Fi, П2 Ethernet, П3 other
- 7 OS: П1 Windows, П2 Linux, П3 Android, П4 iOS, П5 macOS, П6 embedded, П7 other
- 8 Manual test items: П1 sample ready; П2 needed hardware/cables; П3 works with the secure element (card reader); П4 activation licences if software (HP "pm": download link + manual section)
- 9 Visible identification: П1 hardware: maker, serial, SW and HW version on the device; П2 software: maker, serial, SW version easily reachable
- 10 Operations (all M): П1 signs offline; П2 uses the secure element to sign and keep internal data; П3 authenticates with the PKI-applet certificate to get the SUF token; П4 uses the token; П5 processes all SUF commands; П6 documentation states how many receipts internal memory holds offline; П7 records receipts while sending audit data; П8-П13 reads PIB, JID, taxpayer, shop name, address, municipality from the secure element; П14 own UI shows operational state (works / not); П15 memory keeps data without power; П16 computes tax from amount and labels; П17 gets tax rates via Tax Rates Command (at init or change, with valid-from), automatically or manually; П18 never deletes or overwrites audit packages without Proof of Audit; П19 passes the proof to the secure element immediately; П20 does not slow the ESIR; П21 proof required before freeing memory; П22 changing the card does not stop internet or local audit of stored data; П23 data format per technical guide; П24 SUF commands processed in order
- 11 Clock: date-time ISO 8601, NTP correction at least every 48 h, documentation on checking and sync. П1 drift at most 3 minutes a year M; П2 NTP server URL can be changed M; П3 software L-PFR: adequate alternative drift control, documented (e.g. a receipt cannot be older than the previous one) M
- 12 Error reports: П1 stores all errors as in the technical guide M; П2 chronological, local time (date, hour, minute) M; П3 easy export (USB, SD), readable M; П4 covers at least 30 days, OPTIONAL; П5 does not use the memory reserved for signed receipts M
- 13 Audit (M): П1 both Local and Internet audit; П2 all data AES-256 with the key from the technical guide; П3 same format for both; П4 always produces the status of "Get Status Command"; П5 talks to SUF as the guide says; П6 commands JSON stored in a folder named by JID (D:\{JID}\{JID}.commands); П7 stores the audit data locally before answering the ESIR
- 14 Local audit (M): П1 on request writes to USB/SD in the guide format; П2 {JID}\Audit\ folder, creates it itself; П3 Audit folder = ARP.bin (Begin Audit APDU result) + packages {JID}-{JID}-{n}.json; П4 notifications at start and end; П5 reads and applies the end-of-audit command from the {JID} folder
- 15 Internet audit (M): П1 per the guide; П2 sends earlier unsent packages first; П3 sends continuously while packages and internet exist; П4 keeps packages until Proof of Audit; П5 starts proof of audit periodically, not more often than every 5 minutes
- 16 Receipts (M): П1 receives and processes the request; П2 verifies its structure; П3 tax by currently active rates; П4 rounds all sums to 4 decimals half-up; П5 sends to the secure element with current date-time and PIN (ISO/IEC 7816-4); П6 receives the signed receipt; П7 builds journal and verification URL; П8 returns the data to the ESIR; П9 shows errors as in the guide (e.g. 1300)
- 17 Certificates/QR (M): П1 sends audit data for every kind П, А, К, О, Р; П2 creates a unique URL for the QR; П3 signature lets integrity and authenticity be verified
- 18 Forbidden: П1 on error returns only codes from the codebook (own codes accepted only if in the L-PFR user documentation); П2 rejects a non-existing or inactive tax rate, or one not active when the referenced document was issued; П3 communication protocol parameters cannot be changed; П4 PIN only in RAM, re-entered after restart; П5 no answer to a receipt request without a direct link to the secure element
- 19 SDC-Analyzer: list of completed tests (upload)

## Rules: documents (MT "Корисничка документација", all L-PFR)

- Brochure or product web page (illustration mandatory for hardware)
- User manual, at least: supplier contact data; description and configuration; safety requirements and warnings; setting system parameters (e.g. tax rates); setting operational parameters; issuing receipts (all kinds, sale and refund), reports; peripherals; error messages and finding the cause; how to connect L-PFR to the ESIR; how to install, configure and connect the secure element
- Install manual (may be in the user manual): items/tools list; all steps to working state; warnings about damage to product or OS and injury
- Visual check: maker, serial, HW/SW version on the product must match documentation and questionnaire
- Language Serbian, electronic form — G §7 (p.15-19); upload as file or link (HP "pd": all questions mandatory)

## Rules: tests

- SDC Analyzer Win App is part of the L-PFR approval: needs an extra smart card from the developer portal; Get Status implemented first; each new application gets a registration code for that product version which must be implemented on the L-PFR, plus software version and product name (version must equal the one in the application, else results are not shown); 28 steps; results appear in chapter 19 — SDC
- Manual cases (MT): internet audit (sign, proof of audit in about 5 min); SE limit exceeded online: visible warning, next receipt blocked until proof; same offline; export to USB/SD with "in progress" and "done" notices, works with or without the card; local audit starts automatically on inserting USB/SD (a start command is acceptable for software L-PFR); commands on the same drive run before the audit starts; export format; upload; download of commands, execution from USB with notices "recognised" and "executed, operational"; result file {JID}.results and its upload
- Get last signed invoice by RequestId; receipts can be issued during local audit; all 10 kind x type combinations (ПП ПР АП АР ОП ОР КП КР РП РР) sent by Postman/Swagger, checked by QR/URL and journal
- Card pulled: L-PFR stops issuing; card back: PIN required again; status codes before/after PIN; Attention returns 200
- No card: environment-parameters 1300 [400], status gsc 1300/1500/0210 [200], pin 1300 [200], invoices 1300 [400], invoices/{id} 1300 [400]. Card, no PIN: status 1500,0210; invoices 1500; wrong PIN 2100 [423]; right PIN 0100 [200]
- Status and error codes returned as text/plain; charset=utf-8, while ESIRs developed on the development L-PFR expect application/json; errors sorted by priority (MT "Остали тестни случајеви")

## Rules: technical guide (TaxCore) obligations beyond the questionnaire

- POS API v3 (v4 only Eswatini): Attention, Get Status, Verify PIN, Create Invoice, Get Last Signed Invoice, Environment Parameters; error format {message, modelState[{property, errors[]}]} — TC POS-to-SDC-Protocol, Error-Messages-Format
- "E-SDC device": Ethernet or Wi-Fi (IEEE 802.3, >=100 Mb/s), RJ45, unique MAC-48, configurable IP settings — TC POS-to-SDC-Protocol (written for a device)
- Codes 0000 0100 0210 0220, warnings 1100 (storage 90%) 1300 1400 (75% SE limit) 1500 1999, errors 2100 2110 2210 2220 2230 2310 2400 2800-2809; 2809 = card certificate expired — TC Status-and-Error-Codes
- SUF API: token by client certificate, initialization commands, notify online status every 1-5 min, submit audit package, ARP, notify command processed — TC SDC-to-TaxCore.API-Protocol
- Commands 0 SetTaxRates (future-dated kept in non-volatile memory, higher groupId wins), 1 SetTimeServerUrl, 2 SetVerificationUrl, 5 ForwardProofOfAudit, 7 SetTaxCoreConfiguration, 8 ForwardSecureElementDirective; executed in order; results reported — TC Commands, Set-*
- Get Status returns make, model, softwareVersion, hardwareVersion, deviceSerialNumber (MRC format), uid, lastInvoiceNumber, gsc, mssc, supportedLanguages, protocolVersion 1.0.0.0 — TC Get-Status
- MRC = ProductCode-ProductVersionCode-DeviceSerialNumber: the two 4-character codes come from the Tax Authority during accreditation; serial (max 32) is ours per installation; mandatory in the audit package — TC Create-Invoice (mrc)

## Rules: registration as approved element

- Each element separately, request filed before delivery, only electronically on the PURS portal, with technical documentation — Uredba 32/21 čl. 8 st. 1, 4, 6; Zakon čl. 6 st. 6
- PFR cannot work without the secure element (Uredba čl. 4 st. 1); basic functions čl. 3
- Steps: sandbox registration (tap.sandbox.suf.purs.gov.rs) -> confirm -> review -> developer certificate -> technical application (questionnaire) -> technical review -> administrative application (choose jurisdiction PURS) -> Технички одбор decision — G §7.1-7.8; sources/web/purs-help-application-statuses.txt
- Rešenje within 15 days of the approval request, with IB and report; duration of the technical review not stated — Uredba čl. 8 st. 5; G §7.8.3
- Change of the element: new request for every element affected — Uredba čl. 9; G §7.9 (function or receipt look; updated HW/SW version, new samples)
- Revocation: non-conforming work or use, change of the technical guide (Uredba čl. 10); also uncorrected error, no adaptation to law/guide, differs from approved model, supplier's request (G §7.10). Stop selling, withdraw (G §6). After the deadline SUF can lock the secure element (Uredba čl. 4 st. 2 t. 5)
- Holder duties: keep conform, fix defects, report defects/abuse, periodic checks at taxpayers — G §6, §7.6
- Public register: applicant name, PIB, registry number, address; element name, type, IB; decision numbers — Uredba čl. 11
- Delivering an unapproved element: 300.000 din for a legal entity — Zakon (l.151)

## Data delivery rules (see pravilnik-dostavljanje-podataka.md)

## Open
- Guide vs manual testing guide: ARP file is "ARP.bin in {JID}\Audit\" (G 14 П2-П3) but "{UID}.arp in the {JID} folder" (MT, which also puts packages in {JID}\). Follow the guide and TaxCore; ask PURS. Not in PURS-QUESTIONS
- Error body format: text/plain (MT) vs JSON error model (TC Error-Messages-Format). Ask PURS or confirm with SDC Analyzer. Not in PURS-QUESTIONS
- TaxCore pages on local audit, audit package creation and APDU are not saved in sources/taxcore-en (not re-read here)
- "As described in the technical guide" for error reports (12 П1): no error-log format found
