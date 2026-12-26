# Tax rate change: notifying the user, what ESIR must do, how early future rates are known

- Questions: Must the ESIR notify the user of a tax rate change (now or future)? When, how often, what text, to whom?
- What must the ESIR do when rates change? How and how early do future rate groups reach L-PFR and ESIR?
- Checked: 2026-12-26T09:55Z

## Rules
- No rule found requiring or limiting any notice of a rate change (law, Pravilnik 31/21, uredba, guide v1.17, ME, TaxCore help): no time, frequency, text or recipient. An advance reminder is our design.
- SUF defines labels and rates, sets the change dates and applies the changes; the fiscal device gets rates from SUF — Pravilnik 31/21 čl. 5.
- ESIR takes rates from PFR or SUF — guide 7.4.2 item 12 П1; uses only what the PFR returns — П2, П6; shows rates on request (П4), 2 decimals (П5) — pp.25-26. No v1.15 difference.
- "ЕСИР аутоматски ажурира све тренутно коришћене пореске стопе ... корисник треба да се увери да су коришћене исправне ажуриране стопе." — sources/web/purs-help-esir-manual-testing.txt:346 (a test case; no message prescribed).
- Non-existent rate: no receipt, and a message saying the rate does not exist — ME :380-394. L-PFR rejects a non-existent or inactive rate — guide 7.4.3 item 18 П2 (p.35).
- L-PFR gets rate groups (automatically or manually) by the Tax Rates command, at initialisation or when rates change; it carries the date and time of application — guide 7.4.3 item 16 П17 (p.32).
- Command payload is cumulative; effective date may be past or future; future groups stored and applied from that date; same date: higher groupId — taxcore-en/Set-Tax-Rates-Command.txt.
- Delivery: initialisation commands, Notify Online Status (online E-SDC every 1-5 min), remote audit, local audit (USB) — taxcore-en/Commands.txt, Notify-Online-Status.txt.
- TaxCore.API /api/v3/tax-rates (no authentication): allTaxRates "Also includes all approved future tax rate groups, with the date of their activation." — taxcore-en/Tax-Rates.txt. PFR /status has currentTaxRates and allTaxRates ("all tax rates") — Get-Status.txt:108-114.

## Practice of other systems (not a rule)
- none found

## Open
- No minimum lead time: how early a future group is published is not documented; a group may arrive with a date already past.
- That PFR /status allTaxRates includes future groups is implied (L-PFR stores them; TaxCore.API says so), not stated for /status.
- Nothing about saved articles whose label no longer exists (only the block at issue). Refund side: PURS-QUESTIONS 20.
