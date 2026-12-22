# Secure element (card) limit: 75% warning, 100% lock

- Questions: What is the card limit (of what, who sets it, can it be read)? What happens at 75% and at 100%? How is it cleared (proof of audit)? Relation to the 5-day rule? Does V-PFR have a limit?
- Checked: 2026-12-17T13:50Z (builds on unsent-receipts-after-5-days.md, switching-lpfr-vpfr-conditions.md)

## Rules
- What it counts: the card keeps a running sum of signed invoice amounts and a Maximum Limit; "Total Sale and Refund amount reached 75% of the SE limit" — taxcore-en/Status-and-Error-Codes.txt:57-59. So sales AND refunds count (sum of amounts; not a receipt count). Whether refunds add or subtract: not stated.
- Who sets it: "the card limit set by the Tax Service" — taxcore-en/Verify-PIN.txt:41. Value is per card, not in any document; sample numbers in docs are only examples (Get-Status.txt:44-50: 7.504.899 of 10.000.000).
- How to read it: Amount Status APDU returns current sum and limit; E-SDC sends both as `sum`/`limit` in audit-proof request — Get-Status.txt:41, Submit-Audit-Request-Payload-ARP.txt:2,40-46. `/status` itself exposes only the flag `auditRequired`, not the numbers.
- 75%: `auditRequired = true` and warning `1400` "Audit Required ... It is time to perform the audit" (type warning, Retryable) — Get-Status.txt:40-41, Status-and-Error-Codes.txt:57-59. Only a warning; Audit-Process.txt:8: POS "must be able to sign new invoices as long as the Secure Element permits".
- 100%: error `2210` "SE Locked ... No additional invoices can be signed before the audit is completed" (Retryable) — Status-and-Error-Codes.txt:92-94; Verify-PIN.txt:41 adds "(local or remote)". All signing is blocked (card-wide); nothing in docs says refunds/other types are exempt.
- Clearing: audit packages delivered -> TaxCore verifies -> command 5 ForwardProofOfAudit -> L-PFR passes it to the card (End Audit APDU) — taxcore-en/Forward-Proof-of-Audit-Command.txt:1-3, Commands.txt:22,51. Commands arrive automatically via Remote Audit / Notify Online Status, or by file in Local Audit (USB) — Commands.txt:1-6. Proof request is built from ARP (Start Audit APDU) + sum + limit — Submit-Audit-Request-Payload-ARP.txt:1-3. Our LPFR.md:171-176: this clears the card's unconfirmed amount, so 1400 and 2210 go away (our digest; the "reset to zero" wording is not in the TaxCore pages). Duration: audit "from less than a second to a couple of hours" — Audit-Process.txt:5.
- 5-day rule vs limit: independent. 5 days is a legal deadline per receipt (Law čl. 8 st. 2), no technical block; the limit is a card/technical block. Both are cleared by the same act (sending audit packages), but either can bite first — unsent-receipts-after-5-days.md.
- V-PFR: V-SDC "submits the audit data to TaxCore" itself, offline impossible — Typical-Process-Flow.txt:12; no secure element of the taxpayer, no 1400/2210 in V-SDC docs found. Get-Status.txt marks `auditRequired` as "E-SDC" only (V-SDC listed on sdcDateTime). Therefore no card limit for V-PFR, but V-SDC side limits are not documented.
- Guide v1.17: no text about the limit (grep лимит/ограничењ: none); it is only in TaxCore pages.

## Practice of other systems (not a rule)
- None searched.

## Open
- Not in docs: the limit value per taxpayer/card, how PURS chooses it, whether refunds add or subtract, whether sum resets to exactly 0 after proof of audit, whether the 100% lock allows any receipt type. Suggest PURS question: "What is the SE limit for a production card and how is it determined?"
- Design (ours): show a warning to the manager at 1400 (connect to internet / run local audit; offer V-PFR only if setup is ready); at 2210 sales are blocked on the card, V-PFR switch is the only way to keep selling while the audit cannot be done (switching rules: switching-lpfr-vpfr-conditions.md).
