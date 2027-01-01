# E-SDC: card APDU, audit package, verification URL, journal (audit L-10)

- Questions: What do the public TaxCore E-SDC pages prescribe for the applet APDU commands, PKI applet, audit package and local audit files, verification URL/QR and journal?
- Questions: Can the `assumption` formats in LPFR.md §4-§6 be replaced before sandbox access?
- Checked: 2026-12-29T08:51Z
- Pages: help of tap.sandbox.suf.purs.gov.rs (public, no login, English), saved as `../sources/web/taxcore-<Page-Name>.txt` (`tc:` below). Images (formulas, diagrams) are not saved.

## Rules

### APDU (tc:General-Commands, tc:Fiscalization, tc:Audit; T=1, big-endian, ISO 7816-4)
Amounts in APDU are integers x 10000 (tc:Amounts). CRC variant (applet >= 3.2.5): P1P2 = 0102, 4 bytes CRC-32/ISO-HDLC appended to data/response (tc:Secure-Element-Applet-API).

| Command | CLA INS P1P2 | Data in | Response |
|---|---|---|---|
| Select SE applet | 00 A4 0400 | AID A000000748464A492D546178436F7265 | 9000 |
| Select PKI applet | 00 A4 0400 | AID A000000397425446590201 (< 3.1.1) / ...0009 (>= 3.1.1) | 9000 |
| Get version | 88 08 0000 | - | 3 x uint32 |
| Export certificate | 88 04 0400 | - | DER X.509 |
| Verify PIN | 88 11 0000 | 4 bytes, ASCII (31..) from 3.2.2; binary digits older (3.2.9+ both) | 9000 / 6302 |
| PIN tries left | 88 16 0400 | - | 1 byte (05..00) |
| CertParams (>= 3.2.8) | 88 33 0000 | - | UID 8, NotBefore 8, NotAfter 8 (Unix ms) |
| Sign invoice | 88 13 0400 | below (extended Lc) | below |
| Last signed invoice (>= 3.1.1) | 88 15 0400 | - | same as Sign |
| Amount status | 88 14 0400 | - | sum(sale+refund) 7, limit 7 |
| Export TaxCore public key | 88 07 0400 | - | modulus 256 + exponent 3 |
| Export audit data | 88 12 0400 | - | 565/821 bytes |
| Start audit | 88 21 0400 | - | ARP 260 bytes |
| End audit | 88 20 0400 | 256 bytes (proof from TaxCore) | 9000 |
| Forward SE directive | 88 40 0400 | 512 bytes | 9000 |

- Sign input: time 8 (Unix ms UTC) | seller TIN 20 (ASCII, left-padded 00) | buyer ID 20 (same; zeros if none) | invoiceType 1 (0-4) | transactionType 1 (0 sale, 1 refund) | amount 7 | N 1 (0-12) | N x [category orderId 1, category tax amount 7].
- Sign output: time 8 | TIN 20 | buyer 20 | type 1 | txn 1 | amount 7 | type counter 4 | total counter 4 | encrypted internal data 256 or 512 | signature 256 (577/833 bytes).
- SW (tc:Secure-Element-Specific-APDU-Error-Codes): 6301 PIN needed (1500); 6302/6303 wrong PIN (2100); 6304 too many categories; 6305 amount limit (2210); 6306 no active audit; 6307 signing disabled (2210); 6308 time outside certificate validity; 6310 PIN tries exceeded (2110); 63FF counter exhausted; 6700 proof not 256 bytes; 6A80 proof doesn't match last Start Audit, or unknown category (2310); 6F00 not a proof.
- Page inconsistencies: PIN tries and CertParams tables say CLA 00, their examples use 88; Export key table prints SW 0x0900, example 9000.

### PKI applet (tc:Authentication, tc:Required-Drivers)
- GIDS standard, read through PKCS#11 (Windows built-in driver; Linux OpenSC). PIN (same as SE) needed. Certificate is the TLS client certificate for `GET /api/v3/sdc/token`; token valid 8 h (tc:Request-Authentication-Token). No APDUs listed; Android not covered.
- TaxCore URL, TIN by certificate OIDs; UID = subject SERIALNUMBER; O business, OU shop, STREET, L, S (tc:Mapping-Digital-Certificate-Subject-Parameters-to-Invoice-Fields, tc:Extracting-*).

### Audit package (tc:Creating-an-Audit-Package, tc:Format-of-the-Audit-Package, tc:Format-of-Audit-Data)
- Plaintext JSON `{ "request": InvoiceRequest, "result": InvoiceResult }`; `mrc`, journal, signature, encryptedInternalData are inside `result`. QR code is not stored. Journal is included even if omitted to the POS.
- AES-256-CBC, PKCS7, random 32-byte key and 16-byte IV per package.
- Key and IV each RSA PKCS#1 v1.5 encrypted with the key from the card's Export TaxCore Public Key (not `/api/v3/encryption-certificate`).
- `{ "key": b64, "iv": b64, "payload": b64 }`; file `{UID}-{UID}-{n}.json`.
- Status (tc:Submit-Audit-Package): 0,1,2,3,4,5,6,8,24,67-76,78; only 1 is resent.
- Audit-proof: `{ auditRequestPayload: b64(ARP), sum, limit }` to `/api/v3/sdc/audit-proof`.
- Serbia production issues a proof of audit after each valid request (tc:Proof-of-Audit---POA).

### Local audit files
- Guide v1.17 (wins), L-PFR items 13-14, p. 33-34: `\<JID>\Audit\ARP.bin` + packages `{JID}-{JID}-{n}.json`; commands in the JID folder, e.g. `D:\YJ37C9Z9\YJ37C9Z9.commands`.
- TaxCore differs: `\<UID>\{UID}.arp` and packages, `{UID}.commands` and `{UID}.results` in the root (tc:E-SDC-Stores-*, tc:E-SDC-Executes-*). `.results` = `[{commandId, success, dateAndTime}]` (tc:Commands).
- FAT, FAT32, NTFS; runs automatically on insert; commands before audit.

### Verification URL and QR (tc:Create-Verification-URL, tc:Create-a-QR-Code)
- Bytes: version 0x03 | requestedBy 8 ASCII | signedBy 8 | totalCounter i32 LE | typeCounter i32 LE | amount x 10000 u64 LE | time ms u64 BE | invoiceType 1 | txnType 1 | buyerId length 1 | buyerId 0-20 | encrypted internal data 256/512 | signature 256 | MD5 of all previous (16).
- Base64, then URL-encoded (percent-encoding, not base64url), appended to the URL from command SetVerificationUrl.
- Verified by decoding the page's own example URL: layout, endianness and MD5 match.
- QR: GIF, base64; ECC L, module size 4, no quiet zone, black/white, min 40x40 mm.

### Journal (tc:Create-a-Textual-Representation-of-an-Invoice, tc:Anatomy-of-a-Fiscal-Receipt)
- 40 characters per line; local time; amounts rounded half-up to 2 decimals in journal only; E-SDCs for Serbia require sr-Cyrl-RS (tc:Localization-of-textual-representation-of-the-invoice).
- The old `taxcore-en/Textual-Representation-of-Fiscal-Invoice.txt` is only an accreditation questionnaire. Serbian labels and layout: guide item 16, `purs-help-anatomija-fiskalnog-racuna.txt`.

### Effect on LPFR.md
- §4 step 5: key source is the card, not `/api/v3/encryption-certificate`.
- §5: TaxCore says delete on status 4, guide L-PFR П18/П21 and item 15 П4 require the proof of audit first: keep until proof (guide wins).
- §6: add `.results`; accept `.commands` in the JID folder (guide) and root (TaxCore).
- §4-§6 `assumption` on APDU, package, URL/QR can be replaced by these formats.

## Open
- Content of ARP.bin (raw 260 bytes vs base64/JSON with sum and limit): guide says "result of Begin Audit APDU", not the encoding. Raw bytes is an assumption.
- Internal data plaintext and card signature algorithm: not published (opaque to the E-SDC); se-sim keys and content are ours.
- PKI applet access on Android (GIDS over APDU): not in TaxCore docs (GIDS is a separate public specification).
- Applet version on PURS test cards: seen only with the card (request via developer portal, tc:Requesting additional certificates).
