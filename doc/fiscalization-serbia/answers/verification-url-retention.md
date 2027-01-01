# Verification URL: content, length, rebuild, retention, check without URL, copy

- Questions: Can a receipt be verified/retrieved at PURS without the URL? What is in verificationUrl, how long, can it be rebuilt from stored fields?
- Questions: Who must keep URL/journal/QR and how long? Does a copy get its own URL and journal? Smallest set of the PFR response to keep?
- Checked: 2026-12-29T15:40Z

## Check without the URL
- Public manual form https://suf.purs.gov.rs/verify/ (no login, reCAPTCHA), required fields: ПФР број рачуна, Бројач рачуна (e.g. 123/123), Укупан износ рачуна, ПФР време (server time zone). No PIB, items or URL — sources/web/suf-verify-form.txt (re-fetched 2026-12-29).
- The pravilnik names only QR and hyperlink as routes; the manual form is not in it — Pravilnik o načinu provere 31/21 čl. 3.
- On a valid receipt the buyer sees the data and may download a copy electronically (čl. 4); checking is possible 10 years from issue (čl. 5) — sources/web/pravilnik-provera-prijavljenih-racuna-31-21.txt.
- No API or taxpayer-portal retrieval for ESIRs found.

## URL content and rebuild
- URL = base from SetVerificationUrl command + URL-encoded base64 of: version 0x03, requestedBy 8, signedBy 8, totalCounter i32 LE, transactionTypeCounter i32 LE, total x 10000 u64 LE, time ms u64 BE, invoiceType 1, transactionType 1, buyerId length 1 + 0-20, encryptedInternalData 256/512, signature 256, MD5 of all previous 16 — sources/web/taxcore-Create-Verification-URL.txt.
- Length: 572-848 bytes before encoding; about 850 characters with 256-byte internal data (official sample, Create-Invoice.txt:431), about 1200 with 512 (computed). Which the Serbian card uses: not known until a test card.
- Every input is in the POS request or InvoiceResult (requestedBy, signedBy, sdcDateTime, counters, totalAmount, types, buyerId, encryptedInternalData, signature) — Create-Invoice.txt:374-398. So it can be rebuilt (inference from the layout).
- Caveat: InvoiceResult sample sdcDateTime has whole seconds while the URL holds milliseconds (Create-Invoice.txt:411; sample URL decodes to .000). Whole seconds are not prescribed: rebuild at receipt time, compare, keep the string if it differs.
- The URL contains encryptedInternalData and signature, so storing all three is redundant. Internal data is readable only by PURS — taxcore-Internal-Data.txt.

## Retention
- Law, pravilnik, guide: no duty found for ESIR or its maker to keep URL, QR or journal after issue.
- ESIR electronic journal: list of all issued receipts with search, last 30 days — guide v1.17 §7.4.2 П16 (txt:878-884). It does not say the journal text or QR must be shown.
- Internal memory data need not be kept after transfer to PURS — Zakon čl. 8 st. 5 (PFR side).
- The PFR puts URL and journal into the audit package (status 78 without URL; Create-Invoice.txt:136) — PURS holds them.
- QR/hyperlink is mandatory when the receipt is issued — Zakon čl. 5 st. 2 tač. 15; guide П12 (txt:1160-1173). Until the original is printed, keep what printing needs (reprint-after-print-failure.md).

## Copy
- A copy is a new request to the PFR (invoiceType Copy, referentDocumentNumber mandatory, referentDocumentDT optional) and gets its own invoice number, signature, URL and journal — Create-Invoice.txt:105-117, 374-398; Invoice-and-Transaction-Types.txt:39. The original's strings are not inputs.

## Smallest set to keep (inference)
- To show/check: invoiceNumber, invoiceCounter, totalAmount, exact sdcDateTime.
- To copy/refund: the request data (items with labels, name, price, quantity; payments; cashier; buyer ID, cost center) + invoiceNumber + sdcDateTime; taxItems (label, rate, amount).
- To recreate the QR/link of the original: URL, or encryptedInternalData + signature (binary, 512-768 bytes).

## Open
- Link expiry: not stated beyond the 10-year check window.
- Manual form untested: exact time format/seconds, amount format, whether it shows the journal. Test on sandbox.
- Whether the PFR checks a copy's items against the original: not documented.
- Accounting/tax retention (outside PURS documents): not checked.
