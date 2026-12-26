# eOtpremnica (electronic dispatch note) and "electronic kalkulacija"

- Questions: which newer electronic document obligation was added around 2024 ("elektronske kalkulacije"); does it touch the till, the web back office (stock, goods receipt), or neither; do other vendors offer it?
- Checked: 2026-12-24T20:29Z

## Rules
- The match is eOtpremnica + ePrijemnica: Zakon o elektronskim otpremnicama, Sl. glasnik RS 94/2024, 109/2025, 80/2026; state system (SEO), separate from SEF and from fiscalization — sources/web/zakon-o-elektronskim-otpremnicama.txt
- Subjects: VAT payers, plus non-VAT persons that dispatch, move or receive excise goods — čl. 2 tač. 4
- Retail sale under the fiscalization law needs no e-otpremnica — čl. 3 st. 2 tač. 2
- From 1 January 2026: public sector; private sector sends to public sector; excise goods: private sector sends and receives (incl. non-VAT) — čl. 16
- From 1 October 2027: private sector sends to and receives from private sector (all goods) — čl. 16 st. 7-8
- Recipient: confirm physical receipt the same day, at latest 3 working days (čl. 7 st. 5); send prijemnica within 8 days of that (čl. 8 st. 1); private recipient silent = rejected in full (čl. 8 st. 3)
- Data errors are not penalised in inspection through 1 January 2027 (80/2026); the duty itself is not postponed.
- No state "electronic kalkulacija" found. Kalkulacija prodajne cene is the retailer's own document behind the KEP debit; KEP may be kept electronically, printed on request (Pravilnik o evidenciji prometa čl. 10, 15 tač. 1, 18) — sources/web/pravilnik-o-evidenciji-prometa.txt
- API, fields, statuses, retention: see eotpremnica-api.md

## For ECRS
- Till (ESIR + L-PFR): not touched (čl. 3 st. 2 tač. 2).
- Web / goods receipt: touches shops that receive coffee, alcohol, tobacco now, and every VAT-payer shop from 1 October 2027. Optional product feature, not an ESIR approval item (the law puts no duty on the till software).

## Practice of other systems (not a rule)
- Teron ESIR: eOtpremnica API key, inbound sync, confirm receipt, accept/reject, take articles from the note — https://api.teron.rs/
- Tezga eKasa: advertises sending e-otpremnice and SEF invoices from the till — https://trek.rs/clanak/tezga-e-kasa-api-integracije-automatizacije-vodic
- BKC Soft: advertises eOtpremnice integration (search snippet) — http://bkcsoft.rs/

## Open
- Whether a non-VAT (paušal) trader with non-excise goods ever has the duty: the wording of čl. 2 tač. 4 says no; some vendor blogs disagree.
- Which goods are excise (coffee, alcohol, tobacco per secondary sources; Zakon o akcizama not read).
- A later amendment to the Pravilnik o evidenciji prometa not ruled out. Not in PURS-QUESTIONS (not a PURS subject; Ministry of Finance).
