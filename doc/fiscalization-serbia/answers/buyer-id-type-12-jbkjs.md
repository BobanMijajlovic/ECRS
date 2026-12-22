# Buyer ID type 12 (PIB:JBKJS, public-funds user)

- Questions: are both PIB and JBKJS required in 12:PIB:JBKJS; 12 with only one; may a public-funds user be identified by 10 instead; when is 12 mandatory; can a JBKJS change over time.
- Checked: 2026-12-13T11:26Z

## Rules
- Code 12 = "ПИБ и ЈБКЈС купца (ПИБ:ЈБКЈС)": domestic legal entity identified by PIB and by the JBKJS from the Treasury Administration's register of public-funds users; example "12:123456789:54321", "(када је купац корисник ЈБКЈС)" — tehnicko-uputstvo-esir-lpfr-v1.17.txt:2516-2522 and example above it (guide §9.8, pp. 52-53; same in v1.15:2502-2508).
- The format is PIB:JBKJS, so both parts belong to the code. The guide gives no variant of 12 with a single number; no sentence allows 12 with only PIB or only JBKJS. Only-PIB is code 10 ("Домаће правно лице идентификовано ПИБ-ом", :2511-2512) or 14.
- Whether 12 is mandatory for a public-funds buyer: not stated anywhere. The guide marks 12 only as the code "when the buyer is a JBKJS user"; buyerId is optional on a normal sale, mandatory only on refunds / Промет-Рефундација (purs-help-sr/ИД-купца.txt:10; guide §9.6 p.50). Law: čl. 5 st. 2 tač. 5 requires the buyer's PIB on the receipt for a legal entity/entrepreneur recipient (see buyer-data-klijenti.md); so 10 satisfies the law, 12 adds JBKJS.
- Nothing in the law, pravilnik 31/21, uredba 32/21, obaveze-obveznika 2025-01, purs-help-sr or taxcore-en mentions JBKJS or budget users as buyers (grep found none). SEF: čl. 10а only says receipt data for such recipients is passed to the e-invoice system when technical conditions are met; no document ties JBKJS to it.
- Changing JBKJS over time: no document says anything (assignment, reorganization, validity). The code is just text after the colon; the PFR checks of the content are not described.
- Related: the same register supplies code "10: ЈБКЈС продавца" in the Cashier field when the seller is a public-funds user (v1.17:2584-2586; cashier-field.md).

## Practice of other systems (not a rule)
- Not searched beyond a web search that found no extra source (only the same guide at pio.rs).

## Open
- Is 12 mandatory for a public-funds buyer, is 12 with a single number accepted by the PFR, can JBKJS change: not in documents, not in PURS-QUESTIONS (candidates for PURS).
