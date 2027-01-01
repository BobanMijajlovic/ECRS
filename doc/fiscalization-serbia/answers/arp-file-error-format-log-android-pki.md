# ARP file, L-PFR error format, error log (PURS 42-44); PKI applet on Android

- Questions: PURS 42: name, folder and content encoding of the ARP file of a local audit; where packages, `.commands`, `.results` go; what the portal uploads.
- Questions: PURS 43: L-PFR status/error answers on /api/v3: text/plain or JSON? What does Verify PIN return?
- Questions: PURS 44: is a format prescribed for the L-PFR error log and its USB export?
- Questions: how is the PKI applet read on Android without PKCS#11 (practice)?
- Checked: 2026-12-29T09:12Z

Sources: G = `../sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt`; M = `../sources/web/purs-help-lpfr-manual-testing.txt`; `tc:` = `../sources/web/taxcore-<Page>.txt`; TP = `../sources/web/purs-help-sr-lokalno-iscitavanje-obveznik.txt`; ESF = `../sources/web/purs-help-sr-esf-lokalno-iscitavanje.txt`.

## Rules

### 42 local audit (name and encoding NOT settled)
- `{JID}\Audit\ARP.bin` + packages `{JID}-{JID}-{n}.json` in `Audit` - G 14 П2-П3, p.33-34
- `.commands` in the `{JID}` folder - G 13 П6, 14 П5
- `{UID}.arp` + packages in the `{UID}` folder, no `Audit` - tc:E-SDC-Stores-Audit-Files; M:119-121 (approval test "Провера формата извезених датотека", M:110-117: otherwise the portal will not recognize them)
- `{UID}.commands`, `{UID}.results` in the root - tc:File-Based-Communication; M:147-148 and M:170 put commands and results in the `{JID}` folder
- File content = result of Start/Begin Audit APDU (260 bytes) - G 14 П3; M:121. Encoding of the file: not stated. Base64 is said only for the JSON audit-proof request (`auditRequestPayload`, `sum`, `limit`) - tc:Submit-Audit-Request-Payload---ARP, to which tc:E-SDC-Stores refers for the file content. No sample file.
- Taxpayer upload (Електронски сервиси, Локално ишчитавање > Отпреми рачуне): "Пакети за ишчитавање морају имати .json екстензију", compressed files not recognized; ARP upload is not mentioned. Then Преузми команде, Отпреми статус команди - ESF, TP
- PURS officer portal (admin): "Изаберите одговарајућу фасциклу и отпремите све датотеке за ишчитавање", which includes `.arp` (M:101, M:132)

### 43 error format (NOT settled for /invoices)
- "Сви кодови о статусу и грешкама се враћају ЕСИР-у као обичан текст (Content-Type : text/plain; charset=utf-8), Сви ЕСИР-и развијани на Развојном ЛПФР-у очекују .json (Content-Type : application/json)" - M:348-351
- Verify PIN: request and response "plain text (still application/json HTTP header must be provided)"; response is the code string, example `"0100"` with quotes - taxcore-en/Verify-PIN.txt
- Validation errors: `{message, modelState[{property, errors[]}]}` - taxcore-en/Error-Messages-Format.txt
- `/status`, `/pin`: request header `Accept: application/json`; status is JSON with `gsc`, `mssc` - taxcore-en/Get-Status.txt
- HTTP statuses in the approval tests, M:406-484: no card: environment-parameters 1300 [400], status gsc 1300 [200], pin 1300 [200], invoices and invoices/{id} 1300 [400]; wrong PIN 2100 [423]; correct PIN 0100 [200]
- Digest mismatch: `fiscalization-api.openapi.yaml` gives every `/api/v3/pin` code under HTTP 200; M:476 says wrong PIN is 423.

### 44 error log (answered: no file schema)
- L-PFR keeps error reports "као што је описано у техничком водичу"; chronological, local date, hour, minute; export easy (USB, SD), readable; 30 days optional; separate from receipt memory - G 12 П1-П5, p.32-33
- The description is tc:E-SDC-Logging: log every failed invoice request, APDU error, TaxCore error, internal error, initialization/PIN/command, fiscalization, audit (local and remote) and time sync error; "available for easy export (download, USB flash drive...) and presented in a human-readable format"
- No file name, record schema or export format is prescribed (Logging page, guide). Notifications and Malfunctions pages say nothing about the log.

## Practice of other systems (not a rule)
- Harmony-LPFR: `{JID}\{JID}.arp` = Start Audit result "uz zbir i limit iznosa" (encoding not given), `.commands` from the folder or root; log = daily plain text `lpfr-YYYY-MM-DD.log`, copied by hand to USB - https://harmonypos.io/sr/products/lpfr/uputstvo
- DTI Secure-Element-Reader (MIT, C#, TaxCore's maker's GitHub): reads the PKI certificate and verifies the PIN with raw APDUs, no PKCS#11: SELECT `A000000397425446590009` (older `...0201`), VERIFY `00 20 00 80`, GET DATA `00 CB A0 10` (no PIN in its flow), value = 4-byte header + zlib DER - https://github.com/Data-Tech-International/Secure-Element-Reader (`Services/ApduCommandService.cs`, `CardReaderService.cs`). Its TLS client auth uses the Windows certificate store, so it does not show signing.
- Same repo, issue 39 (open, 2026-12-09): Android reader over NFC `IsoDep`, "APDU flow already confirmed with these cards" - https://github.com/Data-Tech-International/Secure-Element-Reader/issues/39 . Whether Serbian cards are contactless is not stated.
- OpenSC GIDS driver (LGPL): signing = MANAGE SECURITY ENVIRONMENT `00 22 41 B6` + PERFORM SECURITY OPERATION; RSA with PKCS#1 v1.5 padding only - https://github.com/OpenSC/OpenSC/blob/master/src/libopensc/card-gids.c
- Card-side GIDS applet and the public spec - https://github.com/vletoux/GidsApplet
- How Teron, Galeb and other certified Android L-PFRs read the card: not published (nothing found).

## Open
- PURS 42: which name/folder the portal checks, and the ARP encoding.
- PURS 43: content type of `/invoices` errors and status codes. Can be tried on the Development L-PFR (URL only via the Developer Portal; not reachable here).
- PURS 44: can be closed; only our own format choice is left.
- Android (our reading, not from a document): a driver limited to PKCS#1 v1.5 cannot produce RSA-PSS, so TLS to `sdc/token` may have to be TLS 1.2. Verify on the test card: signing, key size, TLS version.
