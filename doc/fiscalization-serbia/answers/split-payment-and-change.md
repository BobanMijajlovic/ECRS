# Split payment (same type repeated) and change

- Questions: may one receipt carry several payments of the same type; is a merged amount enough?
- Change with cash + card: is "non-cash <= total, change <= cash given" allowed, what amounts go to the PFR, must they sum to the total, how is Уплаћено/Повраћај printed?
- Checked: 2026-12-27T06:20Z

## Rules
- Several payment types on one receipt are allowed; then the amounts paid must be shown per type — Pravilnik 31/21 čl. 6 st. 2 (txt:123-128). Zakon čl. 5 st. 2 tač. 11: the receipt carries the way of payment. Neither mentions repeating a type or change.
- Guide v1.17 section 10 П8 (optional function): "ЕСИР шаље листу, исти тип или износ плаћања може да се појави више пута на једној листи ако је неопходно" — guide txt:840-850 (PDF p. 23-24). Permissive; merging is not forbidden by it.
- Manual test "ЕСИР подржава више начина плаћања на истом рачуну": "Уверите се да је бар један начин плаћања поновљен на истом рачуну" — sources/web/purs-help-esir-manual-testing.txt:197-208 (same text live 2026-12-27). A merging ESIR cannot do this step.
- TaxCore Create Invoice: payment is a list, at least one element; "the amount submitted in the payment field must be the actual amount that stays in the cash register" — sources/taxcore-en/Create-Invoice.txt:73-77. No uniqueness rule per paymentType.
- Guide v1.17 П9 (text view) asks whether the receipt shows "укупан износ за уплату, повраћај"; its sample: За уплату 349,90, готовина 200,00, картица 200,00, Повраћај 50,10 (handed-over amounts) — guide txt:1110-1124 (PDF p. 28). This does not match the TaxCore net-amount rule if the sample shows the request.

## Applied to the till's rule (inference, no document states it)
- Total 1.000, cash 100 + 200, card 800: change 100; PFR cash sums to 200, card 800.
- Card 1.000: change 300; cash kept is 0, so only Card 1.000 has money in it. Card 1.001 refused: nothing forbids the refusal, and change from a non-cash payment would leave the card amount above the sale.
- Which of two cash entries is reduced, and whether a zero entry is omitted or sent as Cash 0: not documented. Any split with the right cash total satisfies the net rule.
- Exact payment with a repeated type (cash 100 + cash 200 + card 700) needs no reduction.

## Open
- Whether the PFR checks sum of payments against the total: not documented. Guide advance samples have payments lower than the total, so equality is not a general rule.
- Who prints Повраћај when the PFR gets net amounts (the PFR journal then has no data for it): proposed PURS question 47 (audit/2026-12-22-konacna-provera.md), decision D-24.
- Merged amount acceptable for П8: proposed PURS question 45 (same file); not needed if the till does not merge.
