# Printed receipt layout: what is prescribed, who produces the text, extra content

- Questions: is the look of the printed fiscal receipt prescribed; who produces the text (PFR journal or ESIR), may the ESIR add rows; where may extra content and another document's number go?
- Checked: 2026-12-27T19:19Z

## Rules
- Elements are mandatory, visual design is not fixed: samples are "типични", design "мора бити недвосмислено јасан" and contain ALL elements — guide v1.17 §7.4.2 part 16, pp. 27-28
- Above "ФИСКАЛНИ РАЧУН" and below "КРАЈ ФИСКАЛНОГ РАЧУНА" may be used for extra adaptation — guide part 16 intro; anything printed after the end line is not part of the fiscal receipt — П13
- Mandatory content in the law: Zakon čl. 5 st. 2; adverts allowed (st. 3)
- Prescribed details: start/end title lines (П1, П13); "ОВО НИЈЕ ФИСКАЛНИ РАЧУН" at least double size on copy/proforma/training (П10); QR 40x40 to 50x50 mm (П12); paper up to 57 mm, 57-80 mm, A4 (part 15); Cyrillic and/or Latin Serbian (Pravilnik čl. 13 st. 4). No prescribed font face, characters per line or column widths found
- Advert field below the end line: questionnaire П14 mandatory for class 3 (Napredni); mandatory content on advance closing ПП (last АП number and date, §9.1) and on 00: free supply (§9.7)
- Extra data (adverts, phones, "друге податке у текстуалном формату") allowed "на фискалном рачуну", not in the same font, size smaller than the rest — Pravilnik čl. 12. Čl. 12 names no position
- PFR returns a ready textual representation "journal" (language by Accept-Language), and always sends it to the tax authority — sources/taxcore-en/Create-Invoice.txt:33,136. POS may print it or a custom design that maps every element — sources/taxcore-en/Mapping.txt:1
- Element map (who creates what): ESIR = start line, cashier/buyer/ESIR/ref rows, type line, items, total, payments, end line; secure element = header, PFR number, counter, QR; PFR = tax table, tax total, PFR time — sources/web/purs-help-anatomija-fiskalnog-racuna.txt
- Samples: guide v1.17 §9 (two columns: ESIR request and textual presentation), pp. 40-52; §9 red text = data not sent to PFR; help "Мапа елемената фискалног рачуна"
- No row, label or sample for the number of another (non-fiscal) document; see other-document-reference.md

## Open
- No explicit rule whether the ESIR may insert its own rows into the journal between start and end lines; čl. 12 allows extra text "on the fiscal receipt" in a smaller font, while the guide treats text after the end line as non-fiscal
- Whether "Документ: ..." below the end line satisfies Pravilnik čl. 11 st. 3
- TaxCore generic protocol has invoiceAdditionalFields.invoiceNote (MaxLength 256, Create-Invoice.txt:630-660; printed on journal stated only for item fields); not found in Serbian sources, support by Serbian PFR unverified
