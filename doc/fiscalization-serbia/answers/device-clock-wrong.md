# Wrong device clock (L-PFR and ESIR)

- Questions: must the L-PFR refuse signing when its clock is off by some limit; which status/error code; where does it get the time; what do guide, questionnaire and manual tests ask about date/time; who detects it.
- Checked: 2026-12-26T10:33Z

## Rules
- PFR function: "садржи ажуран сат и календар" — Uredba 32/21 čl. 3 tač. 4
- Receipt states day to second — Zakon čl. 5 st. 2 tač. 12; format dd.mm.yyyy HH:mm:ss, 24 h — Pravilnik 31/21 čl. 7
- L-PFR: real-time clock, ISO 8601; NTP correction at least every 48 h; documentation of checking and sync — guide v1.17 §7.4.3 item 11 (p. 32-33, sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:1421-1440); П1 drift at most 3 min per year; П2 time-server URL updatable
- П3, software L-PFR: "адекванта алтернатива контроле временског одступања", documented, "нпр. Фискални рачун не сме бити млађи од предходно издатог" (wording as printed; "млађи" looks inverted) — same place
- Questionnaire help: П1, П2 mandatory; П3 only for an alternative described in the user manual — sources/web/purs-help-lpfr-clock-and-esir-time.txt
- No rule found that an L-PFR refuses signing at any clock difference; no 15 min anywhere in law, Uredba, Pravilnik 31/21, guide, TaxCore pages
- No status/error code for a wrong clock. 1999 is the general warning, manufacturer codes may describe it; 2804/2806 are request-field errors — sources/taxcore-en/Status-and-Error-Codes.txt
- TaxCore checks audit packages after the fact: 67 "SDC time is out of the allowed range", 73/75 SDC time ahead of / behind arrival by more than an unstated tolerance — sources/taxcore-en/Submit-Audit-Package.txt:55-71
- Time source: NTP; server URL from command 1 (SetTimeServerUrl) and ntpServer / serverTimeZone in TaxCore configuration and environment parameters — Set-Time-Server-URL-Command.txt, Configuration.txt, Get-Environment-Parameters.txt
- Token request is also used "to obtain a new token and to verify the date and time"; method not described, response is token + expiresAt (UTC) — Request-Authentication-Token.txt:30
- Commands and audit responses carry no current server time; the E-SDC gives the current date and time to the secure element, so the card is not a clock — Commands.txt, Typical-Process-Flow.txt:29
- sdcDateTime: local date-time ISO 8601 from the E-SDC (with offset), also in GET /status — Create-Invoice.txt:303, Get-Status.txt:52; ПФР време is the official receipt time for tax and reports — guide П11
- ESIR: dateAndTimeOfIssue optional at API, "Current Local Date and Time" — Create-Invoice.txt:43; ЕСИР време mandatory only on АП when payment date differs from PFR date — guide v1.17 §7.4.2 П5
- No ESIR duty found to check or warn about the device clock (§7.4.2)
- Manual tests: ESIR: printed ПФР време matches the portal; ЕСИР време off except АП; an АП with ЕСИР време at least a day before ПФР време — sources/web/purs-help-esir-manual-testing.txt:126,134,470. L-PFR manual test page: no clock test found

## Practice of other systems (not a rule)
- Teron L-PFR stops fiscalizing when the clock is more than 15 min off the server (doc.teron.rs, noted in ADR-0015 and LPFR.md §6; not re-read)

## Open
- Allowed tolerance of TaxCore codes 67/73/75 is not published; not in PURS-QUESTIONS
