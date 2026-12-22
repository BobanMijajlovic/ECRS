# Cashier field on the receipt (Касир)

- Questions: Is cashier required/optional; ID, name or either; max length; must ESIR keep a cashier ID/register; what is "10:" JBKJS in the cashier field.
- Checked: 2026-12-12T15:57Z

## Rules
- API field `cashier`: optional, string, Unicode, MaxLength 50. "Cashier's identification." Mandatory only for Fiji, Samoa, Vanuatu — not Serbia — sources/taxcore-en/Create-Invoice.txt:79-83, 217
- PURS help: "Идентификација касира није обавезна информација у свакој пореској јурисдикцији... порески обвезник је и даље може користити за личну евиденцију." — sources/purs-help-sr/Идентификација-касира.txt:2
- Guide v1.17 section 16 (receipt text), П3 "Да ли рачун приказује идентификацију касира?": "Локални прописи могу да захтевају да ЕСИР шаље одређене податке уместо имена касира, као што је идентификациони број запосленог или неке друге информације, које јединствено идентификују касира". Example "Kасир: Јован" (a name). So name or an identifier both accepted; no format prescribed — sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:1021-1027 (guide p.25-26 of 54)
- Code "10:" — in the code table (guide p.54): field Касир, value "10: ЈБКЈС продавца" = seller is a public funds user (ЈБКЈС from the Treasury register of public funds users). Used only by such sellers; the cashier field then carries `10:<JBKJS>` — sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:2583-2586 (added in v1.11, :76)
- Law, pravilnik 31/21, uredba 32/21, obaveze-obveznika 2025-01: no mention of a cashier field, cashier ID or a register of cashiers (grep касир: only obaveze :771, about price change by ESIR user).
- Guide v1.17: no requirement that ESIR keeps a cashier register/ID for audit or inspection (grep касир/оператер/запослен: nothing beyond the above). v1.15 same text for П3.

## Practice of other systems (not a rule)
- none searched

## Open
- Whether the PURS checklist (П3) is tested as "shows cashier", with name or ID both passing: the guide gives both as examples; not in PURS-QUESTIONS.md.
