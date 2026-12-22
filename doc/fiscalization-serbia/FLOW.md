# Serbian e-fiscalization: how ESIR ↔ PFR works

Pieced together on 2026-11-28 from these sources:
- the TaxCore developer docs (English) on the Serbian sandbox: https://tap.sandbox.suf.purs.gov.rs/Help/view
- the PURS help pages (Serbian)
- *Техничко упутство за административни и технички преглед функционалности ЕСИР-а или Л-ПФР-а v1.15* (03.07.2023)

The extracted text of every source is in [sources/](sources/).

> ⚠️ v1.15 is not the latest version; 1.16 and 1.17 exist. The Law on Fiscalization was also amended in Sl. glasnik 80/2026. Check the current guide on purs.gov.rs before relying on the Serbia-specific rules in §7–§9.

---

## 1. Components and name mapping

Serbian documents use Serbian names. The TaxCore API docs use the generic TaxCore names.

| Serbian | TaxCore (API docs) | What it is |
|---|---|---|
| **ЕСИР** (ESIR) | **POS** / invoicing system | The cash register / POS / ERP app the cashier uses. **This is what we build.** |
| **Л-ПФР** (L-PFR) | **E-SDC** | Local fiscal processor: a device or local service on the LAN. Works offline. |
| **В-ПФР** (V-PFR) | **V-SDC** | Virtual fiscal processor run by the Tax Administration (cloud, needs internet) |
| **БЕ** – безбедносни елемент | Secure Element (SE) | Taxpayer certificate on a **smart card** (PIN) or a **.pfx file** (PAC) |
| **СУФ** (SUF) | TaxCore | Tax Administration backend that receives all fiscal data |
| **ЕФУ** | EFD | A whole fiscal device: ESIR + PFR + secure element |
| **ЈИД** | UID | 8-character ID of a secure element |
| **ПФР број рачуна** | SDC Invoice Number | `requestedBy-signedBy-counter`, e.g. `7AF4D923-E3B30A31-234` |
| **ПФР време** | sdcDateTime | Official date and time of the receipt |
| **Ишчитавање** | Audit | Moving the fiscal data from L-PFR to SUF |

**Key rule:** the ESIR never calculates the official tax and never signs anything. It sends the items to the PFR. The PFR calculates the taxes, signs the receipt with the secure element and returns everything that has to be printed. The ESIR then prints or delivers it **without changing any fiscal data**.

```
 Cashier ──► ESIR (POS) ──HTTP/JSON──► L-PFR (E-SDC) + smart card ──(audit, when online)──► SUF
                    │
                    └──HTTPS + client cert + PAC──► V-PFR (V-SDC, cloud) ──────────────► SUF
```

## 2. Two connection modes

| | **L-PFR (E-SDC)** | **V-PFR (V-SDC)** |
|---|---|---|
| Where | LAN, `http://<ip>:<port>` (e.g. `:8888`) | `https://vsdc.suf.purs.gov.rs` (prod) / `https://vsdc.sandbox.suf.purs.gov.rs` (sandbox) |
| Protocol | **HTTP** (required by the guide) | **HTTPS** (required) |
| Auth | None. The smart card sits in the L-PFR and is unlocked with a **PIN** via `/api/v3/pin` | **Client TLS certificate** (.pfx or smart card) on every request + `PAC: <code>` header |
| Offline | ✅ signs offline, sends the audit to SUF later | ❌ needs internet |
| SDC invoice no. | `UID-UID-n` (same UID twice) | `UID-VSDCUID-n` (different UIDs) |

**Serbia requirement:** an ESIR must support **L-PFR**. The only exception is an ESIR approved purely for internet or distance sales. V-PFR support is optional, and many ESIRs support both and use them alternately depending on whether internet is available.

The development **Dev E-SDC** is a web service per vendor, e.g. `http://devesdc.sandbox.suf.purs.gov.rs:8888/<guid>/api`. You get the URL from the Developer Portal after registering.

**Don't hardcode URLs.** The V-SDC URL can be read from the client certificate, and `environment-parameters` returns the endpoints.

## 3. POS → SDC API (protocol v3, which Serbia uses)

Base path for both SDC types: `{base}/api/v3/...`. v4 exists, but only in Eswatini.

| # | Method | Path | L-PFR | V-PFR | Purpose |
|---|---|---|---|---|---|
| 1 | GET | `/api/v3/attention` | ✅ | ✅ | Liveness check. **Call before every `pin` / `invoices` call** on an E-SDC. A 200 response means it is OK to proceed. |
| 2 | GET | `/api/v3/status` | ✅ | ✅ | `isPinRequired`, `auditRequired`, `gsc`/`mssc` status codes, `uid`, `supportedLanguages`, **`currentTaxRates`**, `allTaxRates`, `lastInvoiceNumber` |
| 3 | POST | `/api/v3/pin` | ✅ | — | Body: the 4-digit PIN as a JSON string, e.g. `"1234"`. Returns a code string: `"0100"` means OK. |
| 4 | GET | `/api/v3/environment-parameters` | ✅ | ✅ | Environment name, endpoints (`vsdc`, `taxCoreApi`, verification `root`), NTP server, languages |
| 5 | POST | `/api/v3/invoices` | ✅ | ✅ | **Create (fiscalize) an invoice** |
| 6 | GET | `/api/v3/invoices/{requestId}` | ✅ | ✅ | Get the last signed invoice by RequestId, for recovery after a timeout. Returns `null` if it was not found. |

Headers: `Accept: application/json`, `Content-Type: application/json`, plus for V-PFR `PAC: <pac>`.
On `invoices`, also send:
- `RequestId: <unique, max 32 chars>`. A GUID without dashes is recommended. It must be unique across all POS terminals sharing one E-SDC.
- `Accept-Language: sr-Cyrl-RS;en-US`. This sets the language and date format of the journal. A 406 response means no listed language is supported.

Optional TaxCore.API for the POS: `https://api.suf.purs.gov.rs/api/v3/configuration` (sandbox: `api.sandbox.suf.purs.gov.rs`). It returns environment configuration and tax rates, and needs no certificate.

## 4. ESIR startup sequence

```
1. Load config: PFR type (L-PFR IP:port | V-PFR URL + certificate + PAC)
2. GET  /attention                    → 200? else show "PFR not available"
3. GET  /status
     ├─ gsc contains "1300"           → "Smart card not inserted"
     ├─ isPinRequired / gsc "1500"    → ask cashier for PIN → POST /pin "1234"
     │       "0100" ok | "2100" wrong PIN | "2110" card locked (permanent) | "1300" no card
     ├─ gsc "1400" / auditRequired    → warn: 75% of SE limit reached, audit needed
     ├─ "2210"                        → SE locked until audit (local/remote) completes
     └─ cache currentTaxRates (labels → rate, category) + supportedLanguages + uid
3b. (optional) GET /environment-parameters → verification URL root, NTP server, etc.
```

The L-PFR keeps the PIN in RAM until the card is removed or the device restarts. Re-send the PIN only when you get `1500`.

## 5. Issuing a receipt (main flow)

```
Cashier adds items (name, qty, unit price, tax label, optional GTIN), selects payment(s)
   │
   ▼
ESIR builds InvoiceRequest + new RequestId
   │
   ├─(L-PFR) GET /attention
   ▼
POST /api/v3/invoices ──► PFR: validates → calculates taxes from current rates → SE signs
   │                       → builds journal + verification URL (+ QR) → stores audit package
   │                       → (online) sends audit to SUF
   ▼
200 InvoiceResult ──► ESIR prints/delivers the receipt, stores invoiceNumber/sdcDateTime/counter
   │
   ├─ timeout / no response → GET /invoices/{RequestId}
   │        found → use it (don't re-send!)    null → safe to re-send the same request
   ├─ 400 → { message, modelState:[{property:"items[0].labels[0]", errors:["2310"]}] }
   └─ 1500 → PIN again;  1300 → insert card;  2210 → audit needed
```

### InvoiceRequest (v3)

```jsonc
{
  "dateAndTimeOfIssue": "2026-04-07T16:30:55",   // optional; ESIR time (mandatory on АП when the payment date ≠ ПФР date)
  "cashier": "Јован",                            // optional; max 50
  "buyerId": "10:123456789",                     // optional, MANDATORY on refunds; codebook prefix, max 20
  "buyerCostCenterId": "30:099999999",           // optional; needs buyerId; codebook prefix, max 50
  "invoiceType": "Normal",                       // 0 Normal | 1 Proforma | 2 Copy | 3 Training | 4 Advance
  "transactionType": "Sale",                     // 0 Sale | 1 Refund
  "payment": [ { "amount": 102.86, "paymentType": "Cash" } ], // ≥1; split payments allowed
  "invoiceNumber": "80/2.0.0",                   // Serbia: "ЕСИР број" = approval ID/software version, printed on every receipt
  "referentDocumentNumber": null,                // ПФР number of the referenced receipt (refund/copy/advance chain)
  "referentDocumentDT": null,                    // ПФР time of the referenced receipt (tax rates of that date are used)
  "options": { "omitQRCodeGen": "1", "omitTextualRepresentation": "0" },
  "items": [
    { "gtin": "3645645645", "name": "Хлеб /ком", "quantity": 2, "unitPrice": 10.66,
      "totalAmount": 21.32, "labels": ["Ђ"] }
  ]
}
```

Item rules:
- `name` is at most 2048 characters. **In Serbia the unit of measure is part of the name** (e.g. `Сок /Лит.`).
- `quantity` is at least 0.001 with up to 3 decimals.
- `unitPrice` and `totalAmount` are **gross** (tax included) and already discounted.
- `labels` has at least 1 entry and no duplicates.
- `gtin` is 8 to 14 characters.

The PFR accepts at least 250 items per invoice.

Payment types: `0 Other, 1 Cash, 2 Card, 3 Check, 4 WireTransfer, 5 Voucher, 6 MobileMoney` (in Serbian print: готовина, платна картица, чек, пренос на рачун, ваучер, инстант плаћање, друго). For cash with change, `payment.amount` is what stays in the till, not what the customer handed over.

### InvoiceResult (key fields)

| Field | Use |
|---|---|
| `invoiceNumber` | **ПФР број рачуна** (`requestedBy-signedBy-totalCounter`): store it, because refunds and copies reference it |
| `sdcDateTime` | **ПФР време**, the official receipt time: store it for `referentDocumentDT` |
| `invoiceCounter` | e.g. `46/50ПП` (per-type count / total count + type code) |
| `invoiceCounterExtension` | Type code (NS/ПП, NR/ПР, CS/КП …) |
| `verificationUrl` | Verification URL (`…/v/?vl=…`). Print it as a **QR code** (40–50 mm square) or as a link on electronic receipts |
| `verificationQRCode` | Base64 GIF of the QR, if the QR was not omitted |
| `journal` | Ready-made text receipt, in the language from `Accept-Language` |
| `taxItems[]` | `{label, categoryName, categoryType, rate, amount}`. Print these and **never calculate tax yourself** |
| `totalAmount` | Total to pay |
| `businessName`, `tin`, `locationName`, `address`, `district` | Receipt header (taken from the certificate) |
| `requestedBy` / `signedBy` | UIDs |
| `signature`, `encryptedInternalData`, `totalCounter`, `transactionTypeCounter`, `taxGroupRevision`, `mrc`, `messages` | Other fields; print `messages` if present |

You can print the `journal` as-is. If you build a custom layout (e.g. A4), you must map every field using the official "Mapping" page.

## 6. Invoice types × transaction types

| | Sale (Продаја) | Refund (Рефундација) | Fiscal? | Reference number |
|---|---|---|---|---|
| **Normal** (Промет) | ПП / NS | ПР / NR | ✅ affects tax | ПР: **required** (and buyerId required) |
| **Advance** (Аванс) | АП / AS | АР / AR | ✅ affects tax | Required when it chains to an earlier advance |
| **Copy** (Копија) | КП / CS | КР / CR | ❌ | **Required**: the original receipt |
| **Proforma** (Предрачун) | РП / PS | РР / PR | ❌ | Optional |
| **Training** (Обука) | ОП / TS | ОР / TR | ❌ | Optional |

Proforma references (PURS help "Референтни број"): ПП → РП optional, РП → РП/РР optional, РР → РП required, АП → РП not allowed (but Pravilnik čl. 11 t. 5 says to show it: PURS question 30). Our use: ADR-0032.

Copy, Proforma and Training receipts must print **`ОВО НИЈЕ ФИСКАЛНИ РАЧУН`** in a font at least twice the size of the rest of the text.

ESIR approval classes, from the v1.15 guide §7.2.3:
- **Vending machine:** ПП (ПР optional).
- **Basic:** Normal, Copy, Proforma and Training, each in Sale and Refund.
- **Advanced:** Basic plus Advance (АП/АР).
- **Own use:** whatever the business needs.

## 7. Serbia-specific scenarios (guide v1.15 §9)

**Refund (ПР), §9.6**
- `buyerId` is mandatory (e.g. `20:<ID card no.>`).
- Set `referentDocumentNumber` and `referentDocumentDT` to those of the original receipt.
- For a **cash** refund, immediately issue a **Copy Refund (КР)** that references the ПР and has a customer signature line. The cashier keeps it as proof.
- For a card or other non-cash refund, no КР is issued.
- Legal basis: Pravilnik o vrstama fiskalnih računa, čl. 3 (a refund is any full or partial repayment, and also the return **and exchange** of goods, for any reason; cancellation is only for correcting an error) and čl. 11 (a refund must reference the sale). Our flow: ADR-0025.

**Cancelling a receipt issued with an error, §9.3**
- Issue a ПР (or АР) with `buyerId = "10:<seller's OWN PIB>"`, referencing the wrong receipt and containing **all** of its items.
- Then issue the correct receipt.
- If a receipt should have had a buyer ID, it can only be cancelled and re-issued **immediately** after the sale.

**Advance payments, §9.1**
- Advance items use codebook names with quantity always 1 and the gross amount as the price:
  - `10: Аванс (Ђ)` = 20%
  - `11: Аванс (Е)` = 10%
  - `12: Аванс (Г)` = 0% exempt
  - `13: Аванс (А)` = not in the VAT system
- The cashier must be able to change the price of these items.
- Each new АП references the previous АП.
- Closing an advance:
  1. Issue an **АР** for the total of all advances, referencing the last АП. It is not given to the customer.
  2. Issue the final **ПП**, referencing the АР. It shows the advance as already paid and the remainder to pay.
  3. In the "advert" field below the end line, print the number and date of the last АП. This is mandatory here.
- If the money arrived by **wire before** the АП was issued, issue the АП the next business day with `dateAndTimeOfIssue` = payment date. It is printed as "ЕСИР време".
- For advances received before e-fiscalization, use the reference `XXXXXXXX-XXXXXXXX-<doc no>`.

**Corporate cards, §9.4**
- Each sale: `buyerId = 10:<buyer PIB>`, `buyerCostCenterId = 50:<card no>`, payment **Voucher**.
- Monthly: one summary **ПР** with `buyerCostCenterId = 60:ddmmyyyy_ddmmyyyy`, referencing the last receipt of the period.

**Single-purpose voucher, §9.5**
- Sell it as a ПП with the item `20/21/22/23: Једнонаменски ваучер (Ђ/Е/Г/А)`.
- No fiscal receipt is issued when the voucher is redeemed.

**Supply without payment, §9.7**
- Prefix the item name with `00:` and use payment **Other** (other non-cash payment).
- The advert area must say that it is a supply without payment.

**Payment restriction mode, from the guide's checklist**
- The ESIR must have a setting that disables Card, Check and Instant payments; those are then entered as Cash.
- One installation works in only one of the two modes.

**Reference to a receipt from the old fiscal-cash-register system:** `XXXXXXXX-<fiscal module ID ИБФМ>-<receipt no>`.

### Buyer ID codebook (`buyerId`)

| Code | Meaning |
|---|---|
| `10:` | PIB of a domestic legal entity |
| `11:` | JMBG of a sole trader |
| `12:` | `PIB:JBKJS`, for a public-funds user |
| `13:` | Pensioner card number |
| `20:` | Domestic ID card |
| `21:` | Refugee ID card |
| `22:` | EBS (foreign national with registered residence) |
| `23:` | Domestic passport |
| `30:` | Foreign passport |
| `31:` | Diplomatic ID |
| `32`–`35:` | ID card from MKD / MNE / ALB / BIH |
| `36:` | EU / CH / NO / IS ID card |
| `40:` | Foreign TIN |

### Optional buyer field codebook (`buyerCostCenterId`)

| Code | Meaning |
|---|---|
| `20:` | СНПДВ |
| `21:` | ЛНПДВ |
| `30:` | ППО-ПДВ |
| `31:` | ЗППО-ПДВ |
| `32:` | МППО-ПДВ |
| `33:` | ИППО-ПДВ |
| `50:` | Corporate card |
| `60:` | Period for the corporate-card refund |

The cashier field also has a code: `10:` = the seller's JBKJS (public-funds user).

### Tax labels

**Always take the tax labels from `/status` (`currentTaxRates`) and never hardcode them.** From the guide's codebook, the Serbian VAT labels are:

| Label | Rate |
|---|---|
| **Ђ** | 20% (general) |
| **Е** | 10% (special) |
| **Г** | 0% (exempt) |
| **А** | 0% (non-VAT payers) |

The rates used in the sandbox may differ. Labels are Cyrillic characters.

## 8. Printed receipt layout (Serbia, guide §7.4.2 part 16)

```
========== ФИСКАЛНИ РАЧУН ==========          ← mandatory start line
ПИБ / Обвезник / Место продаје / Адреса / Град  ← from the PFR response, never edited
Касир: …
ИД купца: 10:…            (if present)
Опционо поље купца: …     (if present)
ЕСИР број: 80/2.0.0       (always)
ЕСИР време: …             (АП with an earlier payment date; otherwise optional)
Реф. број: … / Реф. време: …   (refund/copy/advance chain)
---------- ПРОМЕТ - ПРОДАЈА ----------        ← invoice type and transaction type
Артикли: Назив (label) / Цена / Кол. / Укупно (GTIN optional)
За уплату, payments by type, Повраћај (change)
Tax table: Ознака / Назив / Стопа / Порез, Порез укупно
[ОВО НИЈЕ ФИСКАЛНИ РАЧУН – copy/proforma/training]
ПФР време / ПФР бр. рачуна / Бројач рачуна
QR code (40–50 mm)
======== КРАЈ ФИСКАЛНОГ РАЧУНА =========       ← mandatory end line; anything below is not fiscal
(advert field: mandatory for the Advanced class and for advance closing)
```

Paper sizes:
- roll up to 57 mm
- roll 57–80 mm
- A4

Every printer must be able to print the QR code. Delivery can be on paper and/or electronic (email, SMS or chat, with the verification URL as a hyperlink).

## 9. ESIR approval checklist highlights (v1.15 §7.4.2)

**Mandatory:**
- ESIR and PFR authenticate each other on startup.
- Never issue a receipt without the PFR's data.
- Never change or omit any fiscal data or header line from the PFR.
- **Wi-Fi** connection to the PFR.
- HTTP to L-PFR and HTTPS to V-PFR.
- All payment types are supported, plus the payment-restriction mode.
- Issue the receipt electronically **and** print it.
- **GTIN** support.
- A reference number is required for refunds and copies, and must be supported for a sale that follows an advance or proforma.
- **Electronic journal**: a searchable list of issued receipts for the **last 30 days**.
- The user can add and configure products.
- Quantity is required on every item.
- Price change (mandatory for the Advanced class).
- Rounding to 2 decimals, half-up.
- Choose items by name or by **GTIN scan**.
- **Import and export** of the product list.
- Tax rates come only from the PFR (or SUF), are shown on request and never come from anywhere else.
- Support for adding new tax labels in future.
- A hardware ESIR needs a label with manufacturer, serial number, software and hardware version. A software ESIR must show manufacturer, serial number and software version.
- Peripherals (scanner, scale) must not disturb the PFR.

**Optional:**
- Removing items before the receipt is issued.
- Item discounts.
- Split payments.
- Importing a transaction from a file.

## 10. What the L-PFR does (only if we also build one)

1. Validates the request.
2. Calculates taxes using the current rates, rounding half-up to 4 decimals.
3. The SE signs the receipt, using the PIN (ISO 7816-4 APDU).
4. Builds the journal and verification URL, and optionally the QR.
5. Encrypts the audit package (AES-256) and **stores it before replying** to the ESIR.
6. Replies to the ESIR.
7. Sends audit packages to SUF when online. This is "internet audit": it uses a token from the SE certificate and starts a proof of audit no more often than every 5 minutes.

When offline, the L-PFR does a "local audit" to a USB drive or SD card, in `\<UID>\Audit\` with `ARP.bin` and `{UID}-{UID}-{n}.json`.

The L-PFR also:
- Deletes audit packages **only after a proof of audit (ДИ)**.
- Signals that an audit is needed at **75%** of the SE limit (`1400` / `auditRequired`).
- Syncs its clock via NTP at least every 48 hours, with drift under 3 minutes per year.
- Keeps an error log.
- Holds the PIN only in RAM.

Its protocol to SUF:
- `/api/v3/sdc/token`
- `/sdc/commands`
- `/sdc/status`
- `/sdc/audit`

## 11. Status and error codes

| Code | Meaning | ESIR action |
|---|---|---|
| 0000 | All OK | – |
| 0100 | PIN OK | – |
| 0210 / 0220 | Internet available / unavailable (L-PFR) | Show the status |
| 1100 | Storage 90% full | Warn: run an audit |
| 1300 | Smart card not present | Ask for the card |
| 1400 | Audit required (75% of SE limit) | Warn |
| 1500 | PIN required | Ask for the PIN → `/pin` |
| 1999 | Undefined warning | Show the message |
| 2100 | Wrong PIN | Retry |
| 2110 | Card locked (too many PIN tries) | **Permanent**: the card goes back to the Tax Administration |
| 2210 | SE locked (limit reached, audit needed) | Block sales until the audit is done |
| 2220 | SE communication failed | Retry |
| 2230 | SE protocol mismatch | Retry |
| 2310 | Invalid tax labels | Fix the items and refresh the rates |
| 2400 | PFR not configured | Configure the PFR |
| 2800–2808 | Field validation (required, too long/short, out of range, invalid value, invalid format, list too short/long) | Fix the request |
| 2809 | SE certificate expired | **Permanent** |

## 12. Getting approved (outline)

1. Register on the **sandbox** at https://tap.sandbox.suf.purs.gov.rs. Confirm the email, wait for PURS approval, then receive the developer certificates by email. You can request test smart cards or .pfx certificates.
2. Develop against Dev E-SDC and the sandbox V-SDC (Swagger: https://vsdc.sandbox.suf.purs.gov.rs/Swagger).
3. Create an application on the Developer Portal and fill in the **ESIR self-assessment questionnaire** (§9 above). Attach the documentation in Serbian: product description, user manual, install and configuration manuals. Also upload **sample receipts with scannable QR codes** for each required type.
4. Technical review by the PURS technical team; fix what they ask for. Then the **administrative review**, and a decision within **15 days**.
5. You receive an **ИБ** (approval ID). It forms part of the "ЕСИР број" on every receipt.
6. Any new version that changes how the receipt looks needs a new approval. A build-number-only change does not.

## 13. Open points to verify

- The latest guide (1.16, 1.17, and anything after the 80/2026 law amendment). In particular, check for changes to cancellation, advances and the buyer-ID codebook.
- The exact current sandbox and production tax labels and rates. Get them from `/status` in the sandbox.
- Whether Serbia now accepts the `documentFunction` cancellation method. The TaxCore docs mention it, but Serbia's guide uses the buyerId = own PIB method.
- The Swagger file at https://vsdc.sandbox.suf.purs.gov.rs/Swagger. Use it to generate typed models.
- The daily transaction report ("Transaction report") required since TaxCore v3. Its content is defined in the jurisdiction guide.
