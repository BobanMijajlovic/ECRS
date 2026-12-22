# Payment restriction regime ("Samo gotovina": Kartica, Ček, Instant entered as cash)

- Questions: Is the regime chosen once or changeable (who/when/condition)? Does the guide require ESIR to record/send anything on change? Does PURS check only existence or also behaviour? How do other ESIRs do it?
- Checked: 2026-12-21T22:45Z

## Rules
- Questionnaire v1.17, Part 10 П7 (p. 23-24): ESIR "мора ... према Правилнику ... члан 6, став 2 ... има функцију онемогућавања уноса ова три начина плаћања [Платна картица, Чек, Инстант], које ће у том случају касир уносити као готовину"; marked Обавезно. In that case allowed PaymentType = Other 0, Cash 1, WireTransfer 4, Voucher 5. — sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:805-838
- Same sentence: "На једној инсталацији ЕСИР може да ради искључиво на један од ова два начина везана за типове плаћања." (two modes: all 7 types, or the restricted set) — v1.17.txt:832-835
- Function was added in guide change log SUF-01 13.05.2022 v1.12 — v1.17.txt:82-91
- Legal basis is Pravilnik 31/21 as amended: čl. 6 st. 2 (added by Sl. gl. 57/22) says an ESIR that records food/drink for on-premises consumption (VAT-law sense) or food/drink sold in a bakery, "без обзира на то да ли се преко тог ЕСИР-а евидентира и други промет на мало", "мора ... да има искључиво" options: готовина (cash + instant + card + check), пренос на рачун, ваучер, друго безготовинско. — sources/web/pravilnik-cl6-izmene-50-22-57-22.txt
- So the restricted mode is mandatory by law for that kind of seller (hospitality/bakery), a mode of the device, not a free cashier choice. For other sellers the Pravilnik gives the 7 types (čl. 6 st. 1) and the restriction is not required. The local `sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt` is the base text, without 57/22 (its čl. 6 st. 2 there is the split-payment rule, now st. 3).
- Sl. gl. 50/22 briefly made "gotovina" include instant/card/check for everyone (deleted points 2-4); 57/22 (next day after publication) restored 7 types and moved the collapse to the st. 2 exception. — sources/web/ file above; news: biznis.rs (link below)

## Open (documents do not settle)
- Whether the mode may be changed later, by whom, when (between receipts, after a presek), and under which record: not in guide v1.17, v1.15, Pravilnik, law. "Једна инсталација ... искључиво на један" is the only wording; it neither forbids nor describes a change.
- No requirement that ESIR logs, prints or sends anything on a mode change; PFR has no field/command for it (the mode is invisible to L-PFR: only the PaymentType values in receipts differ). Not in docs.
- Whether the technical review tests only existence or behaviour on change: the questionnaire item П7 is a single Обавезно check of the function (disabled entry of the 3 types; payment types sent limited to 0,1,4,5). Nothing about change testing. Not in docs. Not in PURS-QUESTIONS.md (grep: no entry); candidate new question.
- Safe reading (our inference, not a rule): a change must not happen mid-receipt; a hospitality/bakery seller must never be able to switch it off. Interpreting "one installation = one mode" as "chosen at install, then fixed" is stricter than the text.

## Practice of other systems (not a rule)
- MiniMax (Slovenian/Serbian accounting software): option in fiscal register setup (Šifarnici > Fiskalne blagajne) that disables card/check/instant entry; set per register — https://rs-minimax.knowledgeowl.com/help/pdfexport/id/620a1243e9727eb2437b23e8 (could not read the PDF text, from search summary only; whether it is lockable later unknown)
- biznis.rs on 2022 rule history: https://biznis.rs/vesti/nacin-evidentiranja-prometa-za-vecinu-obveznika-fiskalizacije-vraca-se-na-staro/
