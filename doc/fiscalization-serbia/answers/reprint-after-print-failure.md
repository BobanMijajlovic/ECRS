# Signed receipt didn't print: same original again, or a copy

- Questions: after the PFR signed and printing stopped or never started (paper, printer off, power, Bluetooth), may the ESIR print the same original again, or must it issue a КП/КР?
- Questions: what does TaxCore "Issuing Copy Invoice in Case of Power Outage or Printer Spooler Failure" say; do guide, pravilnik, law, PURS documents or PURS manual tests cover it?
- Checked: 2026-12-23T21:21Z

## Rules
- The obligation is to issue the fiscal receipt at the time of sale — Zakon čl. 6 st. 1 (čl. 5 is the receipt's content, čl. 7 the security element) (sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt:37-61, 75-77)
- The buyer is given it printed, "у једном примерку" — Pravilnik 31/21 čl. 13 st. 1 and 3 (sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:225-237); PURS "Обавезе обвезника" 2025 repeats the printed form with QR (p. 7)
- ESIR must issue electronically and print — Guide v1.17 sec. 7.4.2, item 10 П10 (p. 24)
- Forbidden ESIR functions (sec. 7.4.2 item 9, p. 22-23) are only: П1 no receipt without PFR data; П2 no mandatory element omitted or changed; П3 no issuer header data omitted or changed. Reprint is not listed. Item 18 is for the L-PFR.
- A copy is a fiscal document, not a fiscal receipt ("ОВО НИЈЕ ФИСКАЛНИ РАЧУН"), issued with the original or later — Pravilnik čl. 2 st. 4-5, 8; details in copy-receipt-kp.md
- TaxCore page (sources/taxcore-en/Issuing-Copy-Invoice-In-Case-of-Power-Outage-or-Printer-Spooler-Failure.txt), generic, Serbia not named:
  - "Issuing an invoice copy to a customer is obligatory" (the customer must get one; "copy" is not defined there as the Копија type)
  - power cut, communication failure, paper jam: "it is enough to have the reprint option, which can be manual or automatic"
  - "Most importantly, the copy needs to be processed by either E-SDC or V-SDC if one is available"
  - spooler failure: QR on the customer display; also e-mail / messaging apps
  - No explicit ban on printing the original again; paper end is not named.
- Law, pravilnik, guide v1.17, PURS "Обавезе обвезника" 2025: nothing on reprinting the same receipt, a torn or half-printed receipt, paper running out, or one continuous piece of paper.
- PURS manual ESIR tests: no print-interruption or reprint test found (journal search and copy/reference tests only) (sources/web/purs-help-esir-manual-testing.txt)

## Reading of the rules (inference, not stated anywhere)
- "Original is never printed again, always a copy" is our decision, supported by čl. 13 st. 3 and the TaxCore page; no Serbian document states it.
- Continuing the same print job from the printer buffer is one print of one original: neither forbidden nor allowed.
- Sending the whole original again after a partial print risks a second example (čl. 13 st. 3).
- After nothing at all was printed, printing the original once would not make a second example, but TaxCore points to a copy processed by the PFR.
- Copy only: the buyer may be left without a complete fiscal receipt.

## Practice of other systems (not a rule)
- See paper-out-during-print.md (some Serbian ESIRs offer reprint of the last receipt without new fiscalization).

## Open
- PURS-QUESTIONS 17 (copy after printer failure) and 48 (finishing the same print on a new roll; incomplete receipt plus copy).
