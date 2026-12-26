# Optional buyer field (Опционо поље купца, buyerCostCenterId)

- Questions: what the field is for and who needs it; codes and meanings; on which receipt types it may appear; how it prints; which documents prescribe it.
- Checked: 2026-12-24T09:21Z

## Rules
- Purpose: "алфанумеричку ознаку документа који ближе одређује намену за коју рачун служи" — guide v1.17 §9.8, printed p.52 (txt l.2490-2500); PURS help sources/web/help-racun-sa-identifikacijom-kupca.txt:5. Examples "рефакција, коришћење једнонаменског ваучера" — purs-help-sr/Опционо-поље-купца.txt:1.
- Optional, only on receipts with a buyer ID and only when needed — guide §7.4.2 item 16 П4, printed pp.26-27 (txt l.1032-1042). API: needs buyerId, max 50; "mandatory only if there is a legal obligation for invoice-purpose identification" — taxcore-en/Create-Invoice.txt:91-99. Status-and-Error-Codes.txt:190 says 15 chars.
- Format "<code>:<value>"; printed as "Опционо поље купца: 20:01234567" under "ИД купца" — guide 16 П4.
- Codebook (guide §9.8, printed p.53, txt l.2564-2580; same in PURS help): 20 СНПДВ form no.; 21 ЛНПДВ form no.; 30 ППО-ПДВ, 31 ЗППО-ПДВ, 32 МППО-ПДВ, 33 ИППО-ПДВ (number of certification at the Tax Administration); 50 corporate card no. (payment always Ваучер); 60 period ддммгггг_ддммгггг (monthly corporate-card Промет-Рефундација). No 10 or 40 (40 is a buyerId code, foreign TIN; the help's "10:099999999" example has no table entry).
- 20/21: purchases by diplomatic missions / international organisations without VAT: official needs = buyer PIB + СНПДВ no.; personal = diplomatic ID + ЛНПДВ no. — obaveze-obveznika-fiskalizacije-2025-01.txt:1188-1200 (Стр. 32).
- 30-32: certificates of VAT exemption (donations / credits / international agreements) — form titles in sources/web/purs-eporezi-ppo-pdv-forms.txt (copies on non-PURS sites; 33 ИППО not described).
- 50/60: guide §9.4 printed pp.45-48 (txt l.2055-2200); details korporacijske-kartice.md.
- Receipt types, PURS manual ESIR test help: "Опционо поље купца на рачунима ПП у случају рефакције страним лицима" (sources/web/purs-help-esir-manual-testing.txt:114); common mistake: "Опционо поље купца се појављује на рачунима који нису Промет Продаја." (:449); sample required: a ПП with the field (:475).
- Receipt types, guide v1.17 item 17 (samples, printed p.27, txt l.1197-1234): "У примерима рачуна који садрже ИД купца, исказати и Опционо поље за купца" — the list right below covers ПП, ПР, КП, КР, РП, РР, ОП, ОР, АП, АР with buyer ID. Guide §9.4 also puts 60: on a ПР.
- TaxCore API has no receipt-type restriction for the field — taxcore-en/Create-Invoice.txt:91-99.
- No mention in Zakon, Pravilnik 31/21, Uredba 32/21 (local texts).

## Open
- Guide item 17 (field on samples of every type with buyer ID) contradicts the PURS test help (field on a non-ПП is a mistake). PURS-QUESTIONS 41 (does not yet cite item 17).
- Whether the PFR rejects a code on a given receipt type — not in documents (SANDBOX-TESTS 43 covers code vs tax label).
- Meaning of 33 ИППО-ПДВ; 15 vs 50 char limit.
