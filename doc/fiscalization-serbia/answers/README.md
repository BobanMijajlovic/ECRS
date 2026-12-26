# Answers to fiscalization questions

Answers the `fiscal-docs` agent has found, one file per topic, so the same question asked again
during the day doesn't go to the web again. An answer checked less than 72 hours ago is reused as
it is; an older one, or one the user asks to check again, is checked again and updated. Shape and rules: `.claude/skills/fiscal-docs/SKILL.md`.

Official web pages it used are saved as text in `../sources/web/`.

| Topic | File | Checked (UTC) |
|---|---|---|
| Cashier field (Касир) | cashier-field.md | 2026-12-12T15:57Z |
| Buyer data for client list (buyerId, cost center, corporate cards, B2B) | buyer-data-klijenti.md | 2026-12-12T20:55Z |
| Corporate cards: legal basis, monthly Promet-Refundacija, e-invoice | korporacijske-kartice.md | 2026-12-12T21:20Z |
| Refund/copy/advance reference across replaced card or other till | refund-after-card-replacement.md | 2026-12-12T22:07Z |
| Copy receipt КП/КР (fields, remarks, reprint, limit) | copy-receipt-kp.md | 2026-12-13T08:19Z |
| Payment types vs buyer ID; buyer bank accounts; account number on wire refund | payment-type-by-buyer.md | 2026-12-14T20:10Z |
| Buyer name on receipt (printed? API field? ESIR part) | buyer-name-on-receipt.md | 2026-12-13T10:55Z |
| Buyer ID type 12 PIB:JBKJS (both parts, vs 10, JBKJS change) | buyer-id-type-12-jbkjs.md | 2026-12-13T11:26Z |
| Predračun (reprint, cancel РР, РП -> АП -> ПП references) | proforma-rp.md | 2026-12-13T16:11Z |
| ПП po predračunu: payment type, РП not closed, ПП vs АП after transfer | proforma-payment-pp.md | 2026-12-13T16:25Z |
| Buyer ID across advance chain АП → АР → ПП (same? added later?) | advance-chain-buyer-id.md | 2026-12-13T22:10Z |
| АП receipt number format/length, advert field | ap-receipt-number-format.md | 2026-12-14T09:56Z |
| Own advance number (K1-15) vs PFR number; what ПП/АР reference | advance-own-number.md | 2026-12-14T10:05Z |
| Advance series end: partial delivery uses all advance, goods pending (open series? later pickup reference) | advance-series-end-partial-delivery.md | 2026-12-14T10:31Z |
| Buyer ID on ПП/АП made from a predračun (same as РП? changeable?) | proforma-buyer-on-pp-ap.md | 2026-12-14T12:54Z |
| Non-fiscal ESIR print (Kartica avansa): allowed? wording, QR/URL | nonfiscal-statement-kartica-avansa.md | 2026-12-14T15:14Z |
| Refund ПР vs poništavanje of ПП (whole/partial, buyerId, КР, limits) | refund-and-cancellation-pp.md | 2026-12-14T20:35Z |
| Refund (ПР/КР/АР): all requirements, checklist items, cases, open points | refund-full-requirements.md | 2026-12-14T18:45Z |
| Refund after VAT rate change: what ESIR sends (label/rate/amount), who computes, referentDocumentDT, vanished label | refund-after-rate-change.md | 2026-12-14T20:24Z |
| Wrong payment type on a ПП (cash vs card): cancellation, payment type of ПР, КР, totals | wrong-payment-type-correction.md | 2026-12-14T20:45Z |
| ESIR class Napredni: questionnaire 7.4.2 item by item, samples, PURS news after Feb 2025 (law 80/2026) | esir-napredni-class-requirements.md | 2026-12-22T20:40Z |
| Predračun РП/РР: what must/may/must not be printed (Važi do, uplata, poziv na broj, advert field) | proforma-print-content.md | 2026-12-15T07:05Z |
| ПП po predračunu cancelled/refunded: does РП change, can the next ПП reuse the РП reference | proforma-realization-cancel-refund.md | 2026-12-15T10:45Z |
| Advances АП/АР/ПП: checklist of all requirements (required / allowed / not in docs) | advances-checklist.md | 2026-12-15T14:05Z |
| buyerCostCenterId codes 10/11/40 (ZPPPDV, operator refakcija, jednonamenski vaučer) and 20-33 meaning | buyer-cost-center-codes-10-11-40.md | 2026-12-15T22:30Z |
| Smart card PIN: local L-PFR (RAM only) vs V-PFR (PIN/PAC) | card-pin-lpfr-vpfr.md | 2026-12-15T22:00Z |
| L-PFR vs V-PFR: who chooses, mandatory?, order, card vs pfx | pfr-mode-lpfr-vs-vpfr.md | 2026-12-16T17:58Z |
| Advance: lower quantity on final receipt after advance? АП article list binding? | advance-items-partial-delivery-edit.md | 2026-12-15T22:20Z |
| Approval before sale, duration, what to submit (ESIR/L-PFR) | approval-before-sale.md | 2026-12-16T09:18Z |
| Fiscal receipt and reports by e-mail (incl. later sending from journal vs copy, other vendors) | receipt-by-email.md | 2026-12-24T21:35Z |
| Test card to production on the same installation | test-to-production-same-install.md | 2026-12-16T09:18Z |
| V-PFR items (pfx+PAC), storage of cert/PAC, initial setup, switching, L-PFR first time | vpfr-items-storage-setup.md | 2026-12-16T18:45Z |
| V-PFR PAC (ПАК) vs .pfx password: format, issuing, delivery | vpfr-pac-and-pfx-password.md | 2026-12-16T19:24Z |
| Switching L-PFR/V-PFR: conditions, unsent receipts (5-day rule), parallel use | switching-lpfr-vpfr-conditions.md | 2026-12-17T13:13Z |
| Unsent L-PFR receipts after the 5-day deadline (fine, blocks, late audit) | unsent-receipts-after-5-days.md | 2026-12-17T13:40Z |
| Secure element (card) limit: 75% 1400 warning, 100% 2210 lock, proof of audit, vs 5 days, V-PFR | secure-element-limit-75-100.md | 2026-12-17T13:50Z |
| Card certificate expiry: validity (max 4 y), 30 days, where read, 2809, V-PFR pfx | card-expiry-date.md | 2026-12-17T14:00Z |
| PFR audit: all ESIR requirements toward L-PFR/V-PFR (R1-R35), prohibitions, failure operation, kind x type matrix, all status/error codes | pfr-requirements-audit.md | 2026-12-17T15:03Z |
| Training receipts Obuka ОП/ОР: PFR signing, print, QR, limit, duration, demo mode, penalty | training-obuka.md | 2026-12-17T15:35Z |
| ESIR <-> L-PFR status reading: polling (not prescribed), /attention, pulled card 1300/1500, PIN, ESIR error duty, universality | esir-lpfr-status-polling.md | 2026-12-17T16:27Z |
| L-PFR status/error display: own UI required? headless? PIN location? ESIR mirror? Monitor mandatory? | lpfr-status-display.md | 2026-12-17T16:50Z |
| L-PFR admin channel, ESIR pairing, update/licence, status display at other vendors (practice only) | lpfr-admin-channel-other-vendors.md | 2026-12-17T21:20Z |
| Licensing/sale of L-PFR and ESIR at other vendors (alone/bundle, price, binding, expiry, activation) | licensing-other-vendors.md | 2026-12-17T21:50Z |
| Teron licensing: form (serial number, Portal), products, expiry stop, distributor channel (practice only) | teron-licensing.md | 2026-12-17T21:46Z |
| ESIR electronic journal: retention period, per-item data (30 days, П16) | esir-journal-retention.md | 2026-12-21T20:28Z |
| Payment restriction regime "Samo gotovina" (П7 10, Pravilnik čl. 6 st. 2 as amended 57/22; one mode per installation; change?) | payment-restriction-cash-only-regime.md | 2026-12-21T22:45Z |
| Verification URL: content, length, rebuild, retention, expiry, check without URL (suf.purs.gov.rs/verify) | verification-url-retention.md | 2026-12-22T10:04Z |
| L-PFR approval item by item: questionnaire 7.4.3, documents, SDC Analyzer and manual tests, registration as approved element | lpfr-approval-requirements.md | 2026-12-22T20:40Z |
| Pravilnik on data delivery 31/21, 99/21 (deadlines, errors) and on internal memory | pravilnik-dostavljanje-podataka.md | 2026-12-22T20:40Z |
| Optional §7.4.2 items and what is checked, market ESIR features, rules outside the questionnaire | esir-optional-items-and-market-features.md | 2026-12-22T21:05Z |
| Paper out while printing a signed receipt: resume vs reprint vs copy, one piece of paper, ESC/POS paper end | paper-out-during-print.md | 2026-12-23T07:13Z |
| Signed receipt didn't print: reprint original vs copy (law, guide forbidden functions, TaxCore power-outage page, manual tests) | reprint-after-print-failure.md | 2026-12-23T21:21Z |
| ИБ and MRC product codes: when assigned, per version, sample requirements, signed config file instead of code | ib-mrc-codes-when-assigned.md | 2026-12-23T21:45Z |
| Optional buyer field: purpose, codes, receipt types, print (buyerCostCenterId) | optional-buyer-field.md | 2026-12-24T09:21Z |
| ESIR Napredni: complete numbered requirement list, items earlier answers missed, source conflicts, reference matrix | esir-napredni-complete-requirements.md | 2026-12-24T20:31Z |
| eOtpremnica/ePrijemnica (who, dates, deadlines, till vs goods receipt); no state "electronic kalkulacija" | eotpremnica-and-kalkulacija.md | 2026-12-24T20:29Z |
| eOtpremnica API: key per company, endpoints, webhook, statuses, UBL lines (no prices), sending, retention | eotpremnica-api.md | 2026-12-24T21:15Z |
| Line discount: where printed, 0.00 line/receipt, 100% discount vs 00:, declaring the function | line-discount-and-zero-price.md | 2026-12-24T21:50Z |
| Promet bez naknade: when it must be recorded (VAT law limits, gifts, own consumption), refund of a 00: receipt | free-supply-when-and-refund.md | 2026-12-25T21:44Z |
| Tax rate change: notice to user (none required), ESIR duties, how future rates arrive | tax-rate-change-notification.md | 2026-12-26T09:55Z |
| Wrong device clock (L-PFR / ESIR): limit, error code, time source, what guide and tests ask | device-clock-wrong.md | 2026-12-26T10:33Z |
| Discount on the whole receipt: allowed, negative line, spreading, tobacco, with item discounts, RSD amount, other ESIRs | receipt-discount.md | 2026-12-26T12:34Z |
