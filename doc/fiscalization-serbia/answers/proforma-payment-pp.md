# ПП po predračunu: način plaćanja, zatvaranje РП, ПП vs АП

- Questions: (1) may ПП by predračun be paid cash/card although the predračun was meant for bank transfer; (2) must ESIR do anything with РП after ПП; (3) payment type and deadline ПП vs АП when predračun was paid by transfer
- Checked: 2026-12-13T16:25Z

## Rules
- Payment type is whatever the buyer actually pays with, recorded at the moment of issuing the receipt; nothing ties it to the predračun — Zakon čl. 2 tač. 10 (plaćanje = "у тренутку издавања фискалног рачуна готовином, ... платном картицом, на други безготовински начин"), čl. 5 st. 2 tač. 11; Pravilnik 31/21 čl. 6 st. 1-2 (sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:104-128); Zakon čl. 4 st. 2: every retail turnover is recorded "независно од начина плаћања" (zakon:33)
- Predračun only informs: "се издаје пре оствареног промета ... ради обавештавања купца" — Pravilnik čl. 2 st. 8 tač. 3 (pravilnik:44-47). It has no payment and no tax effect; no rule restricts ПП payment type to the predračun's — grep of Zakon, Pravilnik, Uredba, guide v1.17, obaveze 2025-01, taxcore-en: no hit
- ПП based on predračun data must show the predračun's unique number — Pravilnik čl. 11 st. 1 tač. 4 (pravilnik:200-203); ESIR must support entering the reference (П13, guide v1.17 :863-866, p. 24-25). Guide ref table: ПП -> РП reference otherwise optional (guide:1069)
- Nothing to do with РП after ПП: no rule, guide or TaxCore page requires closing, cancelling or "consuming" a РП; РР is optional, РП/РР "completely optional", no tax effect — taxcore-en/Invoice-and-Transaction-Types.txt:41-44; guide v1.17 sec. 7.4 (:1599-1600) lists РП only as a type sent to SUF. A ПП with reference is enough; РП stays as issued. SUF does not track a РП as open/closed (no field, no status in Create-Invoice.txt)
- Transfer payment: type "пренос на рачун" (WireTransfer) is for payment "налогом за уплату или налогом за пренос" — Pravilnik čl. 6 st. 1 tač. 5 (pravilnik:115-116)
- ПП vs АП when the buyer paid by transfer before: PURS guide for obligors: advance receipt may be issued "најкасније наредног радног дана од дана пријема авансне уплате"; if buyer paid by virman and seller did not see the booking on the bank account the same day, seller must on the next working day issue АП with the payment date (in field "ЕСИР време", may be printed "уплаћено дана") — obaveze-obveznika-fiskalizacije-2025-01.txt:810-818 (Стр. 21). It does not say how the goods/service handed over after that day are recorded beyond the AP -> AP/AR -> ПП chain (:780-797); no text allows ПП for a payment received earlier than that
- Retail scope: turnover outside a retail facility to a legal entity/entrepreneur is not "промет на мало" at all (no fiscal receipt) — Zakon čl. 3 st. 3 (zakon:27). Inside a shop (till) any buyer type is fiscalized — Zakon čl. 3 st. 2

## Practice of other systems (not a rule)
- Not searched.

## Open
- Cash limit between legal entities / AML (Zakon o sprečavanju pranja novca i finansiranju terorizma, cash 15,000 EUR threshold reported to APML; N1 article https://n1info.rs/biznis/kes-banke-uplata-gotovine-limit-zakon/ ): not in the fiscal documents, not verified against the law text, outside fiscal-docs scope; needs a lawyer/accountant
- Whether "isti ili prethodni radni dan -> ПП, inače АП" is allowed: documents say only "najkasnije narednog radnog dana АП"; ПП on the day the payment is already booked is not addressed in any source. Not in PURS-QUESTIONS (candidate new question)
- Whether PFR rejects ПП with payment type different from an earlier РП: no such check documented
