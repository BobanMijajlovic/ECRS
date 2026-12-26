# When PURS assigns the ИБ and the MRC product codes; may they live in configuration

- Questions: When and how does the supplier get the ESIR ИБ (in `ИБ/верзија`): at application or only with the approval decision?
- Questions: When are the L-PFR ProductCode / ProductVersionCode assigned, do they change per version, must sandbox audit packages carry real ones; same for the SDC Analyzer registration code.
- Questions: May ESIR/L-PFR read ИБ and the codes from a signed supplier file instead of source code?
- Checked: 2026-12-23T21:45Z

## Rules
- ИБ is shown when the approval application is started on the developer portal (kind, product name, software version entered): "Производ ће се појавити на листи пријава ... и добити јединствени ИБ број. Почетни статус пријаве ће бити Техничка припрема." Same text for ESIR and L-PFR, so before samples and technical review — sources/web/purs-help-application-start-and-registration-code.txt
- Formally the ИБ is generated on approval and delivered in the решење: Uredba 32/21 (sources/uredba-32-21-...txt:58-61); guide v1.17 §7 intro, §7.8.3 (PDF p. 37-38). §7.7.3 (p. 37): the report includes the "ИБ ознаку за тип производа, модела и верзије". Public registry lists it (Uredba čl. 11; §7.8.4)
- So samples already carry `ИБ/верзија`; a mismatch is a listed common error — sources/web/purs-help-esir-manual-testing.txt:116, :452; guide §7.4.2 (questionnaire "П5", PDF p. 27); purs-help-sr/ЕСИР-број.txt
- A change affecting function or receipt appearance needs a new application with a new hardware/software version — guide §7.9 (p. 38). Each application gets its own ИБ (help page above); registry example: TiMKasa 2.0.0.0 ИБ 9, version 3 ИБ 284 — sources/web/purs-registar-odobrenih-efu.txt
- L-PFR registration code = MRC: `ProductCode-VersionCode-DeviceSerial`; first two assigned by PURS "када добављач започне нови поступак добијања одобрења за нови Л-ПФР производ или нову верзију"; serial (max 32) is the manufacturer's, unique per device — help page "Регистрациони код" (saved file above)
- MRC is mandatory in the audit package sent to PURS, optional in the response to ESIR — same page; taxcore-en/Create-Invoice.txt:348
- SDC Analyzer: each new L-PFR application gets a new registration code for that version; it must be implemented on the L-PFR before testing, with the same software version and product name (else results are not shown) — sources/web/purs-help-sdc-analyzer.txt:9, :30
- Mismatch between sources: help page says ProductCode is 2 characters (example `04-0020-ASDJKA1$DJL2A`), TaxCore EN Create-Invoice.txt:350 says 4. Use what the portal issues; don't validate length as fixed
- `invoiceNumber` of the invoice request (where ESIR sends `ИБ/верзија`) is request data, optional at API level — taxcore-en/Create-Invoice.txt:99-101
- Control after approval: the model in use must be the approved one with the same fiscal functions — guide §7.10 (p. 38)
- No rule found requiring ИБ, version or codes to be compiled into the binary, or forbidding a signed configuration file (guide v1.17, uredba, help pages read). The rules fix only what is shown/sent

## Practice of other systems (not a rule)
- No public manual found that describes a user or installer entering the ИБ (Teron: https://ralink.rs/wp-content/uploads/2024/11/Teron-uputstvo-watermark.pdf as summarised by search; Kristina PC ESIR: http://kristinasoft.com/wp-content/uploads/2022/03/UPUTSTVO-PC-ESIR.pdf; nothing found for Galeb). Absence only, says nothing on how they store it

## Open
- Whether a signed file is acceptable to the Technical Team: not in the documents; could be added to PURS-QUESTIONS (no number yet)
- Whether sandbox accepts audit packages with made-up product codes before an application exists: not documented (error 24 is format only, taxcore-en/Submit-Audit-Package.txt:61)
- Whether a patch with no function/appearance change may keep ИБ with a new version string: §7.9 requires a new application only for changes of function or appearance; how the printed version then relates to the approved one is not stated
