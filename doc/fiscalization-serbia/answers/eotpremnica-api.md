# eOtpremnica (SEO) public API: receiving notes, sending receipts

- Questions: authentication and vendor access; receiving (list, download, webhook, limits); statuses and physical receipt -> prijemnica; DespatchAdvice line fields (prices?); link to SEF invoice; when a small shop sends; retention.
- Checked: 2026-12-24T21:15Z

Sources (in sources/web/): API = eotpremnica-api-dokumentacija-1.6.0.txt (PDF pages); APIQ = eotpremnica-api-najcesca-pitanja.txt; FAQ = eotpremnica-najcesca-pitanja.txt; Z = eotpremnica-zakon-precisceni-80-26.txt; P = eotpremnica-pravilnik-21-25-120-25.txt. System is at 1.8.0 (17.11.2026), API guide still 1.6.0 and calls itself a framework spec (p.39-40).

## Rules: access
- HTTP header `Api-key` on every operation; the key identifies the company (API p.41; APIQ 2.22: `CannotSendDocumentOnBehalfOfOtherCompany`).
- Company creates it: Podešavanja > API podešavanja > Admin modul > API ključevi; "Obnovi" invalidates the old one (APIQ 1.1; admin module manual https://www.eotpremnica.efaktura.gov.rs/tekst/6115/uputstvo-za-administratorski-modul.php). A company user may create API credentials (P čl. 7 st. 1 tač. 1).
- Demo `https://api.demoeotpremnica.mfin.gov.rs`, portal demoeotpremnica.mfin.gov.rs; production `api.eotpremnica.mfin.gov.rs` (API p.42; APIQ 1.1; FAQ). Registration is by legal representative through eID (FAQ 1.0).
- No vendor/intermediary delegation in the documents: "informacioni posrednik" in the law is only the Central one (Z čl. 9). "Operater prevoza" moves goods on another's order, not a software role (Z čl. 2 tač. 6).

## Rules: receiving (all paths under /public)
- `POST /documents/requests` (multipart `RequestId` unique + `File` UBL): the one submit point for otpremnica, prijemnica and actions; asynchronous (API p.41-42).
- `GET /documents/requests/changes?date=&page=&requestId=`: DocumentRequest.Pending/Succeeded/Failed with businessMessages (API p.42-44).
- `GET /documents/customers/changes?date=&page=`: one day per call, 1000 per page, page from 0 (API p.60, 85). Events: DespatchAdviceCreated, Cancelled, Transshipment, VehicleChange, DeliveryConfirmed, ReceiptAdviceCreated/Accepted/Rejected/Cancelled, DespatchAdviceFulfilled/Seized (API p.62).
- `GET /documents/customers/despatch-advices/{id}` (status), `/xml/download`, `/signature/download`, `/pdf/download`, `/qr/download`; same set for `receipt-advices/{id}`; `application-response/{id}/xml/download` (API p.59-68, 96-97). The downloaded XML is the UBL wrapped with status data (API p.40, 56).
- `GET /companies`, `/companies/status?VatIdentifier=&Jbkjs=` (API p.45, 94-96). Validator `POST /xml-validator/validate-document` (API p.87).
- Webhook exists: `POST /webhook-notifications/subscribe`, valid for one day (subscriptionKey, validFromUtc/validToUtc), needs a webhook URL set for the company; header `X-eOtp-Type`; payload carries SubscriptionKey (API p.79, 85-86; 409 `WebhookNotConfigured` since 1.8.0). Guide p.85 says "from next day", its sample shows the same day.
- No rate limit is documented.

## Rules: statuses and flow
- Recipient's despatch statuses: Received, Cancelled, Delivered, Fulfilled, Seized; its receipt advice: Sent, Accepted, Rejected, Cancelled (API p.38).
- 1) Physical receipt = ApplicationResponse code 6, at latest 3 working days (Z čl. 7 st. 5); without it the note expires 30 days after movement starts (čl. 7 st. 6). 2) Prijemnica within 8 days: accept or reject, fully or partly (čl. 8 st. 1); private recipient silent = rejected (st. 3). 3) Sender accepts a partial one within 30 days, otherwise it is rejected (st. 4).
- Prijemnica before physical receipt is refused (APIQ 2.1). Cancel of a prijemnica = send a new one (API p.59).
- Prijemnica header: own number (unique per PIB), type Int/Ext, issue date (today), despatch number and issue date, actual receipt date/time (API p.19 on; APIQ 2.11).
- Prijemnica line: ReceivedQuantity, RejectedQuantity (returned with the same vehicle), unit code, despatch line reference, note, item name; accepted = received - rejected (API p.28-29).

## Rules: DespatchAdvice lines
- Line number (1..n sequential), DeliveredQuantity + unitCode (H87 kom, KGM, GRM, LTR, MTR, MTK, MTQ, TNE, XKI set, KT, PR ...), Item/Name, SellersItemIdentification (mandatory), Description, StandardItemIdentification = GTIN (optional, digits, <= 14), purchase order line reference (API p.16-18; APIQ 2.16, 2.20). The guide spells the tag `StandardtemIdentification` in the model and `StandardItemIdentification` in the error list.
- No buyer's item code element; no batch or expiry element (only free AdditionalItemProperty name/value) (API p.16-18).
- Excise goods: AdditionalItemProperty AKCIZE.KATEGORIJA (DUVAN, KAFA, ALKOHOL, NAFTA, NIKOTIN) plus packaging/weight/volume; tobacco also brand code (API p.17-18).
- NO price, amount or VAT anywhere in the model (API p.6-19; minimum content P čl. 12: code, name, quantity, unit). Purchase price comes from the invoice (SEF) or is typed.

## Rules: link to SEF invoice
- The DespatchAdvice references contract, purchase order, framework agreement, originator, attachments; no invoice field (API p.6-9, 18-19).
- Linking is done on the SEF side, optional; one e-faktura can link one or more notes; a note can be drafted from an e-faktura (FAQ, "Да ли ће од еОтпремнице моћи да се направи еФактура"). SEF API/XML field for it not read.

## Rules: when a shop sends
- Not for retail sale under fiscalization (Z čl. 3 st. 2 tač. 2), incl. delivery to a company's address (FAQ); not to persons outside the system (tač. 6).
- Movement that is not a supply (own shops/warehouses): internal note (P čl. 11a), also when sender = recipient (P čl. 12 last st.).
- Buyer collecting excise goods at the wholesaler's premises sends an internal note itself (FAQ).
- Return to supplier: flag GoodsReturn = 1 (API p.8). None needed for goods returned by the same vehicle right away, if listed in the prijemnica (Z čl. 3 st. 2 tač. 5а).
- Exempt: small quantity bought in a retail shop as representation (tač. 5в, 80/2026).
- Dates: excise goods already (1.1.2026); other private-to-private 1.10.2027 (Z čl. 16).
- Transport (P čl. 13): own / carrier / recipient's transport need company data + vehicle plate; personal pickup / delivery need name + ID card number. Own transport uses the carrier status for driver functions (FAQ); carrier not in the system gets a signed print, attached in the system (Z čl. 7 st. 3). QR is made by the system (čl. 7 st. 4; API p.96).

## Rules: retention
- Note sent by a private-sector sender is kept in the system 10 years from the end of the year sent; same rules apply to prijemnica; printing keeps validity (Z čl. 11; P čl. 27, 30). Paper and signed prints: sender keeps 10 years.

## Practice of other systems (not a rule)
- Teron stores the company's own eOtpremnica API key, syncs incoming notes, confirms receipt, accepts/rejects - https://api.teron.rs/

## Open
- Whether a vendor may hold many companies' keys / act as their processor (terms for API users not found); demo access for a vendor without its own registered company.
- Rate limits; webhook authenticity beyond SubscriptionKey.
- Whether the recipient has its own archive duty for received notes (accounting/archive law not read).
- Not PURS subjects; not in PURS-QUESTIONS (Ministry of Finance).
