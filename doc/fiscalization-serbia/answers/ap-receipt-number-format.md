# АП receipt number: PFR number format, length, advert field

- Questions: Format/max length of PFR receipt number (requestedBy-signedBy-counter) and counter on АП; which parts print; limit of own advance number in advert field.
- Checked: 2026-12-14T09:56Z

## Rules
- PFR number = `requestedBy-signedBy-totalCounter`; counter shown as `transactionTypeCounter/totalCounter` + type letters (e.g. `5/20АП`) — sources/taxcore-en/Create-Invoice.txt:305-312
- requestedBy/signedBy = UID of the Secure Element certificates; all guide examples use 8 chars (`Y9ANWU3Y-Y9ANWU3Y-20`, `7AF4D9BC-E3B30A1A-150493`); the 8-char length is only shown in examples, no sentence fixes it — tehnicko-uputstvo v1.17 p.28 (П11), p.43-44 (АП sample, line 1952-1953), p.47-48
- totalCounter / transactionTypeCounter = integer, no maximum stated; examples up to 6 digits (150493) — Create-Invoice.txt:388-389; guide line 1158
- Printed on receipt (П11, mandatory): "ПФР време", "ПФР број рачуна", "Бројач рачуна" — guide p.28 lines 1140-1158
- Response invoiceNumber has no stated max length. Request-side limits: referentDocumentNumber (where a later АР/ПП cites the PFR number) MaxLength 50; request invoiceNumber (ESIR number) MaxLength 60 — Create-Invoice.txt:104,224. PFR number (8+1+8+1+digits) fits in 50 for any realistic counter.
- Advert field ("Поље за рекламу") below end line: P14 mandatory for class 3 (Advanced), optional 1,2,4 — guide p.29 line 1183-1185. On АП the cashier may enter advance items at buyer's request; on final ПП must enter number and date of the last АП — guide p.40 lines 1825-1830.
- No max length for advert text is stated in guide v1.17, in TaxCore Create-Invoice, or in the PURS help. Only limit is receipt width (57 mm / 80 mm paper, П1/П2, guide line 969-970).
- No rule on an ESIR-own advance number; nothing forbids printing one in the advert field, but the legally required reference is the PFR number + date of last АП.

## Practice of other systems (not a rule)
- not searched

## Open
- Advert field max length not in docs; not in PURS-QUESTIONS.
