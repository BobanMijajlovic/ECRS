# Buyer ID across an advance chain (АП → АР → ПП)

- Questions: Must buyerId on АР/ПП equal the one on the АП receipts? May ПП/АР carry another buyer? If АП had no buyerId, may it be added on АР/ПП?
- Checked: 2026-12-13T22:10Z

## Rules
- No document states that buyerId (or the buyer) must be equal across the chain, and none forbids a different or added one. Chain rules speak only of Референтни број (АП←АП←АР←ПП) — guide v1.17 §9.1.1 p.40-41 (sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:1796-1830); obaveze-obveznika-fiskalizacije-2025-01.txt:775-800 (Стр. 20-21).
- The only link to "the same buyer" is a definition of the series: "Ако је више рачуна врсте Аванс део истог трансакционог низа (тј, је издато истом купцу, за исти производ/услугу), морају бити повезани Референтним бројем" — purs-help-sr/Референтни-број.txt:142. It says the series is the same buyer/same goods; it sets no field check and no ID rule.
- buyerId is mandatory on refund receipts (Промет-/Аванс-Рефундација), optional on others, used only when needed — purs-help-sr/ИД-купца.txt; guide §9.6 p.50; §7.2.2 П4 p.26-27 (see buyer-data-klijenti.md). So an АП without buyerId and a later АР/ПП with one is not excluded by the text.
- Аванс-Рефундација "се не издаје купцу" (guide p.40, :1824), yet being a refund type it needs buyerId (see Open).
- TaxCore Create-Invoice: buyerId "mandatory only if there is a legal obligation for buyer identification ... otherwise, it's optional" — sources/taxcore-en/Create-Invoice.txt:89. No chain consistency check is described.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Whether SUF/PFR rejects a different buyerId on a later receipt of the chain: not in the documents; not tested. ADR-0029 "locked from chain" is a design choice, not a PURS rule.
- buyerId on a closing АР that is not given to the buyer: PURS-QUESTIONS 25. Reference chain variants: PURS-QUESTIONS 26.
