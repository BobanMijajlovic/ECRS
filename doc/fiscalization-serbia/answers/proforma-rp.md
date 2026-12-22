# Predračun (РП / РР)

- Questions: (1) reprint of a stored РП journal text vs Копија; (2) is cancelling a РП (РР) required; (3) reference chain РП -> АП -> ПП
- Checked: 2026-12-13T16:11Z

## Rules
- Predračun is a fiscal document, not a fiscal receipt; issued before the sale/advance to inform the buyer; remarks „ПРЕДРАЧУН" and „ОВО НИЈЕ ФИСКАЛНИ РАЧУН" (font >= 2x) — Pravilnik 31/21 čl. 2 st. 4 tač. 3, st. 6, st. 8 tač. 3-4, st. 9, st. 10 (sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:28-57)
- Copy exists only for ПП and АП: "копија рачуна за промет или копија рачуна за аванс" — Pravilnik čl. 2 st. 5 (pravilnik:35-38). No КП/КР of a predračun: TaxCore invoiceType Copy "is created when an invoicing system issues a copy of the already created document", and guide sec. 7.2.3 lists Копија only as КП/КР of receipts; no source defines a copy of РП — taxcore-en/Invoice-and-Transaction-Types.txt:7-11, guide v1.17:570-600
- Every РП/РР is sent to the PFR and signed: L-PFR must send to SUF every receipt of type П, А, К, О and Р (Предрачун) — Guide v1.17 sec. 7.4 (guide:1599-1600). ESIR classes Basic and Advanced must support РП and РР — guide:570-600; П13 (РП sale with buyer ID) mandatory for classes 2, 3 — guide:1232
- РП and РР are "completely optional" and do not affect tax liability — taxcore-en/Invoice-and-Transaction-Types.txt:41-44. Nothing in law, Pravilnik or guide requires reporting a cancelled predračun to SUF. Guide requires only that ESIR supports РР (basic/advanced class) and sample П6 (РР with buyer ID, mandatory classes 2, 3) — guide:1215-1216
- Reference table (PURS help "Референтни број", colours lost in text extract, so cells not verifiable): the page text mandates a reference only for refund or copy and for ПП/АП chained to an Аванс. Guide p. (sec. 7.4 line 1060): "У свим осталим случајевима (нпр. Промет Продаја се позива на Предрачун Продаје) ово поље је опционо" — the reference ПП -> РП is optional — guide:1055-1069
- Reference from ПП/АП to РП is required to be shown by the Pravilnik: čl. 11 st. 1 tač. 4 (ПП based on predračun data shows the predračun's unique number) and tač. 5 (АП for a payment based on predračun data shows it). ESIR must support entering the reference of the predračun on a sale receipt: П13 — Pravilnik:200-207; guide:1228-1230. Guide wording of П13 "ЕСИР мора подржати унос" (support), no mandatory for the cashier
- Advance chain: every receipt of an advance transaction except the first carries a reference to the preceding receipt of that transaction chronologically; АП -> previous АП or АР; АР -> previous АР/АП; the closing ПП -> the last Аванс receipt of the chain (help gives case 1: ПП -> АР; case 2: АП -> АП; case 3: АП -> АР; case 4: АР -> АР). Examples: АП1<АП2<АР<ПП; АП<АР1<АР2<ПП — purs-help-sr/Референтни-број.txt (cases)
- Guide v1.17 p. 42 vs help case 4 differ on partial delivery (АР references "the same АП" vs previous АР): PURS-QUESTIONS 26
- Reprint of a stored journal text: no rule in any source. For receipts, "Копија" is the way to give the buyer a second document (new PFR number, signed) — Pravilnik čl. 2 st. 5; TaxCore says a copy "needs to be processed by E-SDC" (see copy-receipt-kp.md). Nothing allows or bans re-printing the saved text of a РП; nothing defines a „ПОНОВЉЕНА ШТАМПА" mark (grep of Pravilnik, guide v1.17, taxcore-en: not found)

## Practice of other systems (not a rule)
- Not searched.

## Open
- Reprint of РП without PFR: not settled (related PURS-QUESTIONS 17 for receipts). Safe fallback in the docs: issue a new РП (new number, signed), as a predračun has no tax effect.
- Whether an РР needs buyer ID when РП had none, and whether it must be given to the buyer: PURS-QUESTIONS 31.
- АП -> РП reference: Pravilnik čl. 11 t.5 says show it; help table reportedly marks it not allowed (cell colour not readable in the text): PURS-QUESTIONS 30. Conflict not resolved by docs; the law-level Pravilnik wins in rank, the PFR may reject.
- Payment on РП/РР: PURS-QUESTIONS 29.
- Optional ПП -> РП and final ПП -> АР chain: help says ПП references the last Аванс receipt; a ПП paid by advance also must reference per Pravilnik čl. 11 st. 1 tač. 2 ("једног или више рачуна за аванс").
