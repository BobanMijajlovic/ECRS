# Verification URL: content, rebuild, retention

- Questions: Can a receipt be verified/retrieved at PURS without the URL (manual form, taxpayer portal, API)? What is in verificationUrl, how long, can it be rebuilt from stored fields? Who must store the URL/journal and how long? Does the link expire?
- Checked: 2026-12-22T10:04Z

## Rules
- URL = base from SetVerificationUrl command (`https://<host>/v/?vl=`) + parameter `vl` built by the PFR from receipt data, internal data and signature; "E-SDC generates a verification URL" after signing and journal — taxcore-en/Typical-Process-Flow.txt:32; Set-Verification-URL-Command.txt:1-6; ENDPOINTS.md:100.
- Content per guide: the QR holds "URL за проверу исправности рачуна, као и интерне податке и дигитални потпис" — guide v1.17 П12, sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:1160-1170. Values in the URL must match sdcDateTime and the other signed fields — taxcore-en/Submit-Audit-Package.txt:7.
- Length: official samples are ~858 characters (sandbox base + `vl=` value, URL-encoded) — taxcore-en/Create-Invoice.txt:431 and 1064. Real length varies with items/tax categories; ~500 B assumption is low, plan ~850-900 B.
- Rebuild: the byte layout is on the TaxCore help page "Create Verification URL", which is not saved locally and was not reachable (JS menu, hash unknown). Visible from the sample: the `vl` value is base64 (URL-encoded) and contains the same material as encryptedInternalData + signature (both ~344-512 base64 chars each in the sample, Create-Invoice.txt:436-437). Only the PFR (secure element, encryption certificate) can create/verify it; encryptedInternalData is opaque to us. Rebuilding later from stored fields is therefore not documented; storing encryptedInternalData + signature + the other signed fields might allow it only if the layout is public (not confirmed).
- Obligation to store the URL: none found. Only duty: the PFR puts it in the audit package; TaxCore rejects a package without it (status 78) — Submit-Audit-Package.txt:72. Package is deleted from the E-SDC after status 4 — same file:66. PURS therefore holds the URL, journal and invoice data.
- Taxpayer/ESIR retention: ESIR electronic journal only "Обавезно за последњих 30 дана" (П16) — see esir-journal-retention.md. Law čl. 8 st. 5: after transfer to PURS no duty to keep data in the internal memory — zakon-...:83; obaveze-...:1089-1095, 1120-1135.
- ESIR manufacturer's backend: no rule in law, pravilnik, uredba, obaveze or guide for it (greps for "чува/архив" only hit EFD internal memory, L-PFR error reports (guide:1443-1459) and audit packages (guide:1547-1556)).
- The guide's QR rule applies per receipt at issue time (and e-receipts carry the URL as hyperlink, П12). Reprint/copy: КП copy has its own rules, see copy-receipt-kp.md.

## Retrieval without the URL (checked 2026-12-22T10:04Z)
- Public manual check exists: https://suf.purs.gov.rs/verify/ (no login, reCAPTCHA). Fields: ПФР број рачуна (invoice number requestedBy-signedBy-ordinal, max 40), Бројач рачуна (mask 99-9999999, i.e. counter/extension), Укупан износ рачуна, ПФР време (sdcDateTime, server time zone). PIB, items, URL are NOT needed — sources/web/suf-verify-form.txt (live page fetched).
- Who: anyone (buyer or any holder of the data). Law čl. 10 st. 1 and Pravilnik 31/21 čl. 2-3 name buyers; čl. 3 lists only QR and hyperlink as the official routes, the manual form is not named in the pravilnik — sources/web/pravilnik-provera-prijavljenih-racuna-31-21.txt.
- Result: valid / invalid / system unavailable; on valid, view of receipt data (čl. 5 st. 2 Zakona), copy download in electronic form (Pravilnik čl. 4). A third-party guide says the page also shows the "Journal" text (not tested by us).
- Window: "Провера ... је могућа 10 година након датума издавања" — Pravilnik 31/21 čl. 5. Repeatable (čl. 3 st. 3).
- So after deleting the URL, the receipt stays reachable for 10 years with data we keep: PFR invoice number, counter, total amount, sdcDateTime (exact, to the second, as in the journal). Keep these four exactly.
- Taxpayer portal (ePorezi / SUF taxpayer portal listing receipts) and any API for ESIR makers to fetch a receipt: not found in local docs; no endpoint in ENDPOINTS.md/taxcore-en does this. Not confirmed either way.

## Practice of other systems (not a rule)
- Third-party description of the manual form: https://www.fiscal-requirements.com/news/1893-checking-the-fiscal-receipts-in-serbia-if-no-qr-code-is-not-available

## Open
- Expiry of the verification link on the PURS side: the check system works 10 years (Pravilnik čl. 5); link-specific expiry not stated in any local document or digest. Ask PURS / test on sandbox (old receipt URL). Not in PURS-QUESTIONS.md.
- Exact `vl` byte layout (can it be rebuilt): fetch the "Create Verification URL" page of the TaxCore help (not saved).
- Accounting/tax retention (zakon o računovodstvu) is outside PURS documents; not checked.
- Manual form untested: does it need exact sdcDateTime seconds, does it return the full journal, amount format (decimal separator)? Test on sandbox/production with a real receipt. Taxpayer portal/API for retrieving receipts by number: not found.
