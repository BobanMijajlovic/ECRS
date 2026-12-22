# Advance series end: partial delivery uses all advance money, goods still pending

- Questions: Advance fully used by a partial delivery (АР+ПП), rest of goods picked up later and paid in full: ordinary ПП without reference, or ПП referencing last АР? Must the series stay open until all goods delivered, or does it end when advance money is used up?
- Checked: 2026-12-14T10:31Z

## Rules
- No document defines an advance series as "open/closed" or ties its end to delivery of all goods; the only chain rules are the references. Grep of guide v1.17, pravilnik 31/21, PURS help, obaveze 2025-01: nothing on "open" series or on the goods still pending.
- Partial realization: "У случају делимичне реализације аванса, могуће је више пута евидентирати рачун Промет Рефундација са позивом на исти рачун Аванс Продаја" (sic, text says Промет; context is АР) — guide v1.17 §9.1.2 p.43-44 (txt:1889); same in v1.15:1883. So several АР/ПП pairs may reference the same АП (money-side partial use). This is the only partial-delivery text.
- Each ПП that closes a transaction with advance payments references the АР issued before it (case 1, AП1<AП2<АР<ПП): "Промет Продаја ... мора садржати Референтни број" — purs-help-sr/Референтни-број.txt:130-140; guide p.40 (txt:1796-1830).
- Reference is for sales "у оквиру кога је плаћање извршено путем аванса, у целости или делимично" — pravilnik 31/21 čl. 11 st. 1 tač. 2 (txt:191-195). A sale with no advance money in it has no reference duty from this provision. Reading (not stated in docs): pickup paid fully now, no advance used -> ordinary ПП without reference is allowed; referencing the closed АР is not required (nor described).
- Every receipt except the first of a transaction must carry a reference to the previous one (Референтни-број.txt:130-131) — this speaks of receipts belonging to the advance transaction; whether a later separate sale counts as part of it is not defined (series = same buyer, same goods, :132).
- ПП referencing АР for the pickup with 0 advance amount: no example in docs; the examples show ПП "плаћено авансно X ... за уплату 0" only when the advance covers the sale (txt:1855).

## Practice of other systems (not a rule)
- Not searched.

## Open
- Fiscal soundness of "series stays open until all goods delivered" (user rule): not forbidden, not required; documents don't address it. It is a till business rule. A pickup after available = 0 may be either ordinary ПП (ADR-0029 current) or ПП referencing last АР; docs support neither explicitly, the pravilnik wording favours no reference when no advance is used. Candidate for PURS-QUESTIONS (related 26 reference variants, 28 rates).
