# V-PFR: PAC (ПАК) and PFX password

- Questions: What is the PAC for V-PFR, format, who issues it, delivered with the .pfx?, tied to one certificate?, secret?, same as the .pfx password?, can ESIR read it from the file?
- Checked: 2026-12-16T19:24Z (extends vpfr-items-storage-setup.md)

## Rules
- Serbian name: ПАК (PAC). "ПАК је идентификациони код који порески обвезник/касир треба да обезбеди да би потврдио своје овлашћење приликом издавања фискалног рачуна путем В-ПФР сервиса (помоћу PFX дигиталног сертификата)." The abbreviation is not expanded in the docs — sources/web/taxcore-help-pak-sertifikata.txt
- Format: "увек алфанумерички код од 6 знакова (великим словима)" — same file.
- The .pfx password (лозинка PFX сертификата) is a different thing: used only to install/open the certificate; "увек алфанумерички код од 8 знакова (великим словима)" — sources/web/taxcore-help-lozinka-pfx.txt. PAC is sent per request in HTTP header PAC (taxcore-en/Create-Invoice.txt:37).
- Who issues: the taxpayer chooses both (or takes auto-generated random ones) when requesting an additional certificate in the ESF (Електронски сервиси за фискализацију): "изабрати своју лозинку (8 алфанумеричких знакова) и ПАК (6 алфанумеричких знакова)", must be typed in capitals — sources/web/taxcore-help-dodatni-bezbednosni-elementi.txt.
- Delivery: approved certificate comes in 24-48 h to the tax mailbox / e-mail as PDF containing ЈИД, лозинка сертификата (for installing), ПАК (for issuing receipts) and a one-time download link — same file. So the PDF notice carries the password and PAC; the certificate file (zip with .nochain.p12 etc.) comes by the link, valid 7 days, "Преузми сертификате" works once; "Копирај линк" is single use and is meant to be pasted once into the ESIR application — sources/web/taxcore-help-preuzimanje-sertifikata.txt.
- Tied to: one certificate each (requested per ESIR/L-PFR using V-PFR; "захтевати додатне безбедносне елементе за сваки ... ЕСИР који ради са В-ПФР-ом") — extra file. PAC can be changed in ESF (business premises details -> Промени ПАК), new PAC active within an hour — download file.
- Can ESIR read PAC from the file? No: the PAC is not stored in the certificate; nothing in the docs says so, and it is delivered only in the notice. The user/serviser must type it. The TaxCore text: "the cashier needs to provide a valid ... PAC (for .pfx certificates)" — taxcore-en/Typical-Process-Flow.txt:10.
- Secret? Docs do not label it; it is the credential that authorizes issuing receipts with the certificate, so treat as secret (our inference).
- Storage permitted? Still no rule (see vpfr-items-storage-setup.md).

## Practice of other systems (not a rule)
- Minimax ESIR help: connection to V-PFR with the certificate file — https://rs-minimax.knowledgeowl.com/help/pdfexport/id/620a1243e9727eb2437b23e8

## Open
- Whether ESIR may store PAC/password: not in docs (PURS-QUESTIONS to add).
- Whether PAC must be re-entered per cashier ("касир") or once per device: docs say "taxpayer/cashier"; no rule.
