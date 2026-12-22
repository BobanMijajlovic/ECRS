# Payment types vs buyer identification; buyer bank accounts

- Questions: are "prenos na račun" (WireTransfer) and "platna kartica" allowed/required for JMBG buyers (codes 11/15) and natural persons; is a buyer current-account number needed on any document; corporate card = card or transfer; buyer PIB/JBKJS needed with card or transfer; corporate card for natural persons.
- Checked: 2026-12-14T20:10Z

## Rules
- Payment types are chosen by the means of payment the buyer uses, not by buyer type: Pravilnik 31/21 čl. 6 st. 1 tač. 1-7: готовина, инстант плаћање, платна картица, чек, пренос на рачун ("ако се плаћање врши налогом за уплату или налогом за пренос"), ваучер, друго безготовинско — sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:104-122. Several types per receipt allowed with amounts per type (st. 2, :123-128).
- Nothing in the law, pravilnik or guide v1.17 links a payment type to a buyer ID type (11/15 JMBG, 20 ID card etc.); no document found that forbids or requires WireTransfer/Card for a natural person. Codebook is only an identification list (guide §9.8 pp.52-53).
- API: paymentType enum 0 Other,1 Cash,2 Card,3 Check,4 WireTransfer,5 Voucher,6 MobileMoney; at least one payment per invoice — guide v1.17 p.23 (:813, :835); taxcore-en/Create-Invoice.txt:73-77, 183-231. The payment object has only paymentType and amount: no field for buyer/payer account number.
- No buyer bank account / current-account number anywhere in the request or receipt for any document type (promet, predračun, avans, refundacija). Zakon čl. 5 st. 2 (receipt content) lists buyer only as PIB when the buyer is a legal entity/entrepreneur (tač. 5). Searched sources/*.txt, purs-help-sr, taxcore-en: no hit.
- Refund to buyer by card or other non-cash way: PURS says neither ID card nor JMBG is asked, "довољан број рачуна купца" (the receipt number) suffices for the return of money — obaveze-obveznika-fiskalizacije-2025-01.txt:1170-1180 (Стр. 31). "број рачуна купца" is ambiguous (рачун = bank account or receipt). Wording "у циљу повраћаја новчаних средстава" fits the buyer's account number for the money transfer; either way it is only evidence for the payout: no request field carries it, and the sentence does not say the ESIR enters/prints it. Rechecked 2026-12-14: nothing in Pravilnik, guide v1.17, Create-Invoice or Obaveze requires an account number in the fiscal receipt. Whether it is required at all, and in what form, is not stated.
- Corporate card (čl. 2a Pravilnik 49/22): seller's own instrument, sale receipt is issued with paymentType Vaučer (5) + buyerCostCenterId 50:<card no>, buyerId 10:<PIB> as example (guide §9.4 pp.45-48). It is NOT "platna kartica" (bank card) and NOT prenos na račun; the company pays later by invoice/transfer, which is not retail turnover and gets no receipt. Details: korporacijske-kartice.md, buyer-data-klijenti.md.
- Buyer ID with card/transfer: buyerId is optional on normal sale; mandatory only on Promet/Avans-Refundacija (purs-help-sr/ИД-купца.txt; guide §9.6 p.50). Legal entity/entrepreneur recipient: PIB on receipt by law (čl. 5 st. 2 tač. 5) regardless of payment type; for JBKJS buyer code 12:PIB:JBKJS. Paying by card or transfer does not by itself require buyer ID.
- Corporate card for a natural person: čl. 2a speaks of "прималац" with a written contract; guide says "привредни субјекат". Not settled (see korporacijske-kartice.md Open).

## Practice of other systems (not a rule)
- Not searched.

## Open
- Meaning of "број рачуна купца" (Obaveze Стр. 31): bank account vs receipt number; not defined; not in PURS-QUESTIONS. A min. length (e.g. 18 digits, ADR-0029) is not in any document: our own choice, removable.
- Whether a bank account list per client is needed for fiscal purposes: not required by any fiscal document found; it could only serve non-fiscal needs (invoice/SEF, ugovor). SEF content not checked here.
- Whether PFR/PURS rejects a payment type for a given buyerId type: not in documents; not in PURS-QUESTIONS.
- Natural person with corporate card: not settled.
