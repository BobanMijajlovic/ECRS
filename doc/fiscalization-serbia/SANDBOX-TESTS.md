# Questions we answer ourselves on the SUF test card

Some questions have no answer in the rules, the guide or the TaxCore pages. We will get a
SUF test card (sandbox environment), so we try each of them there and write the answer here
ourselves. Until a question has a result, the design keeps the assumption written next to it.

The list in [PURS-QUESTIONS.md](PURS-QUESTIONS.md) keeps the numbers. A question that is only
about the law or approval (re-approval, licenses, what PURS testers need) stays there. It is
not here, because the sandbox can't answer it.

## What a sandbox result means

- **Accepted** means the PFR and SUF take the request and sign it. It shows what the system
  allows, not what the law requires. When the answer depends on the law (for example a
  buyer ID the law may require even if the PFR accepts the receipt without one), we keep our
  stricter rule and leave the question open at PURS as well.
- **Refused** gives an error code. We write the code and the text down: the ESIR core must
  map it to a message for the cashier (ADR-0026 rule 8).
- Every test is run on the **L-PFR** with the test card, and where it says so, on the
  **V-PFR** too. The request, the response and the printed receipt go next to the result, as
  in `doc/testovi/` (`*-zahtev.json`, `*-odgovor.json`, `*-stampa.txt`).

## How to write a result

For each question fill in the last three columns: **Result** (accepted / refused + error code,
and what the PFR returned that matters), **Date** and **Decision** (keep the assumption, or
what changes and in which ADR). Then mark the PURS question as answered on the sandbox, or
keep it if the law still has to say.

## Refunds

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 35 | **ПР of a ПП that followed an advance:** the ПР references the ПП and pays back the whole value: the ПП's rest in its payment types, the advance's part in another type (cash, card, wire). Also a ПП paid entirely by the advance (payment 0), refunded in cash. Are payments above the ПП's, of types not on the ПП, accepted? **Cancelling such a ПП** (poništavanje): a ПР with our own PIB copying the ПП (rest's payments + the advance part), then a new correct ПП referencing the same АР with the same advance amount. Are both accepted? | Accepted; a plain ПР, the advance chain untouched (ADR-0025, ADR-0029) | [refundacija/slucaj-2](../testovi/refundacija/slucaj-2/README.md), [slucaj-3](../testovi/refundacija/slucaj-3/README.md) | | | |
| 21 | **ПР to a card or account without `buyerId`.** Accepted, or refused with which code? | We always send `buyerId` (ADR-0025) | [refundacija/rf-04](../testovi/refundacija/rf-04-kupac.md) | | | |
| 20 | **Refund after a tax-rate change:** a ПР with `referentDocumentDT` of a receipt from an older rate group. Do the tax rows of the response use the old rate? Is a label that is no longer in today's group accepted? Only if the sandbox has an older group in `allTaxRates` (check `/api/v3/tax-rates` first) | `referentDocumentDT` always sent; the label from the original line ([answers/refund-after-rate-change.md](answers/refund-after-rate-change.md)) | | | | |
| S1 | **Over-refund:** a ПР with a quantity or an amount above the original, and the sum of several ПР of one ПП above the ПП. Does the PFR or SUF refuse it? (Not documented.) | The core refuses it before the PFR (`REFUND_QTY_OVER_LEFT`) | [refundacija/rf-02](../testovi/refundacija/rf-02-stavke-i-kolicina.md) | | | |
| S2 | **Several ПР of one ПП** referencing the same ПП, and each ПР with its own КР. All accepted? | Yes ([refundacija/slucaj-1](../testovi/refundacija/slucaj-1/README.md)) | [refundacija/rf-05](../testovi/refundacija/rf-05-vise-refundacija.md) | | | |
| 36 | **Cancelling a ПП paid by card:** a ПР of the whole receipt with `buyerId` `10:<our PIB>`, once with the card as payment and once with cash. Both accepted? Then a correct ПП paid by card. **Wrong payment type:** a ПП entered as card though paid cash, cancelled with a ПР carrying card, then a new ПП in cash; and the same with the ПР carrying cash. Which is accepted, and how do the day's totals per type look afterwards? | Payments copied from the original (not decided yet) | | | | |
| 22 | **Cancelling a wrong ПР:** a second ПР with our own PIB as the buyer, referencing the wrong ПР. Accepted? Which reference does the corrected ПР take then? | Not designed yet (cancellation is a separate topic) | | | | |
| 19 | **Exchange:** a ПР without `buyerId` followed by a new ПП, when no money leaves the shop. Accepted without the buyer ID? | Buyer ID always sent | | | | |
| 15 | **Refund or copy on the other PFR:** the original signed on the L-PFR, the ПР (and a КП) on the V-PFR, and back. Needs both PFRs set up | Only the active PFR (ADR-0011) | | | | |
| 17 | **Reprint after a printer failure:** a КП / КР with the original as the reference, right after the original. Accepted, and is it a new document each time? | Yes, each print is a new PFR-signed copy (ADR-0020) | | | | |

## Advances (АП / АР)

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 24 | **Payments on the closing АР and the final ПП:** the АР with which payment type and amount; the ПП with only the rest (and `0` when the advance covers all), or the full amount with the advance as `0 Other`. Which is accepted, and how are they printed? | ADR-0029 | [avansi/](../testovi/avansi/) | | | |
| 25 | **Closing АР without `buyerId`** when the АП had none. Accepted? | ADR-0029 | [avansi/](../testovi/avansi/) | | | |
| 26 | **Partial delivery:** a second АР referencing the first АП, and one referencing the previous АР. Which is accepted? | ADR-0029 | [avansi/](../testovi/avansi/) | | | |
| 27 | **After cancelling a wrong АП** (АР with our own PIB): the next АП or closing АР referencing the cancelling АР, and one referencing the last correct АП. Which is accepted? Also cancelling backwards (2026-12-15): after the last АП is cancelled, a second cancelling АР for the previous АП; which reference does it take? | ADR-0029 | [avansi/](../testovi/avansi/) | | | |
| 28 | **Advance at Ђ, goods at Е:** the АР reverses at Ђ, the ПП charges Е with `Плаћено авансом`. Accepted, and are the tax rows right? | ADR-0029 | [avansi/](../testovi/avansi/) | | | |
| 38 | **Refund of the rest after a partial delivery:** АП 700, then АР 500 + ПП 500 for a delivery; then an АР povraćaj 200 referencing the АП (2026-12-15). Accepted? And referencing the delivery АР instead? | References the АП it refunds (ADR-0029 "Avans refundacija") | [avansi/](../testovi/avansi/) | | | |
| 39 | **Partial refund of an advance:** АП 500 split Ђ 300 + Е 200, then an АР povraćaj 200 referencing the chain's tail, split in the same proportion (Ђ 120 + Е 80); 300 stays. Accepted? And a later closing АР for the rest (2026-12-15)? | Proportional split, reference the tail (ADR-0029 "Refundacija avansa") | [avansi/](../testovi/avansi/) | | | |

## Proforma (РП / РР)

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 29 | **РП and РР with `amount: 0`**, payment type `WireTransfer`. Accepted? What is printed as the payment line? | ADR-0032 | [predracun.md](../testovi/predracun.md) | | | |
| 30 | **АП referencing an РП.** Accepted or refused? | No reference; the predračun number below the end line (ADR-0032) | [predracun.md](../testovi/predracun.md) | | | |
| 31 | **РР without `buyerId`** when the РП had none. Accepted? | ADR-0032 | [predracun.md](../testovi/predracun.md) | | | |
| 37 | **A second ПП referencing the same РП**, after the first ПП on it was cancelled (ПР with our own PIB). Accepted? | Accepted: the correct ПП references the same РП (ADR-0032 "Refund or cancellation of a receipt made from a predračun") | [predracun.md](../testovi/predracun.md) P-42 | | | |

## Articles and tax labels

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 18 | **Scale labels as `gtin`:** an item with an EAN-13 starting with 20–29 sent as `gtin`. Accepted or refused? | Not sent as `gtin` (ADR-0036) | | | | |
| 33 | **The `unit` field:** does `/api/v3/additional-fields` on the sandbox list it? If yes, is an item with `unit` accepted, and is it printed? | The unit only in the name after `/` (ADR-0013) | | | | |
| 34 | **Labels per taxpayer:** with the test card of a company outside VAT, is a receipt with Ђ refused, and with which code? Is a label the taxpayer may not use refused at all? | ADR-0034, ADR-0035 | | | | |
| 52 | **Item and receipt at 0.00:** (1) a ПП with one item at `unitPrice` 0.00 next to paid items; (2) a ПП where every item is 0.00, payment Gotovina 0.00. On the L-PFR and the V-PFR. Accepted or refused, with which code, and how the journal prints the 0.00 lines | Allowed: a discount goes up to 100% (ADR-0012, amendment 2026-12-26) | | | | |
| 54 | **Cash with change:** a ПП of 149,90 paid with (1) `Cash` 149,90, (2) `Cash` 200,00. Does the journal of (2) print „Уплаћено" 200,00 and „Повраћај" 50,10, and is (2) accepted? Then the split case: `Cash` 200 + `Card` 800 on 1.000 sent as typed, and as `Cash` 200 / `Card` 800 with the cash reduced. | We send what stays in the register (ADR-0021, ADR-0027); the PFR prints no Повраћај | | | | |

## Cashier

Added 2027-01-02. Answer so far: [answers/cashier-field.md](answers/cashier-field.md).

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| S16 | **A receipt without `cashier`:** a ПП with the field left out, and one with it empty, on both PFRs. Accepted? Does the journal show an empty `Касир:` line, or no line? | Accepted: the field is optional in Serbia (ADR-0023, login off); we leave it out | | | | |

## Buyer's optional field (`buyerCostCenterId`)

Added 2026-12-15. Rules and codes: [answers/buyer-cost-center-codes-10-11-40.md](answers/buyer-cost-center-codes-10-11-40.md).

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 43 | **Code and tax label:** a ПП with buyer `31:` + `21:123/2026` and a ПП with buyer `10:` + `20:123/2026`, each once with items at Г and once at Ђ. Is any of them refused? Then the same with `30:`–`33:` and items at Ђ | The cashier sets the label; the ESIR doesn't switch it (ADR-0021 "Opciono polje kupca", PLANNING 23a) | | | | |
| 44 | **Which receipt types accept it:** `20:123/2026` with a buyer ID on ПП, ПР, АП, АР, РП and РР. Also once without `buyerId`: refused, and with which code? | Every type accepts it, but only with a buyer ID (ADR-0021, ADR-0025, ADR-0029, ADR-0032) | | | | |
| 45 | **Length:** the code and the number together 15 characters (`20:` + 12), then 16, then 50. Where is the limit, and what is the error code? | 15 (the SUF error table; the API says 50) (ADR-0021) | | | | |
| 46 | **Unknown codes:** `10:099999999`, `11:…`, `40:…` (seen in another ESIR) and `99:…`. Accepted or refused? Is the prefix checked at all? | Not offered (ADR-0021; PLANNING 26a) | | | | |
| 47 | **Poništavanje of a receipt with an optional field:** the original ПП has `31:` + `21:…`. Send the cancelling ПР (`10:<own PIB>`) once without an optional field and once with the original's. Are both accepted? | Without one (ADR-0025 "Poništavanje računa on Prodaja") | | | | |

## L-PFR

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| 13 | **When audit packages may be deleted:** watch the status of a sent package go to 4, and whether a proof of audit follows | LPFR.md | | | | |
| 41 | **When the PIN is asked again:** take the card out and put it back; restart the L-PFR; leave it idle for hours. Does `/status` show `isPinRequired`, and does the next invoice return `1500`? Is there any time limit on an entered PIN? | Only after a restart or the card taken out (ADR-0037) | | | | |
| 42 | **One card for both PFRs:** with the same test card, sign on the L-PFR and use its certificate (PKI applet, same PIN) as the client certificate for the V-PFR. Accepted, or does the V-PFR need its own `.pfx` or card? | Separate `.pfx` for the V-PFR (ADR-0011) | | | | |
| 40 | **Wrong PIN tries before the lock:** type a wrong PIN and count the `2100` answers until `2110`. Does a correct PIN in between reset the count? **Run last, on a card we can lose:** `2110` locks it for good | The number isn't shown to the cashier (ADR-0037) | | | | |

## Unsent receipts, the card limit and switching PFR

Added 2026-12-17. Reminder: none of these is tested yet, and the design rests on the
assumptions below until each has a result. Answers so far:
[answers/switching-lpfr-vpfr-conditions.md](answers/switching-lpfr-vpfr-conditions.md),
[answers/unsent-receipts-after-5-days.md](answers/unsent-receipts-after-5-days.md),
[answers/secure-element-limit-75-100.md](answers/secure-element-limit-75-100.md).

| # | What we try | Our assumption until then | Test case | Result | Date | Decision |
|---|---|---|---|---|---|---|
| S3 | **The limit's value:** read `sum` and `limit` of the test card (Amount Status, or the `audit-proof` request). Sign a ПП and a ПР offline and read again: does a refund raise or lower the sum? | Sales and refunds both raise it; the value is set by PURS per card | | | | |
| S4 | **75% of the limit:** sign offline until the sum passes 75%. Does `/status` show `auditRequired` and `1400`? Are receipts still signed? | A warning only; receipts go on | | | | |
| S5 | **100% of the limit:** go on offline until `2210`. Is every receipt kind refused (ПП, ПР, КП, АП, РП, training)? **Only on a card we can unlock by an audit** | Nothing is signed until the audit ends | | | | |
| S6 | **When the counter clears:** after `1400` and again after `2210`, go online; once more with a local audit (USB). Do `1400` / `2210` go away when the packages are sent, or only when the proof of audit reaches the card? Is the sum back at 0? How long does it take? | Cleared by the proof of audit, not by sending alone (LPFR.md) | | | | |
| S7 | **Regular sending keeps the sum low:** with the L-PFR online, sign receipts through a day and read `sum` after each audit. Does it stay near 0? | Yes: the limit is reached only while packages don't leave | | | | |
| S8 | **Packages older than 5 days:** sign offline, keep the L-PFR offline for more than 5 days, then go online. Are the packages accepted (status 4), refused, or answered with status 75 (signed too far in the past)? | Accepted late; nothing is blocked | | | | |
| S9 | **Switching with unsent receipts:** sign offline on the L-PFR, then switch to the V-PFR and issue receipts there. Do the L-PFR's packages still leave by themselves once it is online? Is any receipt doubled at SUF? | The L-PFR sends its own; the V-PFR can't send them; switching is allowed at any time | | | | |
| S11 | **The card's expiry date:** read the test card's certificate (PKI applet by PKCS#11 with the PIN, or Export Certificate APDU) and take its end date. Can our L-PFR read it without the PIN? How long is the test card valid? The same from the V-PFR's `.pfx` | Read by our L-PFR from the certificate; no API field has it ([answers/card-expiry-date.md](answers/card-expiry-date.md), ADR-0028) | | | | |
| S12 | **Checking the `.pfx` without its password:** with the test certificate, can we tell a well-formed `.pfx` from any other file before the password is typed? What can be read without it (nothing of the firm, PIB, expiry)? Try a renamed picture, a cut-off `.pfx` and a `.pfx` of another firm | Only the package's form without the password; firm, PIB and expiry after it (ADR-0011) | | | | |
| S13 | **Wrong PAK on the V-PFR:** send a request with a wrong PAK, several times. Which code and text come back? Does the V-PFR itself block the certificate or the PAK after some tries, and for how long? | Refused each time, no block on PURS's side; our own lock after 5 tries (ADR-0011) | | | | |
| S14 | **A certificate the V-PFR no longer accepts, and other V-PFR failures:** what comes back with an expired or revoked certificate (is the connection refused, or is there an answer with a code)? Which HTTP statuses and texts does the V-PFR return when it is down or overloaded? Write down every answer that is not `0000`, `2310` or `2800`–`2808` | Connection refused for the certificate; an HTTP status for the rest (ADR-0011, the V-PFR error table) | | | | |
| S15 | **Training receipts (ОП, ОР):** issue several offline and watch the card limit: do they add to the sum that leads to `1400` / `2210`? Does the answer carry a verification URL (a QR to print)? Which counter do they take? Is there any difference on the V-PFR? | They are signed and audited like the others; the limit and the QR are not in the documents (answers/training-obuka.md) | | | | |
| S10 | **V-PFR while the card is locked:** at `2210` on the L-PFR, issue receipts on the V-PFR. Accepted? | Yes: the V-PFR has no card limit | | | | |
