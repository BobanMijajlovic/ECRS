# Fiscal receipt and reports by e-mail

- Questions: May ESIR deliver the fiscal receipt by e-mail (form, buyer consent)? May reports be sent by e-mail?
- Questions: May a shop/fuel station issue ONLY an electronic receipt (no paper) when the buyer chose digital receipt (loyalty profile, e-mail)?
- Questions: Which channels (e-mail, SMS, Viber, WhatsApp, link/QR), which content, consent, storing contacts? Is a digital-only receipt allowed in a shop (re-check 2026-12-22)?
- Questions: may the stored original be e-mailed later from the journal (first time or again), or must it be a КП/КР? Is a resend a second "примерак"? May a copy go only electronically? What do the manual tests require? How do other ESIRs send (own SMTP or vendor server, resend)?
- Checked: 2026-12-24T21:35Z (first version 2026-12-16)

## Rules
- Receipt may be issued in electronic form; then it shows a verification hyperlink instead of QR — Zakon čl. 5 st. 2 tač. 15 (zakon:54); Pravilnik 31/21 (pravilnik:168-170)
- Default is the printed receipt with QR code: "Фискални рачун се издаје купцу ... у штампаној форми" — Pravilnik 31/21 (pravilnik:232-234); obaveze-obveznika (obaveze:317)
- Electronic form only: (a) retail sold exclusively over the internet, (b) vending/self-service machines "може да омогући" electronic form with hyperlink (permanent internet) — Pravilnik 31/21 (pravilnik:234-236); obaveze (obaveze:320-326)
- Guide checklist item 15 "Достављање фискалног рачуна": paper, electronic form "(е-пошта, СМС, апликације за дописивање или неки други облик)", multi-choice; ESIR declares what it supports — guide v1.17 §7.4.2 (txt:990)
- ESIR must issue the receipt in electronic form and print it (item П10, Obavezno) — guide §7.4.2 (txt:854)
- Receipt is one copy; content is the same regardless of the way of issue — Pravilnik 31/21 (pravilnik:238-240)
- Form of the e-mail attachment (PDF, image, link, journal text): not prescribed, only the hyperlink must be on the receipt.
- Buyer consent: no document requires or mentions it.
- Reports (Presek stanja, periodic report) by e-mail: not regulated by the fiscal docs; they are no fiscal receipts.

- CONFIRMED TEXT (consolidated Pravilnik 31/21, 99/21, 10/22, 49/22; sources/web/pravilnik-31-21-preciscen-49-22-cl13.txt), Član 13: st. 1 "Обвезник фискализације, преко електронског фискалног уређаја, фискални рачун идаје купцу ... у штампаној форми, а која омогућава проверу ..."; st. 2 "Обвезник фискализације може фискални рачун из става 1. овог члана доставити електронским путем, искључиво уз сагласност купца добара, односно корисника услуге."; st. 3 exception only for retail "искључиво путем интернета" (electronic form); st. 4 vending machines may additionally issue electronic form with hyperlink; st. 5 one copy. Applies from 2021-11-01 (čl. 14). The local sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt is the ORIGINAL text without st. 2 - stale.
- So in an ordinary shop (not internet-only): paper is mandatory; electronic delivery is only an addition, only with the buyer's consent. A digital-only receipt chosen by the buyer or a stored customer setting is not allowed by čl. 13. Gas stations: no special rule found; same čl. 13 (pumps are not "самонаплатни уређаји - аутомати" unless self-service vending).
- Channels: the text says only "електронским путем"; guide checklist lists "е-пошта, СМС, апликације за дописивање или неки други облик" (v1.17 §7.4.2 item 15). So e-mail, SMS, Viber/WhatsApp are all permitted as channels for the additional copy. Content: not prescribed beyond "подаци на фискалном рачуну ... једном примерку, исти без обзира на начин" (čl. 13 st. 5-6) and the verification hyperlink for electronic form (Zakon čl. 5 st. 2 tač. 15). PDF/image identical to the receipt is the safe reading.
- Not found anywhere: rule on storing e-mail/phone, on sending to a "neku od postojećih adresa" (e.g. taxpayer's own address) - the consent in st. 2 is the buyer's, so sending to the shop's own address does not satisfy it; no source says it does.
- Law 80/2026 (adopted 2026-08-31, in force 2026-09-08) changes only čl. 12 (QR misuse ban), not receipt form; no Pravilnik amendment after 49/22 found for čl. 13; NALED proposal (e-only retail) not adopted as far as found. Details: sources/web/secondary-papirni-racun-maloprodaja.txt.
- Physical retail: paper at the point of sale is mandatory; e-mail/electronic copy only in addition and only with the buyer's prior consent — Ministry of Finance opinion, July 2024, as reported by https://biznis.rs/preduzetnik/porezi/do-kada-ce-se-u-maloprodaji-izdavati-papirni-fiskalni-racuni/ and https://www.paragraf.rs/dnevne-vesti/261126/261126-vest8.html (secondary; opinion number not given). Paragraf quotes Pravilnik čl. 13 st. 2 as "може ... доставити електронским путем, искључиво уз сагласност купца" — this text is NOT in our saved 31/21 file (pravilnik:227-240), so it comes from a later amendment we have not saved.
- No document found allows skipping print at a physical point of sale because the buyer chose it; loyalty profile / app choice is not a legal basis.
- Change proposed (Siva knjiga/NALED, art. 13: e-only in retail), reported 2025-06-12 and 2026-07-10; adoption not confirmed. PURS tehnicki-vodic page has nothing on it.

## Later sending from the journal (checked 2026-12-24)
- Čl. 13 st. 2 lets the receipt "из става 1." be delivered electronically with the buyer's consent; it names no moment - neither allows nor bans later sending (sources/web/pravilnik-31-21-preciscen-49-22-cl13.txt)
- "Фискални рачун се купцу ... издаје у једном примерку" (čl. 13 st. 5). No document says whether a resend of the same file/link is a second example. No rule says every later hand-over must be a Копија.
- Copy = copy of a Promet or Advance receipt, issued at the same time or "издаје, односно преузима накнадно, за потребе обвезника ... или купца" - Pravilnik čl. 2 st. 5. It is not a fiscal receipt (čl. 2 st. 4), so čl. 13 (paper, consent, one example) is about the receipt, not the copy; no rule requires a copy to be printed or bans e-only copy (inference). КР: buyer signs a printed copy after a cash refund (copy-receipt-kp.md).
- No copy of a predračun exists (čl. 2 st. 5; proforma-rp.md).
- PURS manual test "Електронска достава фискалних рачуна": where printing and handing over is not an option (online sales etc.), "ЕСИР мора да подржава електронску доставу за све врсте фискалних рачуна које подржава"; steps "Издајте рачун. Пошаљите рачун на важећи комуникациони канал" (all channels if several). Only send-after-issue is tested; later resend is not mentioned (sources/web/purs-help-esir-manual-testing.txt:395-412)

## Practice of other systems (not a rule)
- Teron: after fiscalization the arrow next to Print offers "Pošalji na e-mail"; in Transakcije "Kopija na e-mail" issues a NEW copy and sends it; report "Računi na e-mail" logs address and status. Sender/SMTP not stated - https://doc.teron.rs/maloprodaja.html
- NetRačuni: a receipt can be e-mailed from the system only once; reply-to address is user-set - https://netracuni.com/register-help
- SmartPos, IntelliPos: the user enters own SMTP server settings (from search excerpts, PDFs not read directly) - https://v2.smart-pos.rs/pdf/SmartPos_Napredni-Korisnicka_dokumentacija.pdf , https://www.intellipos.rs/docs/IntelliPos%20-%20Korisnicka%20dokumentacija.pdf
- Calculus: e-mail from receipt details, address typed twice; original/copy and sender not stated - https://esir.calculus-portal.rs/esf.html
- Sparkom web-shop product e-mails the PDF automatically; sender not stated - https://sparkom.net/softver-koji-automatizuje-vasu-internet-prodaju
- Galeb, SellPos: nothing found.
- Not verified: NIS/MOL/OMV/Lidl/Maxi e-only claims not found in any source; the Ministry opinion explicitly covers loyalty-programme buyers (biznis.rs link above).

## Open
- Later e-mailing of the stored original (first time or resend) without a new copy: not settled; not yet in PURS-QUESTIONS (related 17, 40).
- Consolidated text read only up to 49/22 (mirror, not PIS itself); amendments after 2022 not found, not excluded. Law 80/26 text itself not read, only KPMG summary and the draft 2591-26.
- Whether a "digital receipt" mode for loyalty/registered customers can be reconciled: only as an addition to paper. Candidate PURS question (not in PURS-QUESTIONS yet).
- Does e-mail in addition to the paper receipt in ordinary shop retail satisfy "u štampanoj formi"? Documents: paper is mandatory for shops, e-mail is additional. Not an open PURS question yet.
- Personal data (buyer e-mail) is a ZZPL question, outside the fiscal docs.
