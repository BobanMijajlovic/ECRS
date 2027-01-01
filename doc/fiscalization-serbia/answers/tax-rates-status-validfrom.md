# Tax rates in PFR /status: groups, validFrom, which one applies

- Questions: Does GetStatus return only today's rates or also earlier and future groups? Is there a `validFrom` per group (type, time zone, future)? Which group applies to a receipt issued now, and what happens when a future group becomes valid? Do refund and copy use the original's rates?
- Checked: 2026-12-30T17:08Z

## Rules
- /status has `currentTaxRates` ("currently active", one TaxRateGroup object) and `allTaxRates` ("all tax rates", array); each group has `validFrom`, `groupId`, `taxCategories[]` (`name`, `categoryType`, `orderId`, `taxRates[]` of `rate`, `label`) — sources/taxcore-en/Get-Status.txt:108-130. Both optional in the model.
- SetTaxRates payload: "a cumulative array of all tax rates ever defined by the Tax Authority, along with their effective date and time"; date past or future; future ones stored and applied from that date; same date: higher `groupId` wins — sources/web/taxcore-Set-Tax-Rates-Command.txt.
- TaxCore.API /api/v3/tax-rates: allTaxRates includes past and approved future groups with activation date — sources/taxcore-en/Tax-Rates.txt:22.
- Default group = current by date and time of the E-SDC's clock — sources/web/taxcore-Calculate-Taxes.txt ("How To Determine Which Tax Rate Group to Use").
- Refund/Copy: with referentDocumentNumber + referentDocumentDT the group is chosen by referentDocumentDT; without DT, the current one — same; Create-Invoice.txt:113-118.
- ESIR takes rates from PFR or SUF and uses only those — guide v1.17 Deo 12 П1, П2, П6 (tehnicko-uputstvo-esir-lpfr-v1.17.txt:930-960).
- L-PFR gets groups by Tax Rates command with date and time of application — guide 7.4.3 item 16 П17.
- "ЕСИР аутоматски ажурира све тренутно коришћене пореске стопе ..." — sources/web/purs-help-esir-manual-testing.txt (test case).
- The invoice response has `taxGroupRevision`, "Revision of taxes used in the calculation" — Create-Invoice.txt:345-346.
- Time: `validFrom` is an ISO 8601 date-time. Samples mix no offset ("2020-08-03T12:56:56") and "Z" ("2022-01-01T00:00:00Z"). Date-and-Time page: local time for POS <-> E-SDC, UTC only in the audit package — sources/web/taxcore-Date-and-Time.txt.

## Open
- Time zone of `validFrom` is not stated; a value without offset is ambiguous.
- That /status allTaxRates includes future groups is implied (command payload, TaxCore.API), not stated for /status.
- No rule says when the ESIR must re-read rates after a future group becomes valid; status polling is not prescribed (esir-lpfr-status-polling.md).
- What the PFR does with a label absent from the group at referentDocumentDT or today: PURS-QUESTIONS 20.
