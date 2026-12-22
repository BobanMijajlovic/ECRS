# Questions for PURS

Every open question we need PURS to answer, in one place. Ask them before the first
application. The most important ones are first, because they decide the plan.

The questions the SUF test card can answer (what the PFR accepts or refuses) are also in
[SANDBOX-TESTS.md](SANDBOX-TESTS.md), where we write our own results.

## Before building

| # | Question | Why it matters | Where |
|---|---|---|---|
| 1 | **Our ESIR is a core service plus a separate UI app.** Is a UI release that changes no required function and not the receipt free of re-approval (§7.9), with the ESIR number staying the core's version? And when a UI release does change a required function, does the re-approval go by the UI's own version, or must the ESIR number change too? | Decides which UI releases wait for PURS. The UI stays separate either way | ADR-0020 |
| 2 | **Is L-PFR Monitor part of the approved L-PFR?** It is the L-PFR's screen (5 П14), in a separate package | If yes, a Monitor update also needs approval | ADR-0015 |
| 3 | **Does a fix that changes neither functionality nor the receipt need re-approval?** Uredba 32/21 čl. 9 says a new application is needed "у случају промена" on an approved element, for each element the change affects, without exceptions | How often we can release the certified parts | ADR-0016 |
| 4 | **One installer with two approved products** (L-PFR and ESIR) and our UI, each a separate package with its own version. Acceptable? | How we deliver | ADR-0020 |

## Licenses

| # | Question | Where |
|---|---|---|
| 5 | May an approved L-PFR or ESIR stop issuing receipts because our license expired, while still answering status and keeping the audit? | ADR-0018 |
| 6 | Is `2400` the right status for "not activated" or "license stopped" on `/api/v3`? | ADR-0018 |
| 7 | What do PURS testers need from us to test (license keys, test licenses)? | ADR-0018 |

## L-PFR

| # | Question | Where |
|---|---|---|
| 8 | Is an external Bluetooth card reader accepted? | LPFR.md |
| 9 | Do PURS cards break out to SIM size? | LPFR.md |
| 10 | The official offline limits. (The exact text of Art. 6 is now verified, see ADR-0011.) | ADR-0011 |
| 11 | When a PC breaks, may its unsent audit packages be imported on the new PC? | ADR-0018 |
| 13 | When are audit packages deleted: at status 4 (TaxCore page) or only after a proof of audit? Also confirm on the sandbox | LPFR.md |
| 14 | May our backend hold copies of unsent audit packages (already encrypted for SUF, so we can't read them) as a backup while SUF is unreachable, and may they be sent to SUF later from a new device with the same card, or through TAP? | ADR-0015 |
| 38 | **Can the ESIR's display stand in for the L-PFR's own interface?** Items 5, 10 П14 and 16 П9 of the questionnaire require the L-PFR to show its status, card and errors through its own user interface. We build L-PFR Monitor (Windows, Linux) and a notification plus screen in the Android app, and our ESIR mirrors `/status` as well. Is a software L-PFR whose state is shown only by the ESIR (no screen or notification of its own) acceptable? Until answered: Monitor is part of the L-PFR product ([answers/lpfr-status-display.md](answers/lpfr-status-display.md)) | ADR-0015, ADR-0020 |
## ESIR

| # | Question | Where |
|---|---|---|
| 15 | With both an L-PFR and the V-PFR set up, may a refund or a copy be issued on the other PFR than the original receipt? | ADR-0011 |
| 16 | May a receipt be issued without a cashier confirming it (a webshop order)? | ADR-0019 |
| 17 | A receipt was issued but the printer failed. TaxCore says to issue a copy through the PFR. Confirm that for Serbia the reprint is a Копија (КП/КР) with the original as the reference, and that the electronic receipt (QR on the display) is enough until it prints | ADR-0020 |
| 18 | Scale labels (EAN-13 starting with 20–29, with a weight or price inside): should they be sent to the PFR as `gtin`, or not, because they aren't globally unique? Our assumption: not, and neither is a shop's own barcode starting with 20–29 | ADR-0008, ADR-0036 |
| 19 | **Exchange of goods** (Pravilnik čl. 3 st. 3): our assumption is a ПР for the returned goods, paid back with the original's payment type (with a КР if cash), then a new ПП for the new goods. Is that right, and must the buyer's ID be on the ПР when no money leaves the shop? | ADR-0025 |
| 20 | **Refund of a receipt issued before a tax-rate change:** which label and rate does the ПР carry? | ADR-0025 |
| 21 | **Buyer ID on a refund to a card or account.** PURS's guide *Обавезе обвезника фискализације* (Jan 2025, p. 31) says that for money returned to a card or another non-cash way, no ID document is required, the buyer's account number is enough. Does the PFR then accept a ПР without `buyerId`, or what goes in it? | ADR-0025 |
| 22 | **Cancelling a wrong refund.** The same guide (p. 26) says a wrong АР/ПР to a natural person is cancelled by issuing another АР/ПР with our own PIB and the wrong one as the reference, then the correct refund. A refund cancelling a refund reads oddly: is that the procedure, and which receipt does the second one reference? | ADR-0025 |
| 23 | **Audit packages of a replaced card.** The guide (10 П22) says the L-PFR keeps sending them after a card change. Does SUF accept them over the token of the new card (same PIB, same premises), or of a card of another premises? When the old card is lost, is the local audit uploaded through the portal the way, and is any proof needed? | ADR-0028 |
| 32 | **The article code on the receipt.** Zakon o fiskalizaciji čl. 5 t. 6 lists among what a receipt must contain „назив, **шифру уколико је обвезник фискализације користи за означавање добра**, односно услуге, количину, јединицу мере…“. The PFR item has only `name` and `gtin`, and the guide's receipt layout (v1.17 p. 26–28) shows no code, only the optional GTIN. If a shop uses PLU codes on its till: must the PLU be on the receipt? If yes, inside the name sent to the PFR (`1001 Hleb beli /kom`), or only on our print? Is a GTIN sent as `gtin` enough when the article has one? | ADR-0013, ADR-0034 |
| 33 | **The unit of measure as a separate field.** TaxCore has an optional item field `unit` (`itemAdditionalFields`, at most 5 characters), switched on per environment (`/api/v3/additional-fields`). Does Serbia's environment use it? Until answered, the unit goes only into the name after `/` (guide v1.17 Deo 12 П8, p. 26), and an article may have none (ADR-0013) | ADR-0013, ADR-0034 |
| 34 | **Tax labels per taxpayer.** `/status` and `/tax-rates` return one set of labels for the whole environment (Ђ, Е, Г, А…), and the guide v1.17 Deo 12 П1 (p. 25) says the ESIR uses only the rates the PFR returns. Nothing ties a label to a PIB or to VAT status. Does the PFR or TaxCore give a taxpayer only the labels it may use (e.g. only А to a company outside VAT, Ђ/Е/Г to a VAT payer)? Does it refuse a label that exists but the taxpayer may not use, and with which error (only 2310 for an unknown label is documented)? Until answered nothing is set; the ESIR keeps an allowed flag per label and how it is set is decided later (PLANNING 24) | ADR-0012, ADR-0034, ADR-0035 |
| 39 | **Changing the payment-restriction mode** (guide v1.17 10 П7, Pravilnik čl. 6 st. 2 as of 57/22). The guide says one installation works in exactly one of the two modes (all seven payment types, or card, cheque and instant entered as cash), and the Pravilnik makes the restricted mode mandatory for food and drink served on the premises and for bakeries. Nothing says whether the mode may change after installation. May a manager switch it later (between receipts, logged), or must it be fixed at installation? Our design: a manager setting, changed only with an empty receipt, logged ([answers/payment-restriction-cash-only-regime.md](answers/payment-restriction-cash-only-regime.md)) It decides whether the Kasa setting may be a switch or must be locked after the first receipt | ADR Kasa (Z2), ADR-0021 |
| 40 | **Electronic-only receipt at a physical point of sale when the buyer asks for it.** Pravilnik 31/21 čl. 13 st. 1 says the receipt is issued in printed form, st. 2 allows electronic-only for internet-only retail and vending; a Ministry of Finance opinion (July 2024, secondary sources) says a loyalty app or an e-mail request does not remove the paper. Fuel stations are said to skip the paper for customers with a digital-receipt profile. Is there any basis (a later amendment of čl. 13, an opinion) for electronic-only issue in a shop with the buyer's recorded consent, and what exactly must be recorded? Also: may the electronic copy go by SMS, Viber or WhatsApp as guide v1.17 list item 15 suggests ("е-пошта, СМС, апликације за дописивање"), and must it carry the whole receipt (PDF or image) or is the verification hyperlink enough? Re-checked 2026-12-22 (čl. 13 consolidated to 49/22): no change. Our choice until answered (user, 2026-12-22): an electronic receipt is not printed, consent = the client's switch `Šalji račune mejlom` ([answers/receipt-by-email.md](answers/receipt-by-email.md)) | ADR-0021, ADR-0020 |

## Advances (АП / АР)

| # | Question | Why it matters | Where |
|---|---|---|---|
| 24 | **Payments on advance receipts.** The closing АР moves no money, but every receipt needs a payment: which payment type and amount does it carry? On the final ПП, is the payment only the remainder the customer pays now (so the payments are less than the total, and `0` when the advance covers everything), or the full amount with the advance part as `0 Other`? | What we send on every closing, and how the money lines look on SUF | ADR-0029 |
| 25 | **Buyer ID on a closing АР** that is not given to the buyer: required, as on every refund? If yes, whose: the buyer's document, or may it be left out when the АП had none? | Whether the cashier must ask for an ID document at every closing | ADR-0029 |
| 26 | **Partial delivery** (guide v1.17 p. 42): the guide says several АР reference "the same АП"; PURS help "Референтни број" (case 4, `АП < АР1 < АР2 < ПП`) says each references the previous receipt. Which one? And is "Промет Рефундација" on p. 42 meant to be "Аванс Рефундација"? | The reference on every second and later delivery | ADR-0029 |
| 27 | **Cancelling a wrong АП inside a chain** (АР with our own PIB): which receipt does the next АП or the closing АР reference afterwards, the cancelling АР or the last correct АП? | How a chain continues after a correction | ADR-0029 |
| 28 | **Tax rate of the advance vs the goods:** an advance received at Ђ, goods finally delivered at Е. Our reading: the АР reverses the advance at Ђ and the ПП charges Е, with "плаћено авансом" across rates. Correct? | Whether the core may use an advance for goods at another rate | ADR-0029 |

## Proforma (РП)

| # | Question | Why it matters | Where |
|---|---|---|---|
| 29 | **Payment on an РП and an РР.** Every invoice needs a payment element, but nobody pays a predračun or its cancellation. Is `amount: 0` accepted, and which payment type is expected (we send `WireTransfer`)? | What the PFR prints as the payment line on every predračun | ADR-0032 |
| 30 | **АП made from a predračun.** Pravilnik 31/21 čl. 11 t. 5 says the АП shows the reference to the predračun; the help page "Референтни број" marks АП → РП as not allowed. Which applies? Until answered we send no reference and print the predračun number below the end line | Whether the АП carries `referentDocumentNumber` | ADR-0032 |
| 31 | **РР when a predračun is cancelled.** We issue an РР referencing the РП on every Otkaži (ADR-0032). Must the РР carry a buyer ID when the РП had none? Must it be given to the buyer, or is it enough electronically (we print it only on request, as a predračun is a fiscal document, not a fiscal receipt, Pravilnik čl. 2 and čl. 13)? | Whether Otkaži asks for a document, and whether it prints | ADR-0032 |
| 35 | **Refund of a ПП that followed an advance.** The ПП carries the goods at full price, but its payments are only the rest paid on it (the advance is below the end line, `Плаћено авансом`). When the buyer returns those goods, our ПР references the ПП, carries the goods at full price, and pays back the whole value: the rest in the ПП's payment types, the advance's part in any type the shop chooses (cash, card, wire). The advance chain (АП, closing АР) is not touched. Is such a ПР, with payments larger than those on the ПП and of other types, accepted and correct? | Whether the refund of a delivered advance needs anything beyond a plain ПР | ADR-0025, ADR-0029 |
| 36 | **Cancelling a wrong receipt (poništavanje) paid by card.** The cancelling ПР carries our own PIB as the buyer (guide v1.17 §9.3), so no money goes to the buyer. Which payment type and amount does it carry: the original's (card), or cash as in the guide's sample? If the money must really go back and can't go back to the card, is a cancellation with another payment type accepted and correct, or is that then an ordinary refund with the buyer's ID? **And when the error is the payment type itself** (the buyer paid cash, the cashier entered card): is that a cancellable error (guide §9.3 names no error types; TaxCore's help says to cancel only when no payment was received, otherwise refund), and does the cancelling ПР carry the wrong type (card, as on the original) or the real one (cash)? ([answers/wrong-payment-type-correction.md](answers/wrong-payment-type-correction.md)) | Whether poništavanje of a card receipt needs a card transaction or anything beyond a plain ПР | ADR-0025 |
| 37 | **How long the technical review takes, and test to production.** We plan to start selling soon after a launch for service partners (spring 2027). How long does the technical review of an ESIR (Napredni) and an L-PFR usually take from the request, and can both run at once? When a till that ran on the sandbox with a test card gets a production card, may the same installation stay (articles, settings), with the sandbox journal kept apart, or is a clean install expected? ([answers/approval-before-sale.md](answers/approval-before-sale.md), [answers/test-to-production-same-install.md](answers/test-to-production-same-install.md)) | The date of the approval request; whether demo tills can move to production | ADR-0017, ADR-0018, PLANNING 49 |
