# Number of another document on the fiscal receipt (Pravilnik čl. 11 st. 2-3)

- Questions: does "други рачун или сличан документ" mean the advance receipt or the predračun? Where does its number go?
- Checked: 2026-12-27T19:14Z

## Rules
- St. 2: the duty applies when "поред фискалног рачуна" the buyer also gets "други рачун или сличан документ, а који се не сматра фискалним рачуном у смислу члана 5. став 1. Закона" — sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:208-212; same in sources/web/pravilnik-31-21-preciscen-49-22-cl2a-11-12.txt
- St. 3: the receipt shows "позив на број или други идентификациону ознаку" of that document — pravilnik:213-216
- Advance receipt is excluded: it is a fiscal receipt (Zakon čl. 5 st. 1; Pravilnik čl. 2 st. 3). Its reference is čl. 11 st. 1 tač. 2
- Predračun is literally "not a fiscal receipt" (Pravilnik čl. 2 st. 4 tač. 3), but its reference has its own rules: čl. 11 st. 1 tač. 4 (ПП) and 5 (АП). So st. 2 is not only about it: st. 2 would add nothing
- referentDocumentNumber / "Реф. број" holds only the PFR number of a previous fiscal document ("In all cases, this field must contain SDC Invoice Number", requestedBy-signedBy-Ordinal) — sources/taxcore-en/Create-Invoice.txt:105-115; help "Референтни-број"; guide v1.17 П6 (only exception: pre-eFiscalization XXXXXXXX-... number)
- No source names examples (отпремница, e-faktura, contract) or a place/label on the receipt for the other document's number
- Extra text on the receipt is allowed, in a smaller font than the other data — Pravilnik čl. 12

## Open
- Which documents are "similar" and where the number is printed: audit 2026-12-24 proposes PURS 50 (not yet in PURS-QUESTIONS.md)
- Reading that an otpremnica or a PDV/SEF invoice for the same sale is meant is inference from the wording, not stated
- Whether text below the end line (advert font) satisfies st. 3
- АП from a predračun: tač. 5 against help matrix, PURS 30
