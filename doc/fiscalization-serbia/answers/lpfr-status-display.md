# L-PFR status/error display: own screen or via ESIR

- Questions: Must the L-PFR have its own UI/indicator for status, card, PIN, errors, audit? Is headless allowed? Is PIN entered on the L-PFR or via ESIR? Does ESIR approval need a status display? Is L-PFR Monitor (ADR-0015) mandatory?
- Checked: 2026-12-17T16:50Z (guide v1.17 re-read; builds on esir-lpfr-status-polling.md)

## Rules
- Item 5 (L-PFR questionnaire) "Опције приказивање података на Л-ПФР": "Л-ПФР мора да приказује статус уређаја, информације везане за рад паметне картице и процесе које извршава". Options: П1 LED on the device, П2 screen/display on the device, П3 "Путем нотификација на апликацији", П4 other solution. Options are alternatives (the applicant ticks how); the duty to display is the "мора" — guide v1.17 :1273-1279 (p. 30).
- Item 10 П14 "Л-ПФР преко свог корисничког интерфејса приказује тренутни оперативни статус – да ли је функционалан или није" — Обавезно — :1372-1375.
- Item 16 П9 "Л-ПФР мора да приказује грешке на начин прописан у техничком водичу, нпр. грешка 1300" — Обавезно — :1587-1589 (p. 34).
- Item 14 П4 "Л-ПФР приказује обавештења када се локално ишчитавање започне и када се заврши" — Обавезно — :1523 (p. 34).
- Item 12 (error log): П1 keeps reports of all errors, П2 chronological with local time, П3 easy export (USB/SD) in readable format, П5 must not touch the signed-invoice memory — all Обавезно; П4 covers at least the last 30 days — Опционо — :1443-1465 (p. 33).
- Item 9 visual marking: hardware L-PFR needs a visible label (manufacturer, serial, SW/HW version); software L-PFR needs "лако приступачну информацију" of manufacturer, serial, SW version — :1309-1318.
- "User interface" is not defined as a screen: item 5 explicitly allows a notification in an application (П3) and "other" (П4). So an app/tray/web UI satisfies it; a LED alone is also listed.
- Headless: the guide has no sentence allowing or forbidding it. A L-PFR with no display of its own at all (only /status JSON) does not fit item 5 "мора да приказује" and item 10 П14 "свој кориснички интерфејс". Whether a display done by the ESIR counts as the L-PFR's interface is NOT settled (see Open).
- PIN location: the guide says only that the L-PFR gets the PIN (item 15/18: PIN sent to SE with each invoice, kept only in RAM, entered again after restart — :1574, :1625-1628). It does not say where the operator types it; the protocol has /pin from the POS (taxcore-en/Verify-PIN.txt), so entering via ESIR is allowed by the protocol. Nothing requires entry on the L-PFR.
- ESIR side: no questionnaire item (ESIR items 1-16) requires the ESIR to display PFR status or gsc/mssc codes. The only ESIR duties are not to issue a receipt without PFR data and not to alter PFR data (item 9 P1-P3, :761-770).
- Mandatory vs optional: all items above are Обавезно except item 12 П4 (Опционо). Item 5 is a descriptive question with options; its "мора" is stated in the question text.

## Practice of other systems (not a rule)
- No public manual found of certified L-PFRs (Teron, Galeb, Int Raster, Sparkom) showing how they display status; the TaxCore LPFR reference implementation is known to ship with a small status app (not verified in documents here). Nothing saved.

## Open
- Whether the ESIR mirroring /status (gsc/mssc/isPinRequired) in its UI satisfies item 5 / 10 П14 / 16 П9 for a headless L-PFR: not in documents. Not yet in PURS-QUESTIONS: candidate (ask PURS: "L-PFR as a service without own UI, status shown by connected ESIR from /status — acceptable for approval?").
- Where the PIN may be typed: protocol allows /pin from the POS; guide silent on L-PFR-side entry.
