# Serbian e-fiscalization: all endpoints (protocol v3)

Source: the TaxCore developer docs on https://tap.sandbox.suf.purs.gov.rs/Help/view (English), read on 2026-11-28.
The extracted pages are in [sources/taxcore-en/](sources/taxcore-en/). v4 exists, but only in Eswatini, so Serbia uses **v3**.

There are three groups:
- **A:** what **ESIR calls on the L-PFR / V-PFR**
- **B:** what the **L-PFR calls on the Tax Administration** (TaxCore.API / SUF)
- **C:** public TaxCore.API endpoints that both ESIR and L-PFR can use without auth

## Base URLs (Serbia)

| Service | Sandbox | Production |
|---|---|---|
| TaxCore.API (SUF) | `https://api.sandbox.suf.purs.gov.rs` | `https://api.suf.purs.gov.rs` |
| V-PFR (V-SDC) | `https://vsdc.sandbox.suf.purs.gov.rs` ([Swagger](https://vsdc.sandbox.suf.purs.gov.rs/Swagger)) | `https://vsdc.suf.purs.gov.rs` |
| Dev L-PFR (Dev E-SDC) | `http://devesdc.sandbox.suf.purs.gov.rs:8888/<your-guid>/api` (get the URL from the Developer Portal) | — |
| L-PFR (real device) | — | `http://<lpfr-ip>:<port>` (e.g. `:8888`) |
| PKI | — | `http://pki.suf.purs.gov.rs` |
| Portal (TAP) | `https://tap.sandbox.suf.purs.gov.rs` | `https://tap.suf.purs.gov.rs` |

Don't hardcode these. The TaxCore.API URL is stored in the secure-element certificate under OID `1.3.6.1.4.1.49952.X.Y.5` (on a smart card, use the Export Certificate APDU). The V-SDC URL can also be read from the certificate, and `environment-parameters` or `configuration` return all the endpoints.

---

## A. ESIR → L-PFR / V-PFR (POS-to-SDC protocol)

| Method | Path | L-PFR | V-PFR | Body → Response |
|---|---|---|---|---|
| GET | `/api/v3/attention` | ✅ | ✅ | – → HTTP 200 (liveness check; call before `pin` / `invoices`) |
| GET | `/api/v3/status` | ✅ | ✅ | – → `isPinRequired`, `auditRequired`, `sdcDateTime`, `lastInvoiceNumber`, `gsc[]`, `mssc[]`, `uid`, `supportedLanguages`, `taxCoreApi`, `currentTaxRates`, `allTaxRates`, device info |
| POST | `/api/v3/pin` | ✅ | ❌ | `"1234"` (4 digits) → `"0100"` OK (HTTP 200), `"2100"` wrong PIN (HTTP 423), `"2110"` card locked, `"1300"` no card (HTTP 200), … |
| GET | `/api/v3/environment-parameters` | ✅ | ✅ | – → `organizationName`, `serverTimeZone`, `endpoints{taxpayerAdminPortal, taxCoreApi, vsdc, root}`, `environmentName`, `ntpServer`, `supportedLanguages` |
| POST | `/api/v3/invoices` | ✅ | ✅ | `InvoiceRequest` → `InvoiceResult` (see [FLOW.md §5](FLOW.md)) |
| GET | `/api/v3/invoices/{requestId}` | ✅ | ✅ | – → the same `InvoiceResult`, or `null` (recovery after a timeout) |

Headers:
- `Accept: application/json`; on POST also `Content-Type: application/json`.
- `invoices`: `RequestId` (≤ 32 chars, unique) and `Accept-Language` (e.g. `sr-Cyrl-RS;en-US`).
- **V-PFR only:** a client TLS certificate (.pfx or smart card) on every request, plus the header `PAC: <pac>`.

**L-PFR:** no authentication (plain HTTP on the LAN).

---

## B. L-PFR → Tax Administration (TaxCore.API, SDC-to-TaxCore protocol)

Only needed if **we build the L-PFR**. An ESIR never calls these.

| Method | Path | Body → Response | When |
|---|---|---|---|
| GET | `/api/v3/sdc/token` | – → `{ "token": "…", "expiresAt": "…Z" }` | At startup and periodically. **This is the only call that uses client-certificate TLS** (the certificate comes from the smart card's PKI applet, unlocked with the same PIN). The token is valid for 8 h. |
| PUT | `/api/v3/sdc/status` | `true` / `false` (online / going offline) → `Command[]` | Every **1–5 min** while online. Commands are returned only if the body is `true`. |
| GET | `/api/v3/sdc/commands` | – → `Command[]` | Explicitly pulls the initialization commands (tax rates, verification URL, NTP, configuration). |
| PUT | `/api/v3/sdc/commands/{commandId}` | `true` / `false` (executed OK?) → 200 | After executing each command. |
| POST | `/api/v3/sdc/audit` | `{ "key", "iv", "payload" }` (encrypted audit package, one per invoice) → `{ "status", "commands": [] }` | Sends each signed invoice when internet is available (remote audit). |
| POST | `/api/v3/sdc/audit-proof` | `{ "auditRequestPayload": "<base64 260B from Start Audit APDU>", "sum": n, "limit": n }` → 200 | Starts a proof of audit, **no more often than every 5 min** (Serbian guide). The proof comes back later as command type 5. |

Headers on every call except `token`: `TaxCoreAuthenticationToken: <token>`, `Accept: application/json`, `Content-Type: application/json`.

### `sdc/audit` response `status`

| Status | Meaning | What to do |
|---|---|---|
| **4** | Invoice is verified | **Delete** the package from local storage |
| **1** | Invoice cannot be stored (server error) | **Resubmit** this package. This is the only status that should be resubmitted. |
| any other | Error | **Neither delete nor resubmit** the package |

The error statuses are:

| Status | Meaning |
|---|---|
| 0 | Invalid package (can't be decrypted) |
| 2 | Bad signature |
| 3 | Internal data encrypted wrongly |
| 5 | Tax rate group missing or obsolete |
| 6 | Certificate was revoked |
| 8 | Certificate was not officially issued |
| 24 | Bad MRC format |
| 67 | SDC time out of the allowed range |
| 68 | Reference time out of the allowed range |
| 69 | Unknown tax label |
| 70 | Bad CategoryOrderId |
| 71 | No payment information |
| 72 | Wrong TIN, signedBy or requestedBy |
| 73 | SDC time is in the future |
| 74 | Reference time is in the future |
| 75 | SDC time is too far in the past |
| 76 | Reference time is too far in the past |
| 78 | No verification URL |

### Commands (SUF → L-PFR)

`Command { commandId (GUID), type, payload (JSON string), uid }`. Commands arrive from `sdc/status`, `sdc/commands`, `sdc/audit`, or a local-audit file. Execute them in order, then confirm each one via `PUT sdc/commands/{id}`.

| type | Command | Payload |
|---|---|---|
| 0 | SetTaxRates | Array of all tax-rate groups ever defined (`validFrom`, `groupId`, `taxCategories[]`). Store future groups and apply them at `validFrom`; on the same date, the higher `groupId` wins. |
| 1 | SetTimeServerUrl | NTP host, e.g. `0.europe.pool.ntp.org` |
| 2 | SetVerificationUrl | Base verification URL, e.g. `https://…/v/?vl=` |
| 4 | TaxCorePublicKey | *(deprecated: use `GET /api/v3/encryption-certificate`)* |
| 5 | ForwardProofOfAudit | Base64 proof → pass it to the SE with the End Audit APDU |
| 7 | SetTaxCoreConfiguration | Same JSON as `/api/v3/configuration` |
| 8 | ForwardSecureElementDirective | Base64 → pass it to the SE applet |

### Offline equivalent (local audit via USB / SD)

When the L-PFR has no internet, the same data goes through files:
- `\<UID>\Audit\ARP.bin`
- `\<UID>\Audit\{UID}-{UID}-{n}.json` (the audit packages)
- `\<UID>\<UID>.commands` (commands placed on the drive via TAP)

The taxpayer carries the drive to the TAP portal.

---

## C. Public TaxCore.API endpoints (no authentication)

Usable by ESIR and L-PFR. The base is `https://api.suf.purs.gov.rs` (sandbox: `https://api.sandbox.suf.purs.gov.rs`).

| Method | Path | Returns |
|---|---|---|
| GET | `/api/v3/configuration` | Environment configuration (same shape as `environment-parameters`) |
| GET | `/api/v3/tax-rates` | Defined tax-rate groups for the environment |
| GET | `/api/v3/environments` | List of environments (`name`, `url`, `description`) |
| GET | `/api/v3/encryption-certificate` | Base64 X.509 public key, used by the L-PFR to encrypt audit packages |
| GET | `/api/v3/additional-fields` | Extra invoice fields defined for the jurisdiction |

The docs recommend that ESIRs get this data from the PFR (`/status`, `/environment-parameters`). They should call TaxCore.API directly only when that is optional or useful.

---

## Not covered here

- **E-SDC ↔ secure element:** APDU commands (Sign Invoice, PIN Verify, Start/End Audit, Amount Status, Export Certificate, …). Collected in [answers/esdc-signing-audit-formats.md](answers/esdc-signing-audit-formats.md); the pages are in `sources/web/taxcore-*.txt`.
- **Invoice verification (public):** the verification URL from the receipt (`…/v/?vl=…`), which also has a JSON response mode. See the pages *Verify invoice via verification URL with JSON response* and *Invoice Verification Endpoints* on the help.
