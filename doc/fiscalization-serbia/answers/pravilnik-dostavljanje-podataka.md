# Pravilnik on delivering receipt data (31/21, 99/21)

- Questions: What does the data-delivery pravilnik demand of an ESIR or L-PFR (error protocols, deadlines)? (audit finding F-12)
- Checked: 2026-12-22T20:40Z

Text: sources/web/pravilnik-dostavljanje-podataka-31-21-99-21.txt (secondary consolidated copy, paragraf.rs; PURS page 7043 lists 31/21, 99/21 but its file loads by script; mfin.gov.rs PDF returns 403).

## Rules
- Fiscal data = everything on the receipt (Zakon čl. 5 st. 2) + secure-element counters — čl. 2 st. 3
- Sent automatically: in real time, or immediately when internet returns, at latest 5 days after each receipt — čl. 3 st. 1
- No internet at the point of sale, or interruption outside the taxpayer's will: the taxpayer delivers via the PURS portal per the technical guide, within the same 5 days — čl. 3 st. 2
- Also by inspector (reading the secure element) or by the buyer (receipt check) — čl. 3 st. 3
- Format per the technical guide — čl. 4; channel must protect confidentiality, integrity, origin, authenticity with secure key exchange — čl. 5
- Without permanent internet: data entered into SUF through the portal — čl. 6
- L-PFR read-out is internet or local; local starts by inserting a memory card / USB stick, which copies the encrypted unsent receipts; SUF returns proof of audit, the PFR forwards it to the secure element — čl. 7
- Errors in delivered data: the taxpayer reports the fault, its cause if known, or abuse to PURS immediately, via the service desk portal; error messages, correction and other error protocols are in the technical guide — čl. 7 (last two paragraphs)
- Applies from 2021-11-01 — čl. 8
- No obligation on the ESIR or the supplier and no separate error-code list or error log in this text
- Internal memory (separate pravilnik 31/21, 99/21): data kept until successfully sent (SUF verified and issued proof of audit), then no further duty; format, protection and memory details per the technical guide — čl. 2-3, sources/web/pravilnik-interna-memorija-31-21-99-21.txt

## Open
- Official gazette text not obtained (secondary copy). Still nothing official on what to do when no PFR can sign
