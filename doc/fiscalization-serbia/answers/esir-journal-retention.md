# ESIR electronic journal retention

- Questions: How long must an ESIR keep issued receipts (and PFR responses) locally? Does any rule require per-item sales data to be kept?
- Checked: 2026-12-21T20:28Z

## Rules
- ESIR must list all receipts issued on the device with search for one receipt (electronic journal): "Обавезно за последњих 30 дана" — guide v1.17, ESIR item П16, sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:878-884 (page 23 of 54).
- No longer ESIR retention period in guide, law, pravilnik, uredba or obaveze; no per-item retention rule either. The 30 days is the only number.
- The duty to keep fiscal data in the internal memory ends at transfer: "након чега нема обавезу даљег чувања података" — zakon o fiskalizaciji čl. 8 st. 5 (zakon-...:83); obaveze-obveznika-fiskalizacije-2025-01.txt:1089-1095, 1120-1135 (applies to the EFD's internal memory, i.e. PFR side).
- L-PFR error report: at least 30 days optional (pfr-requirements-audit.md R34); L-PFR keeps audit packages until Proof of Audit (R23). PFR side, not ESIR journal.
- TaxCore: the E-SDC always puts the invoice text (journal) into the audit package sent to PURS (taxcore-en/Create-Invoice.txt:136) — so PURS holds the receipts, not our till.
- Therefore purging/archiving local receipts older than 30 days to the server does not conflict with the PURS documents.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Retention of sales records for accounting/tax purposes (zakon o računovodstvu, porez) is outside the PURS fiscalization documents; not checked here (pfr-requirements-audit.md R35).
