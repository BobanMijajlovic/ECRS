# ESIR Napredni: optional questionnaire items, market features, rules outside the questionnaire

- Questions: (1) Which §7.4.2 items are optional and what is checked if declared? (2) What do selling ESIRs offer beyond the mandatory? (3) What is required or tested of an ESIR outside §7.4.2 / the manual-testing page?
- Checked: 2026-12-22T21:05Z (mandatory items: see esir-napredni-class-requirements.md)
- Paths: guide = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt; ME = sources/web/purs-help-esir-manual-testing.txt; tc = sources/taxcore-en/

## Rules

### 1. Optional items (§7.4.2)
- 10 П1 commands from the operator: optional; ME "Унос команде": random commands, ESIR reacts correctly to all — guide p.22; ME
- 10 П3 remove items before issue: optional; ME: add, remove some (keep at least one), issue, check the removed ones are gone — ME
- 10 П4 discount on an item: optional; ME: issue with a discounted item, "Визуелно потврдите да је попуст присутан на рачуну", PFR recorded the reduced price — ME
- 10 П8 split payment: optional; questionnaire: list sent, "исти тип или износ плаћања може да се појави више пута ... ако је неопходно" (guide p.24); ME "више начина плаћања": "Уверите се да је бар један начин плаћања поновљен на истом рачуну" — ME
- 10 П17 transaction data by file: optional; no ME test case found; no format prescribed — guide p.23
- 11 П3 change price: mandatory for class 3; 16 П14 advert field: mandatory for class 3 — guide p.23, p.27
- 16 П4 buyer optional field: used only if needed; 16 П6 reference number: optional outside КП, КР, refunds and ПП after АР (e.g. ПП after РП) — guide p.26
- Referentno vreme: always optional, only with a reference number — help Референтно-време (sources/purs-help-sr); ME "Издавање рачуна"
- 16 П5 ЕСИР време: mandatory only on АП with earlier payment date; help "ЕСИР време": "У свим осталим случајевима се може опционо исказати", ME: "мора бити искључено" for all other kinds. Sources disagree; print it only on АП
- 17: class 3 has no optional sample (П1-П15 all mandatory). v1.13 removed the plain ПР, КР, РР, ОР, АР samples — guide p.2 (l.96-110)
- Declarations without pass/fail choice: 3, 4, 6 П2-П4 (Wi-Fi mandatory), 7, 8, 13, 14, 15; 5 П2/П3 (V-PFR) optional, but if supported at least one sample must be signed by V-PFR — ME end
- 2 П3, П4 (install, configuration manual): optional only for non-transferable approval — guide p.20
- Manual-testing part 8 items are optional to declare — sources/web/purs-help-approval-pages.txt "pz"

### 3. Outside §7.4.2 (ME)
- Report "Извештај о евидентираном промету (пресек стања)": all Промет and Аванс, operator chooses period; "у зависности од захтева пореске јурисдикције"
- Quantity test with 3 decimals; rounding cases 5,1 / 10,267 / 20,143 / 0,123 x 9,90 / 0,123 x 9,95
- Unit of measure part of the item name
- Non-existent tax rate: no receipt, a message says the rate does not exist
- Electronic delivery for every supported receipt kind where printing is not an option; try every offered channel
- Authentication with PFR at every start (PIN or PAC); firewall not blocking
- No receipt with PFR link cut, card pulled, or pfx unavailable
- Electronic journal test is headed "(опционо)" in ME although 10 П16 is mandatory in the guide
- Sample-set conditions and rejection reasons: see esir-napredni-class-requirements.md

### 3. Outside §7.4.2 and ME (TaxCore protocol, v3)
- GET /attention before every Create Invoice and Send PIN — tc/Attention.txt
- RequestId optional, max 32, unique; after a lost answer GET /invoices/{requestId} before repeating — tc/Create-Invoice.txt, Get-Last-Signed-Invoice.txt
- /status isPinRequired or code 1500 -> ask PIN, POST /pin; auditRequired true at 75% of card limit; no ESIR reaction prescribed — tc/Get-Status.txt
- Show `messages` of the response: "shall be printed or displayed by POS" (response field, tc/Create-Invoice.txt)
- Accept-Language must hit supportedLanguages, else 406; V-PFR: client certificate + PAC header; E-SDC no client auth — tc/Create-Invoice.txt
- Limits: cashier 50, buyerId 20, buyerCostCenterId 50 (requires buyerId), invoiceNumber (ЕСИР број) 60, referentDocumentNumber 50, name 2048, gtin 8-14, quantity 3 decimals min 0.001, amounts 4 decimals, labels at least one and no duplicates; E-SDC supports at least 250 items (recommended 500) — tc/Create-Invoice.txt
- referentDocumentDT earlier than the response sdcDateTime, only with a reference number; without it current rates are used — tc/Create-Invoice.txt
- payment.amount: with change, "must be the actual amount that stays in the cash register (not the total amount that was given by the customer)" — tc/Create-Invoice.txt. The guide sample receipt prints "Уплаћено - готовина: 200,00 ... Повраћај: 50,10" (guide l.1100-1125). Conflict; test on sandbox what the journal prints
- URLs never hardcoded: from the certificate or configurable — tc/Get-Status.txt warning
- Label/rates only from PFR, buyer codebook: already in the other answers
- No TLS version, timeout or character-set rule found in tc/ or the guide

## Effect on our decisions
- ADR-0012 (discount note dropped 2026-12-22) vs ME 10 П4 "discount present on the receipt": declaring П4 risks failing
- ADR-0027 (one payment per type) vs ME 10 П8 "a type repeated on the same receipt": declaring П8 risks failing

## Practice of other systems (not a rule)
- Teron: e-mail, Android share, customer display, LPFR/VPFR, several open receipts, table/kitchen mode, reports by tax/cashier/payment/item/category (XLSX mail), stock and SEF e-invoices + e-dispatch (Plus), promotions, receipt and line discount, buyer default discount, cashier rights with temporary override, card terminal and IPS QR, scan PURS QR to find a receipt of another device, server backup, web portal with CSV/Excel export and API — https://doc.teron.rs/maloprodaja.html , https://www.teron.rs/teron-esir/
- Sparkom: line and receipt discount, block below cost, auto stock with out-of-stock block, calculations and nivelacije, margin reports, multi-store online, SEF e-invoice and e-dispatch, Shopify/WooCommerce/MerchantPro/Wolt, auto e-mail for web orders — https://sparkom.net/cenovnik , https://sparkom.net/softver-za-maloprodaju-efiskalizacija
- Galeb G-Winapp: several baskets, partial refund by lines and quantity, advance chain navigation, e-mail receipt and report, Excel item import/export, stock with minimum alert, A4 and PDF without print, logo in header/footer, several printers, LPFR/VPFR, backup, send logs — https://aktivacija.efiskalizovan.rs/files/G_Winapp_korisnicko_uputstvo.pdf
- ePOS: e-mail, SMS, web services delivery, own SMTP, stock (receipt, return, write-off, count), suppliers, partner discount, user types with rights, payment sub-names, tiles with pictures, cloud item management, remote monitoring — https://www.epos.rs/wp-content/uploads/2023/08/Uputstvo-za-koriscenje-kase-HCC-Z100-v2.3.pdf
- SellPos: automatic e-mail to buyer, import xls/xlsx/xml/json/csv, web-shop orders — https://www.selltico.com/files/Korisni%C4%8Dko_uputstvo_SellPos_ESIR.pdf
- PURS register of approved elements (no feature data) — sources/web/purs-registar-odobrenih-efu.txt
- Not checked (no usable public manual found): Int Raster, Allegra/Colibri, HCP, IFS, Moj eFiskal, BSS. No sales ranking found: "best selling" is not verifiable
- No public source found for Viber receipts or loyalty points

## Open
- Whether an ESIR discount must be printed and how (10 П4); whether 10 П8 declaration requires repeating a type
- Amount to send as cash payment when change is given
- Format of ЕСИР број before an ИБ is assigned (only IB/version after): not stated
