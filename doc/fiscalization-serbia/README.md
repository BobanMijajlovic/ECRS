# Serbia e-Fiscalization (ESIR / L-PFR) — Documentation Links

Collected 2026-11-28. Serbia's e-fiscalization runs on the **TaxCore** platform, operated by the Tax Administration (Poreska uprava, PURS).

- **How it all works (API, startup, receipt flow, Serbian rules):** [FLOW.md](FLOW.md)
- **All endpoints (ESIR→PFR, L-PFR→Tax Administration, public):** [ENDPOINTS.md](ENDPOINTS.md)
- **How our L-PFR works (install, receipts, audit, commands, offline, updates):** [LPFR.md](LPFR.md)
  - What the L-PFR keeps and where, as a diagram: [LPFR.md §8 Local data](LPFR.md#8-local-data)
- **Open questions for PURS, in one list:** [PURS-QUESTIONS.md](PURS-QUESTIONS.md)
- **Questions we answer ourselves on the SUF test card:** [SANDBOX-TESTS.md](SANDBOX-TESTS.md)
- **OpenAPI spec with request and response JSON for every endpoint (also the mock):** [fiscalization-api.openapi.yaml](fiscalization-api.openapi.yaml)

### Mock server

```bash
cd doc/fiscalization-serbia
npx @stoplight/prism-cli@5 mock -p 4010 fiscalization-api.openapi.yaml
# then:
curl localhost:4010/api/v3/status
curl -X POST localhost:4010/api/v3/pin -H 'Content-Type: application/json' -d '"1234"'
curl -X POST localhost:4010/api/v3/invoices -H 'Content-Type: application/json' -d @- <<< '{"invoiceType":"Normal","transactionType":"Sale","payment":[{"amount":130,"paymentType":"Cash"}],"items":[{"name":"Хлеб /ком","quantity":2,"unitPrice":65,"totalAmount":130,"labels":["Е"]}]}'
# pick a named example:  -H 'Prefer: example=lpfrReady'   |   force an error:  -H 'Prefer: code=400'
```

Prism validates requests against the spec. A missing required field returns 422 with details.
The `/api/v3/sdc/*` endpoints require the `TaxCoreAuthenticationToken` header; any value works in the mock.
- **Offline copies of the source docs (text extracts and PDF):** [sources/](sources/)

## Glossary

| Term | Meaning |
|------|---------|
| **ESIR** (ЕСИР) | Electronic system for issuing receipts: the POS / cash-register software |
| **L-PFR** (Л-ПФР) | Local fiscal receipt processor (E-SDC in TaxCore terms) |
| **V-PFR** (В-ПФР) | Virtual / online fiscal receipt processor (V-SDC in TaxCore terms) |
| **SUF** (СУФ) | Fiscalization management system: the central Tax Administration backend |
| **TAP** | Taxpayer Administration Portal |

---

## 1. Official: TaxCore developer docs (integration spec)

- **Sandbox help (best: has the full English developer docs):** https://tap.sandbox.suf.purs.gov.rs/Help/view
  - Switch the language to English. The developer pages are under Technical Documentation → EFD Vendors.
  - [POS to SDC Protocol](https://tap.sandbox.suf.purs.gov.rs/Help/view/10567463/POS-to-SDC-Protocol/en-US): [Create Invoice](https://tap.sandbox.suf.purs.gov.rs/Help/view/148373445/Create-Invoice/en-US), [Get Status](https://tap.sandbox.suf.purs.gov.rs/Help/view/148373445/Get-Status/en-US), [Verify PIN](https://tap.sandbox.suf.purs.gov.rs/Help/view/148373445/Verify-PIN/en-US), [Attention](https://tap.sandbox.suf.purs.gov.rs/Help/view/148373445/Attention/en-US), [Status and Error Codes](https://tap.sandbox.suf.purs.gov.rs/Help/view/148373445/Status-and-Error-Codes/en-US)
  - [Environments and endpoints](https://tap.sandbox.suf.purs.gov.rs/Help/view/1432535267/Identification-of-Environments-and-Important-Endpoints/en-US), [Developing a POS](https://tap.sandbox.suf.purs.gov.rs/Help/view/131140990/Developing-a-POS/en-US)
  - Serbian field rules (sr-Cyrl): [Референтни број](https://tap.sandbox.suf.purs.gov.rs/Help/view/387096995/Референтни-број/sr-Cyrl-RS), [ИД купца](https://tap.sandbox.suf.purs.gov.rs/Help/view/387096995/ИД-купца/sr-Cyrl-RS), [ЕСИР број](https://tap.sandbox.suf.purs.gov.rs/Help/view/387096995/ЕСИР-број/sr-Cyrl-RS)
  - Developer registration: https://tap.sandbox.suf.purs.gov.rs/Home/Login
- **Production help viewer:** https://tap.suf.purs.gov.rs/Help/view
- **V-SDC sandbox Swagger:** https://vsdc.sandbox.suf.purs.gov.rs/Swagger
- **API endpoints:**
  - V-SDC, sandbox: `https://vsdc.sandbox.suf.purs.gov.rs`
  - V-SDC, production: `https://vsdc.suf.purs.gov.rs`
  - TaxCore API configuration: `https://api.sandbox.suf.purs.gov.rs/api/v3/configuration` and `https://api.suf.purs.gov.rs/api/v3/configuration`
  - PKI: `http://pki.suf.purs.gov.rs`

Tip: the help pages load their content with JavaScript. To read the raw HTML of a page, use `https://tap.sandbox.suf.purs.gov.rs/Help/Home/GetContent?hash=<id>&file=<Page-Name>`.

## 2. Official: Tax Administration technical guides

- **Technical guide page (latest versions, SR + EN):** https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic.html
  - Individual document pages: [ESIR/L-PFR review instructions](https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic/7343/tehnicko-uputstvo-za-administrativni-i-tehnicki-pregled-funkcionalnosti-esir-a-ili-l-pfr-a-.html), [manual testing of ESIR products](https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic/8023/tehnicko-uputstvo-za-rucno-testiranje-esir-proizvoda.html), [manual testing of L-PFR products](https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic/8025/tehnicko-uputstvo-za-rucno-testiranje-l-pfr-proizvoda.html), [technical guide for EFD elements](https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic/7161/tehnicki-vodic-sa-uslovima-i-karakteristikama-elemenata-elektronskog-fiskalnog-uredjaja-radi-odobravanja-za-upotrebu-u-sistemu-e-fiskalizacije.html)
- ~~Технички водич (June 2021) PDF~~: the old link `purs.gov.rs/sw4i/.../Tehnicki%20vodic.pdf` now returns **404**. Use the page for the technical guide for EFD elements above.
- **Technical instructions for the administrative and technical review of ESIR / L-PFR functions:** the approval checklist
  - v1.15 (2023, mirror copy): https://www.pio.rs/sites/default/files/Penzionerske%20kartice/2023/%D0%A2%D0%B5%D1%85%D0%BD%D0%B8%D1%87%D0%BA%D0%BE%20%D1%83%D0%BF%D1%83%D1%82%D1%81%D1%82%D0%B2%D0%BE%20%D0%B7%D0%B0%20%D0%B0%D0%B4%D0%BC%D0%B8%D0%BD%D0%B8%D1%81%D1%82%D1%80%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D0%B8%20%D0%B8%20%D1%82%D0%B5%D1%85%D0%BD%D0%B8%D1%87%D0%BA%D0%B8%20%D0%BF%D1%80%D0%B5%D0%B3%D0%BB%D0%B5%D0%B4%20%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%BE%D0%BD%D0%B0%D0%BB%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20%D0%95%D0%A1%D0%98%D0%A0-%D0%B0%20%D0%B8%D0%BB%D0%B8%20%D0%9B-%D0%9F%D0%A4%D0%A0-%D0%B0.pdf
  - v1.16 announcement: https://www.fiscal-requirements.com/news/2729-the-latest-version-116-of-technical-guidelines-for-administrative-and-technical-overview-of-functionalities-of-esir-or-l-pfr-is-published-in-serbia
  - v1.17 announcement: https://www.fiscal-requirements.com/news/3170-another-version-of-technical-guidelines-for-esir-and-lpfr-117-is-published-in-serbia
  - Download the current version from the purs.gov.rs page above.
- **Manual testing manuals for L-PFR and ESIR products:** https://www.fiscal-requirements.com/news/998-the-tax-authorities-in-serbia-have-published-a-new-set-of-documents-regarding-new-fiscalization
- **Taxpayer fiscalization obligations guide (January 2025):** https://purs.gov.rs/upload/media/2025/3/7/759121/Obaveze_obveznika_fiskalizacije_jan.pdf
- **Older ESIR guide by Poreska uprava (2022 mirror):** https://www.neobilten.com/wp-content/uploads/2022/01/ESIR-Poreska-uprava-RS.pdf

## 3. Law

- Law on Fiscalization (Закон о фискализацији), in effect since 2022-01-01.
  Amendments: Sl. glasnik RS 153/2020, 96/2021, 138/2022, **80/2026 (31 Aug 2026)**. Check whether the technical guides changed after this amendment.
  - Law text (mfin.gov.rs, not verified that this is the fiscalization law): https://www.mfin.gov.rs//upload/media/VUPJM6_6a9fd67398887.docx
  - Consolidated text (153/20, 96/21, 138/22), offline: [sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt](sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt). Read 2026-12-05.
  - Amendment 80/2026 changes penalties (a QR code not generated through e-fiscalization), not receipts or refunds. The bill: [sources/predlog-izmene-zakona-2026.pdf](sources/predlog-izmene-zakona-2026.pdf).
- **Uredba 32/21** (register of approved elements, types of devices, approval, automatic suspension, alternative internet access): original text offline at [sources/uredba-32-21-registar-vrste-efu-obustava.txt](sources/uredba-32-21-registar-vrste-efu-obustava.txt). Amended 117/21, 51/22, 141/22, 85/23, 99/24, 110/25; the amendments weren't read.
- **PURS guide *Обавезе обвезника фискализације*** (January 2025): https://purs.gov.rs/upload/media/2025/3/7/759121/Obaveze_obveznika_fiskalizacije_jan.pdf, offline [PDF](sources/obaveze-obveznika-fiskalizacije-2025-01.pdf) and [text](sources/obaveze-obveznika-fiskalizacije-2025-01.txt). Lists the whole legal framework on its last pages.
- Not read yet: Pravilnik on storing data in the internal memory (31/21, 99/21), on business premises (31/21, 93/21), on the security element (31/21, 96/21), on checking receipts (31/21, 99/21), on delivering receipt data (31/21, 99/21), and the Uredba on activities exempt from fiscalization (32/21 … 99/24).
- **Pravilnik o vrstama fiskalnih računa, tipovima transakcija, načinima plaćanja, pozivanju na broj drugog dokumenta…** (Sl. glasnik RS 31/21; amended 99/21, 10/22, 49/22, 50/22, 57/22). Defines receipt types, refund vs cancellation (čl. 3) and when a reference is required (čl. 11). Original text: https://www.mfin.gov.rs//upload/media/p5gc3u_60ec28f3959a8.pdf, offline copy [sources/pravilnik-vrste-fiskalnih-racuna-31-21.pdf](sources/pravilnik-vrste-fiskalnih-racuna-31-21.pdf). The amendments weren't read in full.

## 4. Supporting material (third-party)

- **VSDCRequestSubmitterV3.0:** sample app that signs and submits invoices to V-SDC; shows the certificate setup (root + issuing CA, POS PFX). Community-maintained.
  https://github.com/Data-Tech-International/VSDCRequestSubmitterV3.0
- **"Create Invoice" spec copy (Scribd, unofficial):** https://www.scribd.com/document/669898840/Create-Invoice
- **Fiscal-requirements: Serbia key documents (version tracker):** https://www.fiscal-requirements.com/countries/10-serbia
- **When a POS update needs new ESIR approval** (a build-number change alone does not):
  https://www.fiscal-requirements.com/news/6009-when-does-a-pos-software-update-require-new-esir-approval
- **Tech guidelines v1.15 update (VATupdate):** https://vatupdate.com/2023/07/21/tax-authority-updates-the-technical-guidelines-for-e-fiscalization-with-version-1-15
- **Receipt cancellation procedure update (2023):** https://www.vatupdate.com/2023/08/02/update-for-receipt-cancellation-procedure-in-case-of-a-specific-error-in-data-entry-in-serbian-fiscalization-2/

## ⚠️ Not ESIR: a different system

`efaktura.gov.rs` / SEF / eOtpremnica is **e-invoicing (B2B/B2G)**, not fiscalization. One link exists: the Law on Fiscalization čl. 10а (138/2022) passes every fiscal receipt that carries a buyer's PIB from SUF into SEF; the ESIR doesn't call SEF itself. Its API docs are separate:
- SEF API docs (2026-07-02): https://www.efaktura.gov.rs/extfile/sr/8682/API%20dokumentacija_02.07.2026.pdf
