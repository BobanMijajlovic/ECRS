# Paper runs out while printing a signed receipt

- Questions: may the ESIR finish the same print job on a new roll (from the printer buffer, from a known block, or the whole original again), or must it be a Копија through the PFR?
- Questions: must a receipt be one continuous piece of paper, with QR and all elements on it?
- Questions: how do ESC/POS printers behave at paper end?
- Checked: 2026-12-23T07:13Z

## Rules
- A buyer gets the receipt printed, and "у једном примерку" — Pravilnik 31/21 čl. 13 st. 1 and 3 (sources/web/pravilnik-31-21-preciscen-49-22-cl13.txt; sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:226-237)
- A printed receipt carries the QR code, 40x40 to 50x50 mm — Pravilnik čl. 10 st. 1-2; ESIR must issue electronically and print — Guide v1.17 sec. 7.4.2 П10 (guide ~854)
- A copy is a fiscal document, not a fiscal receipt ("КОПИЈА", "ОВО НИЈЕ ФИСКАЛНИ РАЧУН"), issued with the original or later — Pravilnik čl. 2 st. 4-5, 8; see copy-receipt-kp.md
- Power cut, comm failure or paper jam: "it is enough to have the reprint option, which can be manual or automatic", and "the copy needs to be processed by either E-SDC or V-SDC" — sources/taxcore-en/Issuing-Copy-Invoice-In-Case-of-Power-Outage-or-Printer-Spooler-Failure.txt. Paper end is not named.
- Not found in law, pravilnik, guide v1.17 or TaxCore help: any rule on resuming an interrupted print, repeating lines, reprinting a half-printed original, or one continuous piece of paper.

## Reading of the rules (inference, not stated anywhere)
- Resume from the printer buffer: one print of one original; nothing forbids it, nothing allows it; no rule on two pieces.
- Resend from a block with repeated lines: same, but the paper no longer matches the journal line for line; riskier.
- Print the whole original again after a partial one: risks a second example (čl. 13 st. 3); the TaxCore page points to a copy instead.
- Copy only: allowed, but the buyer then holds no complete fiscal receipt (PURS 17).

## ESC/POS printers (Epson; other makers and models not checked)
- TM-T20 stops at paper end and "resumes printing when paper is loaded and the roll paper cover is closed" — http://www.novopos.ch/client/EPSON/TM-T20/TM-T20_spc_f.pdf (sec. 1.4)
- At paper end it goes offline (same spec, sec. 2.1.2.3); status by DLE EOT / GS a.
- DLE ENQ 1 restarts from the line where a recoverable error occurred, DLE ENQ 2 clears buffers; on TM-T20 only for an auto-cutter error, so neither is a paper-end command — https://aures-support.com/DATA/drivers/Imprimantes/Commande%20ESCPOS.pdf ; https://download4.epson.biz/sec_pubs/pos/reference_en/escpos/dle_enq.html
- To drop the rest of a job: DLE DC4 fn=8 clears receive and print buffers — TM-T20 spec (command list). Support differs by model.
- Not documented: how many lines are lost at paper end; test per model.

## Practice of other systems (not a rule)
- Infosu: "Štampaj ponovo" reprints the last receipt if it did not print (names paper out), without new fiscalization — http://infosu.co.rs/infodata/download/Esir/Esir_v2_0_Document_Lat.pdf (3.2.13)
- IntelliPos: a setting allows reprinting a fiscal receipt on a thermal printer — https://www.intellipos.rs/docs/IntelliPos%20-%20Korisnicka%20dokumentacija.pdf
- SVera: checks printer status (no paper) before fiscalization — https://svera.rs/wp-content/uploads/2025/04/Procedure-za-rad-u-ESIR-SVera.pdf (4.6.3)

## Open
- PURS-QUESTIONS 17 (copy after printer failure) does not ask about resuming the same print after paper out, or whether a half receipt plus a copy satisfies čl. 13.
