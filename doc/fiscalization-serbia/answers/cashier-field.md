# Cashier field on the receipt (Касир)

- Questions: Is cashier required/optional; ID, name or either; max length; must ESIR keep a cashier ID/register; what is "10:" JBKJS in the cashier field.
- Questions: May the shop work without cashiers: no login, no cashier on the receipt or in the request to the PFR?
- Checked: 2027-01-02T10:04Z

## Rules
- Law čl. 5 st. 2 tač. 1-16, the mandatory receipt data: no cashier among them — sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt:39-55. The fine for a receipt without mandatory data covers only that list (čl. 15 st. 1 tač. 2) — same:127
- The 2026 amendment (bill behind Sl. glasnik RS 80/26) changes only čl. 12, not čl. 5 — sources/web/zakon-o-fiskalizaciji-predlog-izmene-2026.txt
- Pravilnik 31/21 and uredba 32/21: no cashier field, cashier ID, register of cashiers or login (grep касир, оператер, запослен).
- API field `cashier`: optional, string, Unicode, MaxLength 50. "Cashier's identification." Mandatory only for Fiji, Samoa, Vanuatu, not Serbia — sources/taxcore-en/Create-Invoice.txt:79-83, 217
- TaxCore: mandatory only where local regulations mandate it, "Otherwise, it is optional information" — sources/web/taxcore-Anatomy-of-a-Fiscal-Receipt.txt:20
- PURS help: "Идентификација касира није обавезна информација у свакој пореској јурисдикцији. Међутим, чак и ако није обавезна, порески обвезник је и даље може користити за личну евиденцију." It doesn't name Serbia — sources/purs-help-sr/Идентификација-касира.txt:2 (page re-read online, unchanged)
- Guide v1.17 item 16: "примена свих елемената рачуна обавезна осим опционих"; П3 asks "Да ли рачун приказује идентификацију касира?", example "Kасир: Јован". П3 doesn't say whether it is optional. A name or an identifier is accepted, no format prescribed — sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:992-1028 (guide p. 25 of 54)
- So the ESIR must be able to send and print the cashier (approval). The manual ESIR test checks it: "Визуелно проверите да ли је идентификација касира присутна, да ли се примењују закони из јурисдикције" — sources/web/purs-help-esir-manual-testing.txt:113
- The user manual for the approval must cover "именовање касира" — sources/web/purs-help-approval-pages.txt:141
- Code "10:" in the cashier field, "10: ЈБКЈС продавца": seller is a public funds user; the field then carries `10:<JBKJS>` — sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt:2583-2586 (guide p. 54; added in v1.11, :76). It belongs to the seller, not to a person.
- No document requires a cashier login or PIN in the ESIR, or a record of who issued a receipt. The PIN the rules know is the smart card's.

## Practice of other systems (not a rule)
- Tezga API: `kasir` left out becomes the company name — https://tezgafiskal.com/api/openapi.json
- Interpos API: `cashier` optional, a cashier's or the shop's name — https://interpos.rs/api/
- Teron: "Automatsko logovanje" skips the login when there is one seller; what it prints isn't stated — https://doc.teron.rs/maloprodaja.html

## Open
- No Serbian document says in so many words that the cashier may be left out; it follows from čl. 5 and the optional API field. Not in PURS-QUESTIONS.md (16 is near: a receipt without a cashier confirming it).
- With no cashier: leave out the `Касир:` line, or print it empty? Not prescribed. Test on the SUF test card that the PFR accepts a request without `cashier`, and see how its journal shows the row.
