# Advance: must the final receipt allow lowering quantity (partial delivery)? Is the АП article list binding?

- Questions: Does law/guide require the ESIR to let the cashier lower an article quantity on the final receipt after an advance (2 chairs advance, 1 delivered)? Is only removing whole lines allowed? Is the article list on the АП binding?
- Checked: 2026-12-15T22:20Z

## Rules
- No document requires changing the quantity of an article on a sale after an advance, and none forbids locking it. Grep guide v1.17, zakon, pravilnik 31/21, obaveze 2025-01, purs-help-sr: nothing on quantities of goods in a sale from an advance.
- Article list on АП is not data of the document: АП items are only "Аванс" qty 1 with the gross advance amount; goods go in the advert field "по захтеву купца" — guide v1.17 §9.1.1 p.40 (txt:1825-1828): "Код рачуна Аванс-Продаја, а по захтеву купца, у пољу за рекламу, Есир корисник (касир) уноси артикле који су предмет авансних плаћања." Free text, not binding, optional.
- Final ПП: advert must contain number and date of last АП (:1829-1830). Items of the ПП are the delivered goods; the chain is held only by references (АП -> АР -> ПП) — p.40, p.42.
- Partial realization is expressly foreseen: "могуће је више пута евидентирати рачун ... са позивом на исти рачун Аванс Продаја" — p.43-44 (txt:1889). It speaks of АР/ПП pairs, not of how the till edits items.
- Moment of receipt: "у тренутку промета на мало, укључујући и примљени аванс" — Zakon čl. 6 st. 1. Delivery of goods is a sale, so the ПП must show what is actually delivered (inference); how the till builds those lines is not regulated.
- Cashier must be able to change the price of the "Аванс" items (not goods) — guide p.40; Q11 П3 (class 3).

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether the ESIR may lock goods lines on a sale after an advance: not in docs; a till business choice. Delivering 1 of 2 chairs with locked lines is possible only if the till has its own goods list (advance card) and builds the ПП from it, or the lines are split (1 + 1) at the advance. Fiscal rules are satisfied either way as long as references and amounts are right.
- Related PURS-QUESTIONS: 24, 26, 28.
