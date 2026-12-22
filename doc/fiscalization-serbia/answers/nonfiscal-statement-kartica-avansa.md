# Non-fiscal ESIR print (Kartica avansa)

- Questions: may an ESIR print a non-fiscal statement of an advance chain (all АП/АР/ПП with PFR number, date, amounts per label, verification URL, "ОВО НИЈЕ ФИСКАЛНИ РАЧУН")? Any wording/layout/QR limits?
- Checked: 2026-12-14T15:14Z

## Rules
- No rule found that forbids or limits an ESIR printing other, purely non-fiscal documents (statements, reports). Law, Pravilnik 31/21, guide v1.17 and obaveze 2025-01 contain no ban and no wording for them — grep of all sources.
- Pravilnik 31/21 čl. 2 st. 4-8 lists the only fiscal documents besides receipts: КОПИЈА, ОБУКА, ПРЕДРАЧУН ("не сматрају фискалним рачунима"); they must differ visually from fiscal receipts and carry "КОПИЈА"/"ОБУКА"/"ПРЕДРАЧУН" plus "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" (st. 8 tač. 4) — pravilnik-vrste-fiskalnih-racuna-31-21.txt:46-59
- That text must be unalterable, font at least 2x the other text — Pravilnik čl. 2 st. 9, :57-59; guide v1.17 p. 28 П10 (:1131-1140); examples p. 50-51 (:2372, :2438)
- So "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" is mandatory only for КОПИЈА/ПРЕДРАЧУН/ОБУКА, not prescribed for other prints; using it on a statement is allowed by nothing and forbidden by nothing (own choice).
- Fiscal receipt content (QR/hyperlink for verification, PFR number, "КРАЈ ФИСКАЛНОГ РАЧУНА") is a required element of the fiscal receipt itself — Zakon čl. 5 (tač. 15 QR, 16 reference); guide v1.17 p. 28 П12 (:1160-1171). The guide's example layouts frame copy/proforma with the "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" header and footer (p. 50-51).
- Guide v1.17 sec. 9 (ESIR forbidden functions): ESIR must not omit or change any mandatory receipt data from the PFR (П2, П3) — :756-775. Concerns the fiscal receipt, not a separate statement.
- Advertising and other text is allowed on the fiscal receipt — Zakon čl. 5 (:56), obaveze-obveznika-fiskalizacije-2025-01.txt:302.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Documents say nothing about a non-fiscal statement that repeats fiscal data/URLs/QR. Safe reading: do not reproduce the PFR "КРАЈ ФИСКАЛНОГ РАЧУНА" line or the QR as if it were a receipt; show PFR numbers and the verification URL as text lines only; keep the layout clearly different (own title, no fiscal header). This is a design inference, not a rule. Not in PURS-QUESTIONS; candidate for PURS.
