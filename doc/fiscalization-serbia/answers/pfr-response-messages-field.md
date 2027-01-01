# PFR response field `messages`

- Questions: what `messages` holds on a successfully signed receipt; always present or only on warnings?
- Questions: what the POS must do with it; where status/warning codes come.
- Checked: 2026-12-27T19:35Z

## Rules
- `messages`: "(optional)", string. "Custom human-readable message that shall be printed or displayed by POS." — sources/taxcore-en/Create-Invoice.txt:351-352, :384 (v3), :976-977 (v2)
- Official sample of a successfully signed receipt has `"messages": "Success"` — Create-Invoice.txt:434, :1067. So a non-empty value does not by itself mean a warning
- Get Last Signed Invoice returns the same structure — sources/taxcore-en/Get-Last-Signed-Invoice.txt ("Response")
- No values, list, language rule or success/warning distinction are documented; "custom" text. No rule that it is always filled or left empty on success
- No rule on form or duration of display, and no exception for a success text
- The PURS technical guide v1.17 does not mention the field (grep "messages"/"порук": only other meanings)
- Status codes are separate: `gsc` (general) and `mssc` (manufacturer) arrays in /status — sources/taxcore-en/Get-Status.txt:88-95; codes (0000 All OK, 1100, 1300, 1400, 1500 ...) — Status-and-Error-Codes.txt. The success response fields of Create Invoice list no gsc/mssc
- Errors come as `message` + `modelState` (not `messages`) — sources/taxcore-en/Error-Messages-Format.txt
- `"Успешно"` in fiscalization-api.openapi.yaml:374 is our own example; no official source for the Serbian wording found

## Practice of other systems (not a rule)
- Teron L-PFR API samples carry `"messages": "Success"` on every successful receipt (sale, copy, refund, advance) — https://api.teron.rs/

## Open
- Whether a plain success text must be shown to the cashier; which values real Serbian L-PFRs and V-PFR return (test on the test card). Not in PURS-QUESTIONS
