# Tax label format (type, length, which labels exist)

- Questions: can a tax label be longer than one character; what do the documents say about its type and length; which labels exist?
- Checked: 2026-12-30T15:01Z

## Rules
- A label is a `string`; `items[].labels` is Array[string], at least 1 entry, no duplicates. No one-character rule and no maximum length is written — sources/taxcore-en/Create-Invoice.txt:168-176, 241, 401
- A length limit exists on the server side (error 2820 "Label length is exceeded", replaced by 2803), value not published — sources/taxcore-en/Status-and-Error-Codes.txt:208-210
- Labels are defined by the fiscalization management system, so the set is the Tax Authority's and can change — Pravilnik 31/21 čl. 5
- ESIR takes rates from the PFR/SUF, uses only those, supports the current number of labels with room to grow — guide v1.17 Deo 12 П1, П3, П6 (sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:930-960)
- Guide example "A = 20%, Б = 10%, В = 0%, Г = 0.25" is illustrative; only the labels the PFR returns are valid — same, :934-942
- Serbian samples use one Cyrillic letter: Ђ, Е, Г, А — guide v1.17 (:1807-1813, 2612-2620)
- English TaxCore samples use one Latin letter (A, B, C, D, E, F, N, P): generic TaxCore examples, not Serbian values — Get-Status.txt, Tax-Rates.txt
- So script must not be assumed: Cyrillic А (U+0410) and Latin A (U+0041) are different strings; store the label exactly as the PFR returns it.

## Practice of other systems (not a rule)
- Four labels, one Cyrillic letter each: Ђ 20%, Е 10%, Г 0% exempt, А not in VAT; list read from the security element and extendable — https://fiskalapi.rs/en/tax-labels/

## Open
- Maximum label length and whether it is always one letter: not in the documents; not in PURS-QUESTIONS.
- Today's live list was not read: `/api/v3/tax-rates` (sandbox and production) fails TLS certificate verification from this machine. Check `allTaxRates` with the test card or from a machine that trusts the certificate.
