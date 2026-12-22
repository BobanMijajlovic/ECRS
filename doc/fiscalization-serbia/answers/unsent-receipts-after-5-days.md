# Unsent L-PFR receipts after the 5-day deadline

- Questions: What happens when offline receipts are not sent to PURS within 5 days (law, technical blocks, late audit, what the taxpayer must do)?
- Checked: 2026-12-17T13:40Z (builds on switching-lpfr-vpfr-conditions.md)

## Rules
- Deadline: Law čl. 8 st. 2 — "најкасније у року од пет дана од дана издавања појединачног фискалног рачуна", per receipt — sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt:80; same in obaveze-obveznika-fiskalizacije-2025-01.txt:1076.
- Offence: Law čl. 16 st. 1 t. 2 (:138) — fixed fine: legal entity 300.000 din; responsible person 50.000 (st. 2); entrepreneur 150.000 (st. 3); natural person taxpayer 50.000 (st. 4). (NOT čl. 15; the earlier answer file was wrong and is corrected.)
- Ban on activity (čl. 12, 15/90 days/1 year) is only for not recording receipts at all (čl. 12 st. 1 refers to čl. 4 st. 2), not for late sending — :100-105. Čl. 13: for other violations PURS issues a decision to fix within a set time; if not fixed, temporary ban on activity until fixed (:111-117).
- No exception in the law for outage, fault, force majeure; no duty to notify anyone; čl. 8 st. 2 allows delay only while there is no connection and still requires sending "immediately once the connection is back". Čl. 8 st. 5 (:83): data stays in the device memory until transferred.
- Technical: nothing in the guide v1.17 or TaxCore pages ties the 5 days to a block. Only trigger for audit: card total >= 75% of max limit -> `auditRequired` (taxcore-en/Get-Status.txt:40). Audit package has no time limit in guide; the L-PFR "must be fully functional during an audit" (taxcore-en/Audit-Process.txt:8). No status/warning for the 5-day age found in Get-Status or guide.
- Late sending: no rule refuses it. Submit-Audit-Package returns status per package; only 4 = verified (package then deleted), other statuses: do not delete and (except 1) do not resubmit — taxcore-en/Submit-Audit-Package.txt:48-73. Risk: status 75 "SDC time ... in the past compared to the time of invoice arrival ... gap is greater than the allowed tolerance period" (:70); tolerance value NOT documented in the pages we have. Whether TaxCore (PROD) rejects/accepts packages older than 5 days: not documented.
- Local audit (USB): guide v1.17 sec. 14 П1-П4, p. 33-34 — only used when L-PFR has no internet; no deadline different from the law's 5 days is stated.
- What the taxpayer must do when it can't connect: law only says send once the connection is back; guide/regulations name no other procedure (no mandatory PURS visit found). Local audit is the technical way without internet.

## Practice of other systems (not a rule)
- Teron L-PFR seems to lock after 5 days without internet (unofficial, from a technician, LPFR.md:195); the law does not ask for it.

## Open
- Not in docs: how PURS treats an overdue package at TaxCore (accept/reject/flag), the status-75 tolerance value, whether a late send removes the offence, any force-majeure leniency in supervision. Related: PURS-QUESTIONS 13, 14 (audit deletion/backup); suggest a new question: "Does TaxCore accept audit packages older than 5 days, and what is the tolerance for status 75?"
- Design (ours, not law): ESIR can compute the age of the oldest undelivered receipt from its own journal / L-PFR audit state and warn early (e.g. day 3-4), show a persistent red banner after day 5; since law and L-PFR impose no block, the till should not block sales on its own (Teron's lock is vendor choice), but must keep telling manager to connect/run local audit.
