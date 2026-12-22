# Training receipts (Obuka, ОП/ОР)

- Questions: Is Obuka signed by the PFR, numbered, audited, counted to card limit? Which kinds/types? What is printed (ОБУКА, ОВО НИЈЕ ФИСКАЛНИ РАЧУН, QR)? Any rule on duration, who switches it on, on-screen marking, questionnaire item? Ban after first real receipt / per PIB? Local demo without PFR? Penalty if a real sale is issued as training?
- Checked: 2026-12-17T15:35Z

## Rules
- Definition: "Рачуном обуке сматра се фискални документ издат у сврхе обуке особља обвезника фискализације, тестирања ЕСИР-а или у друге сврхе, којим се не врши евидентирање промета на мало, односно примљеног аванса" — Pravilnik 31/21 čl. 2 st. 6 (sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:38-41). It is a "fiscal document", not a "fiscal receipt" (st. 4 tač. 2, :31).
- Must differ visually; must carry "ОБУКА" and "ОВО НИЈЕ ФИСКАЛНИ РАЧУН"; the note unalterable, font at least twice the size of other text — Pravilnik čl. 2 st. 7-9 (:47-58). Guide v1.17 П10 (txt:1131-1138) same, "обавезан део".
- Kinds: Obuka Sale (ОП/TS) and Refund (ОР/TR) only; advance/proforma/copy as training do not exist (a combination table has one Obuka row) — PURS help Врсте-рачуна-и-трансакција.txt:5,25; taxcore-en/Invoice-and-Transaction-Types.txt:31-34 ("do not affect taxpayers' tax liability"). Mandatory in ESIR classes Основни and Напредни; not in Аутомати — guide v1.17 §7.2.3 p.18 (txt:577-602); questionnaire П7, П8 (buyer-ID variants), П14 (Обука Продаја: mandatory for classes 2, 3, optional 4) (txt:1218-1233).
- Goes through the PFR like others: invoiceType 3 Training in the request (taxcore-en/Create-Invoice.txt:61). L-PFR must send audit/read-out data "за сваки рачун врсте: П-Промет, A-Аванс, К-Копија, О-Обука, Р-Предрачун" — guide v1.17 L-PFR item 17 П1 (txt:1599). So a training receipt is signed by the card and enters audit packages; applies to L-PFR. Same PFR number format; counter suffix per type (see Референтни-број.txt:26-27, 116-127).
- Linking: a refund receipt must reference another receipt, "релевантног документа ... рачун обуке" — Obaveze obveznika 2025-01 (txt:921-926).
- Training receipt is not turnover: not an offence of "не евидентира промет"; penalties in zakon čl. 15 concern real turnover not recorded / non-fiscalised receipts (zakon txt:125-130).

## Practice of other systems (not a rule)
- None searched.

## Open
- Not in documents: whether Obuka counts toward the card limit (1400/2210) — same gap as secure-element-limit-75-100.md; PURS-QUESTIONS not checked for a number.
- Not in documents: QR code on Obuka. QR is required "на фискалном рачуну" (Pravilnik čl. 7-ish, txt:160-165; guide П12 txt:1160); signed training receipts get a verification URL from the PFR, but print is not prescribed or forbidden for training.
- Not in documents: any time limit for training mode, who may enable it, on-screen "training mode" marking, ban after first real receipt, limit per PIB or per security element, a questionnaire item on training mode beyond the P7/P8/P14 print items. Nothing forbids or requires them: this is our own design.
- Not in documents: a purely local demo with no PFR call. The law requires every real sale to be fiscalised by an approved ESIR (zakon čl. 6 st. 1, čl. 15 st. 1 tač. 3); the rules say nothing about a local non-fiscal demo. Pravilnik calls Obuka a document issued via the ESIR, so the only rule-based Obuka is the PFR-signed one. A local demo printing ОВО НИЈЕ ФИСКАЛНИ РАЧУН would be outside the rules (neither allowed nor forbidden); ask PURS.
- Penalty for issuing a real sale as Obuka: no specific article. Consequence by logic: the sale is not recorded (zakon čl. 4 st. 2) and a non-fiscalised receipt is issued, hitting zakon čl. 15 st. 1 tač. 1 and 5: fine 300,000-2,000,000 RSD for a legal entity, 50,000-500,000 for an entrepreneur (st. 3-4, txt:125-133). This is an inference.
