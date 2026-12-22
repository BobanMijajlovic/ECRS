# Is each receipt correct under the rules

Every receipt the ESIR issues is checked against the rules below, in every test that issues
one. The test does not need the paper: each rule is checked at the step where it can go
wrong (the steps are in [stampa.md](stampa.md)):

| Step | What | |
|---|---|---|
| 1 | request to the PFR | `*-zahtev.json` |
| 2 | PFR response and its `journal` (the fiscal part as text) | `*-odgovor.json` |
| 3 | print model built by the ESIR core | `*-stampa.txt` |
| 4 | bytes to the printer, through the test transport | decoded to text or PNG |
| 5 | QR read back, SUF verification page | sandbox |

Sources: technical guide v1.17 for the ESIR review: its checklist, cited as "check. 16 П*n*"
(16 = the receipt text, 9 = forbidden functions, 10 = operations, 12 = tax rates), and its
sections, cited as "guide §9.6"; PURS help pages (Референтни број, ИД купца, ЕСИР број,
ЕСИР време), *Обавезе обвезника фискализације* (Feb 2026, pp. 20–21), the Law čl. 7. Local
copies: [../fiscalization-serbia/sources/](../fiscalization-serbia/sources/).

## Every document kind and its rules

Every test that issues a document runs this check on it: rules A plus the rules of its kind,
at the steps above. A scenario that issues a kind with no row here is not complete.

| Kind | Rules | Where it is issued |
|---|---|---|
| ПП, plain sale | A | [prodaja/](prodaja/README.md) |
| ПП after an advance | A, S | [avansi/](avansi/README.md) |
| ПР | A, F | [refundacija/](refundacija/README.md) |
| КП | A, K | [racuni/](racuni/README.md) R-02 |
| КР | A, K, C | [avansi/](avansi/README.md), [refundacija/](refundacija/README.md) |
| АП | A, P | [avansi/](avansi/README.md) |
| АР | A, R (closing: A2–A9, A13–A15, R1–R3, R5) | [avansi/](avansi/README.md) |
| РП | [predracun.md](predracun.md) | [predracun.md](predracun.md) |
| РР | no rules yet (ADR-0032: Otkaži issues an РР referencing the РП) | [predracun.md](predracun.md) |
| ОП, ОР | no rules yet (ADR-0038: `invoiceType` 3, `ОБУКА`, `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`) | no scenario yet |

## A. Every receipt

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| A1 | Starts with `ФИСКАЛНИ РАЧУН` | check. 16 П1 | 3, 4 | the first line of the fiscal part |
| A2 | Issuer header exactly as the PFR returned it: ПИБ, Обвезник, Место продаје, Адреса, Град | check. 16 П2; check. 9 П3 | 2→3 | character by character against the `journal` |
| A3 | `Касир:` | check. 16 П3 | 1, 3 | the logged-in cashier (ADR-0023) |
| A4 | `ЕСИР број:` on every receipt, approval ID / software version | check. 16 П5; help ЕСИР број | 1, 3 | request `invoiceNumber` = `123/1.0` (our approval and version), printed the same |
| A5 | Kind and transaction, e.g. `АВАНС - ПРОДАЈА` | check. 16 П7; *Обавезе* p. 20 | 1, 2, 3 | `invoiceType` / `transactionType` and the printed line match |
| A6 | Items: name, label, unit price, quantity, total; a name with a unit as `Назив /кг` | check. 16 П8 | 1, 3 | every item of the request on the print |
| A7 | Total, paid per payment type, change, tax per label and total tax, all from the PFR | check. 16 П9 | 2→3 | the print equals the response, no number computed by us |
| A8 | Tax labels and rates only those the PFR gave | check. 12 П1, П2, П6 | 1 | every label in the request is in `/status` `currentTaxRates` |
| A9 | `ПФР време`, `ПФР бр. рачуна`, `Бројач рачуна` | check. 16 П11 | 2→3 | the response's `sdcDateTime`, `invoiceNumber`, `invoiceCounter` |
| A10 | A QR code that leads to this receipt, square, 40–50 mm | check. 16 П12 | 4, 5 | decoded = `verificationUrl`; size 320–400 dots at 203 dpi (8 dots per mm) |
| A11 | Ends with `КРАЈ ФИСКАЛНОГ РАЧУНА`; what is below is not fiscal | check. 16 П13 | 3 | the end line; nothing below it repeats fiscal data |
| A12 | The fiscal part is the PFR's `journal`, nothing left out or changed | check. 9 П2, П3 | 2→3 | equal character by character |
| A13 | No receipt without the PFR's answer | check. 9 П1 | fault test | PFR down or `1300`/`1500`: no print, no record as issued |
| A14 | The receipt also exists electronically | check. 10 П10; ADR-0011 | 2 | stored response and journal text in the ESIR's journal |
| A15 | Buyer ID printed when sent, in codebook form `10:…`, `20:…` | check. 16 П4; help ИД купца | 1, 3 | `ИД купца:` line equals `buyerId` |

## P. Аванс Продаја (АП)

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| P1 | Advance items with a price the cashier sets: `10: Аванс (Ђ)` … `13: Аванс (А)` | *Обавезе* p. 20 and table 1 | 1 | item names and labels |
| P2 | First АП: no reference; every next one references the receipt before it in the chain | *Обавезе* p. 20; help Референтни број | 1, 3 | `referentDocumentNumber`/`DT` = the previous response's `invoiceNumber`/`sdcDateTime`; `Реф. број`, `Реф. време` printed |
| P3 | `ЕСИР време` only when the payment date is not the ПФР date (a wire seen later) | check. 16 П5; *Обавезе* p. 21; help ЕСИР време | 1, 2, 3 | sent and printed only then (H-01b); never later than today (H-01c); never before the chain's previous receipt (H-01d, our rule) |
| P4 | Articles of the advance in the advert part, on the buyer's request | *Обавезе* p. 21 | 3 | `Аванс за:` below the end line (we print it always) |
| P5 | `Уплаћено дана` below the end line exactly when ЕСИР време is sent | ADR-0029 | 3 | present with the same date, or absent |

## R. Аванс Рефундација (АР)

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| R1 | References the last receipt of the chain (the tail), with its ПФР време | *Обавезе* p. 21; check. 16 П6; help Референтни број | 1, 3 | ref = the tail's `invoiceNumber`/`sdcDateTime`, never a payment date |
| R2 | Buyer ID on refunds | help ИД купца ("обавезна за рачуне рефундације"); guide §9.6 | 1, 3 | povraćaj in cash: required; to a card or account: optional (ADR-0025); closing: the chain's ID or a document asked at closing (ADR-0029, open: PURS 25) |
| R3 | Same advance items and labels as the advances it closes or returns | ADR-0029; guide §9.1.3 | 1 | items per label equal what is left on the chain |
| R4 | Povraćaj in cash: a КР for the buyer's signature | guide §9.6 | 3 | a КР follows (rules C) |
| R5 | Closing АР is not given to the buyer | *Обавезе* p. 21 | 3, 4 | no print job for it; stored electronically (A14) |

## S. Промет Продаја after an advance (ПП)

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| S1 | References the АР, mandatory | *Обавезе* p. 21; check. 16 П6; check. 10 П13 | 1, 3 | ref = the АР's `invoiceNumber`/`sdcDateTime`; `Реф. број` printed |
| S2 | Advert part mandatory: number and date of the last АП | *Обавезе* p. 21; check. 16 П14 (mandatory for the Advanced class) | 3 | `Последњи аванс:` with the last АП's ПФР number and ПФР date |
| S3 | The real goods at full price | guide §9.1.3 | 1 | items are the goods, not `Аванс` items |
| S4 | The payment is what the buyer pays now | guide §9.1.3 (example); ADR-0029 | 1 | payments = total − advance (open: PURS 24) |
| S5 | The advert lines agree with the chain | ADR-0029 (ours) | 3 | `Плаћено авансом` = the АР's total, `ПДВ на аванс` = the АР's tax, `За уплату` = the payments; `Последњи аванс` = the number and ПФР date of the latest АП before this ПП |

## F. Промет Рефундација (ПР)

Sources: Pravilnik 31/21 čl. 3 st. 3, čl. 11 st. 1 tač. 1; guide v1.17 §9.6 (sample pp.
49–50); summary [refund-and-cancellation-pp.md](../fiscalization-serbia/answers/refund-and-cancellation-pp.md).
Rules marked *ours* are ADR-0025 decisions where the documents say nothing.

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| F1 | Kind Normal, transaction Refund: `ПРОМЕТ - РЕФУНДАЦИЈА` | Pravilnik čl. 3 st. 1, 3; guide §9.6 | 1, 3 | `invoiceType` 0, `transactionType` 1; the printed kind line; item totals printed with a minus |
| F2 | References the ПП it refunds, with its ПФР време; a later refund of the same ПП references the ПП again, never an earlier ПР | Pravilnik čl. 11 st. 1 tač. 1; check. 16 П6; guide §5 П12 | 1, 3 | `referentDocumentNumber`/`DT` = the ПП's `invoiceNumber`/`sdcDateTime`; `Реф. број`, `Реф. време` printed |
| F3 | Buyer ID on every refund, cash or not | guide §9.6; help ИД купца; *ours* for non-cash (PURS 21) | 1, 3 | `buyerId` present and valid; `ИД купца:` printed |
| F4 | Only lines of the original: name, unit price, label as on the ПП; the quantity refunded now | guide §9.6 sample; *ours* (ADR-0025) | 1 | every item matches a ПП line by name, price and label; quantity > 0 |
| F5 | Never more than was sold or paid: per line the ПР quantities add up to at most the sold one; per payment type the ПР amounts to at most what was paid | *ours* (ADR-0025, ADR-0030) | 1, core | the sums over all ПР of the ПП; the core refuses more (`REFUND_QTY_OVER_LEFT`, `REFUND_PAYMENT_TYPE_NOT_PAID`) |
| F6 | A cash part: a КР right after, for the buyer's signature | guide §9.6 | 3 | a КР follows (rules C) exactly when `payment` has cash |
| F7 | Paid back only in the original's types, no change; a ПП after an advance: the advance's part in any type | *ours* (ADR-0030, ADR-0025); exception with reason and PIN; PURS 35 | 1 | every `paymentType` is on the ПП, unless the exception is in the audit log or it pays the advance's part; sum of payments = total |

## K. Every copy (КП, КР)

Sources: Pravilnik 31/21 čl. 2 st. 4, 5, 8, 9 and čl. 11; guide v1.17 §7.4 П6, П10, П12;
TaxCore Create Invoice and Invoice and Transaction Types. Summary:
[copy-receipt-kp.md](../fiscalization-serbia/answers/copy-receipt-kp.md).

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| K1 | Kind Copy: `КОПИЈА - ПРОДАЈА` (КП) or `КОПИЈА - РЕФУНДАЦИЈА` (КР) | Pravilnik čl. 2 st. 4; guide sample | 1, 3 | `invoiceType` 2, `transactionType` 0 (КП) or 1 (КР); the printed kind line |
| K2 | References the original: КП a ПП or АП, КР a ПР or АР | Pravilnik čl. 11 st. 1 tač. 3; check. 16 П6, П12 | 1, 3 | `referentDocumentNumber`/`DT` = the original's `invoiceNumber`/`sdcDateTime`; `Реф. број`, `Реф. време` printed |
| K3 | The original's items, payments and buyer ID | guide sample (inference, no explicit rule) | 1 | equal to the original's request |
| K4 | `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, unchangeable, at least twice the size of the other text | Pravilnik čl. 2 st. 8, 9; check. 16 П10 | 3, 4 | the lines are there; the bytes switch to double size (`GS ! 0x11`) or the PNG text is at least twice as tall |
| K5 | A new document signed by the PFR, with its own PFR number | TaxCore Invoice and Transaction Types | 2 | the response's `invoiceNumber` differs from the original's; counter ends in `КП`/`КР` |
| K6 | Never a reprint of the original's journal | our rule (reprint without the PFR not settled, PURS 17) | 3, 4 | the print carries the copy's PFR number and kind line, never the original's |
| K7 | Only after the cashier confirms | ADR-0033 (ours) | UI | OTKAŽI, Esc, a tap outside send nothing ([racuni/R-01](racuni/r-01-kopija-potvrda.md)) |

## C. Копија Рефундација (КР)

| # | Rule | Source | Steps | The test checks |
|---|---|---|---|---|
| C1 | `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, clearly visible, at least twice the size of the other text | check. 16 П10 | 3, 4 | as K4 |
| C2 | References the original (the АР or ПР) | check. 16 П6; check. 10 П12 | 1, 3 | ref = the АР or ПР; `Реф. број` printed |
| C3 | Same buyer ID, items and payments as the original; a line for the buyer's signature | guide §9.6 | 1, 3 | equal to the АР or ПР request; `Потпис купца:` |

## First run on the stored cases (2026-12-06)

- **40 receipts** in cases 1–8 with their variants: **30 printed** and **10 closing АР** that
  must not be printed. All pass the rules of their kind, after the fixes below.
- **Every stored print matches its request and response exactly:** the fiscal part built
  from `*-zahtev.json` + `*-odgovor.json` equals the one in `*-stampa.txt` character by
  character, so the stored prints can serve as the expected output of the print test.
- **Fixed:**
  - Every request sent `invoiceNumber` like `K1/124`. By A4 it must be the ESIR number
    (`123/1.0`), which the prints already showed. All requests now send `123/1.0`.
  - Case 8: `Pločice m²` became `Pločice /m²` (A6: the unit after a slash).
  - Missing prints written: case 1 and case 8 ПП, the card variants of case 6 (АР povraćaj)
    and case 7 (АР povraćaj and КР), with their responses.
- **Open, R2:** the closing АР of cases 1, 2, 3, 5, 6, 7 has no buyer ID, while ADR-0029
  says the closing asks for the buyer's document when the chain has none (provisional, PURS
  question 25). Either the requests get the ID, or the ADR changes; until then the test marks
  them as expected failures linked to PURS 25.
- **Open, S4:** a ПП paid fully by the advance sends a payment of `0` (cases 3, 5, 6, 7);
  PURS question 24.

## The receipts of each case

### [slucaj-1](avansi/slucaj-1/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap | АП | A, P1–P4 | – | – | [1-ap-stampa.txt](avansi/slucaj-1/1-ap-stampa.txt) |
| 2-ar | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 1-ap | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 3-pp | ПП | A, S1–S5 | 2-ar | – | [3-pp-stampa.txt](avansi/slucaj-1/3-pp-stampa.txt) |

### [slucaj-2](avansi/slucaj-2/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap1 | АП | A, P1–P4 | – | – | [1-ap1-stampa.txt](avansi/slucaj-2/1-ap1-stampa.txt) |
| 2-ap2 | АП | A, P1–P4 | 1-ap1 | – | [2-ap2-stampa.txt](avansi/slucaj-2/2-ap2-stampa.txt) |
| 3-ar | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 2-ap2 | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 4-pp | ПП | A, S1–S5 | 3-ar | – | [4-pp-stampa.txt](avansi/slucaj-2/4-pp-stampa.txt) |

### [slucaj-3](avansi/slucaj-3/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap | АП | A, P1–P4 | – | – | [1-ap-stampa.txt](avansi/slucaj-3/1-ap-stampa.txt) |
| 2-ar1 | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 1-ap | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 3-pp1 | ПП | A, S1–S5 | 2-ar1 | – | [3-pp1-stampa.txt](avansi/slucaj-3/3-pp1-stampa.txt) |
| 4-ar2 | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 2-ar1 | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 5-pp2 | ПП | A, S1–S5 | 4-ar2 | – | [5-pp2-stampa.txt](avansi/slucaj-3/5-pp2-stampa.txt) |

### [slucaj-4](avansi/slucaj-4/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap | АП | A, P1–P4 | – | – | [1-ap-stampa.txt](avansi/slucaj-4/1-ap-stampa.txt) |
| 2-ar-povracaj | АР povraćaj | A, R1–R4 | 1-ap | 20:012345678 | [2-ar-povracaj-stampa.txt](avansi/slucaj-4/2-ar-povracaj-stampa.txt) |
| 3-kr | КР | A, C1–C3 | 2-ar-povracaj | 20:012345678 | [3-kr-stampa.txt](avansi/slucaj-4/3-kr-stampa.txt) |

### [slucaj-5](avansi/slucaj-5/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap | АП | A, P1–P4 | – | – | [1-ap-stampa.txt](avansi/slucaj-5/1-ap-stampa.txt) |
| 2-ar-povracaj | АР povraćaj | A, R1–R4 | 1-ap | 20:012345678 | [2-ar-povracaj-stampa.txt](avansi/slucaj-5/2-ar-povracaj-stampa.txt) |
| 3-kr | КР | A, C1–C3 | 2-ar-povracaj | 20:012345678 | [3-kr-stampa.txt](avansi/slucaj-5/3-kr-stampa.txt) |
| 4-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 2-ar-povracaj | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 5-pp | ПП | A, S1–S5 | 4-ar-zatvaranje | – | [5-pp-stampa.txt](avansi/slucaj-5/5-pp-stampa.txt) |

### [slucaj-6](avansi/slucaj-6/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap1 | АП | A, P1–P4 | – | – | [1-ap1-stampa.txt](avansi/slucaj-6/1-ap1-stampa.txt) |
| 2-ap2 | АП | A, P1–P4 | 1-ap1 | – | [2-ap2-stampa.txt](avansi/slucaj-6/2-ap2-stampa.txt) |
| 3-ar-povracaj | АР povraćaj | A, R1–R4 | 2-ap2 | 20:012345678 | [3-ar-povracaj-stampa.txt](avansi/slucaj-6/3-ar-povracaj-stampa.txt) |
| 4-kr | КР | A, C1–C3 | v-kartica-3-ar-povracaj | 20:012345678 | [4-kr-stampa.txt](avansi/slucaj-6/4-kr-stampa.txt) |
| 5-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | v-kartica-3-ar-povracaj | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 6-pp | ПП | A, S1–S5 | 5-ar-zatvaranje | – | [6-pp-stampa.txt](avansi/slucaj-6/6-pp-stampa.txt) |
| v-kartica-3-ar-povracaj | АР povraćaj | A, R1–R4 | 2-ap2 | none: card (R2) | [v-kartica-3-ar-povracaj-stampa.txt](avansi/slucaj-6/v-kartica-3-ar-povracaj-stampa.txt) |
| v-kartica-5-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | v-kartica-3-ar-povracaj | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |

### [slucaj-7](avansi/slucaj-7/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap1 | АП | A, P1–P4 | – | – | [1-ap1-stampa.txt](avansi/slucaj-7/1-ap1-stampa.txt) |
| 2-ap2 | АП | A, P1–P4 | 1-ap1 | – | [2-ap2-stampa.txt](avansi/slucaj-7/2-ap2-stampa.txt) |
| 3-ar-povracaj | АР povraćaj | A, R1–R4 | 2-ap2 | 20:012345678 | [3-ar-povracaj-stampa.txt](avansi/slucaj-7/3-ar-povracaj-stampa.txt) |
| 4-kr | КР | A, C1–C3 | v-kartica-3-ar-povracaj | 20:012345678 | [4-kr-stampa.txt](avansi/slucaj-7/4-kr-stampa.txt) |
| 5-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | v-kartica-3-ar-povracaj | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 6-pp | ПП | A, S1–S5 | 5-ar-zatvaranje | – | [6-pp-stampa.txt](avansi/slucaj-7/6-pp-stampa.txt) |
| v-kartica-3-ar-povracaj | АР povraćaj | A, R1–R4 | 2-ap2 | 20:012345678 | [v-kartica-3-ar-povracaj-stampa.txt](avansi/slucaj-7/v-kartica-3-ar-povracaj-stampa.txt) |
| v-kartica-4-kr | КР | A, C1–C3 | v-kartica-3-ar-povracaj | 20:012345678 | [v-kartica-4-kr-stampa.txt](avansi/slucaj-7/v-kartica-4-kr-stampa.txt) |
| v-kartica-5-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | v-kartica-3-ar-povracaj | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |

### [slucaj-8](avansi/slucaj-8/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap | АП | A, P1–P4 | – | 10:108765434 | [1-ap-stampa.txt](avansi/slucaj-8/1-ap-stampa.txt) |
| 2-ar | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 1-ap | 10:108765434 | not printed (R5): the test checks that nothing is printed |
| 3-pp | ПП | A, S1–S5 | 2-ar | 10:108765434 | [3-pp-stampa.txt](avansi/slucaj-8/3-pp-stampa.txt) |

### [slucaj-9](avansi/slucaj-9/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap1 | АП | A, P1–P4 | – | – | [1-ap1-stampa.txt](avansi/slucaj-9/1-ap1-stampa.txt) |
| 2-ap2 | АП | A, P1–P4 | 1-ap1 | – | [2-ap2-stampa.txt](avansi/slucaj-9/2-ap2-stampa.txt) |
| 3-ar | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 2-ap2 | **none** (R2, open: PURS 25) | not printed (R5): the test checks that nothing is printed |
| 4-pp | ПП | A, S1–S5 | 3-ar | – | [4-pp-stampa.txt](avansi/slucaj-9/4-pp-stampa.txt) |
| v-preko-2-ap2 | АП | A, P1–P4 | 1-ap1 | – | [v-preko-2-ap2-stampa.txt](avansi/slucaj-9/v-preko-2-ap2-stampa.txt): advert part only |

### [slucaj-10](avansi/slucaj-10/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-ap1 | АП | A, P1–P4 | – | 20:012345678 | [1-ap1-stampa.txt](avansi/slucaj-10/1-ap1-stampa.txt) |
| 2-ap2 | АП | A, P1–P4 | 1-ap1 | 20:012345678 | [2-ap2-stampa.txt](avansi/slucaj-10/2-ap2-stampa.txt) |
| 3-ap3 | АП | A, P1–P4 | 2-ap2 | 20:012345678 | [3-ap3-stampa.txt](avansi/slucaj-10/3-ap3-stampa.txt) |
| a-4-ar-povracaj | АР povraćaj | A, R1–R4 | 1-ap1 (the АП refunded, not the tail) | 20:012345678 (card: our screen requires it) | [a-4-ar-povracaj-stampa.txt](avansi/slucaj-10/a-4-ar-povracaj-stampa.txt) |
| b-4-ar-povracaj | АР povraćaj | A, R1–R4 | 2-ap2 | 20:012345678 | [b-4-ar-povracaj-stampa.txt](avansi/slucaj-10/b-4-ar-povracaj-stampa.txt) |
| b-5-kr | КР | A, C1–C3 | b-4-ar-povracaj | 20:012345678 | [b-5-kr-stampa.txt](avansi/slucaj-10/b-5-kr-stampa.txt) |
| b-6-ar-zatvaranje | АР zatvaranje | A2–A9, A13–A15, R1–R3, R5 | 3-ap3 (the tail) | 20:012345678 | not printed (R5): the test checks that nothing is printed |
| b-7-pp | ПП | A, S1–S5 | b-6-ar-zatvaranje | 20:012345678 | [b-7-pp-stampa.txt](avansi/slucaj-10/b-7-pp-stampa.txt) |
| c-4-ar-povracaj | АР povraćaj | A, R1–R4 | 3-ap3 | 20:012345678 (wire: plus the account, not on the receipt) | [c-4-ar-povracaj-stampa.txt](avansi/slucaj-10/c-4-ar-povracaj-stampa.txt) |

### [refundacija/slucaj-1](refundacija/slucaj-1/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-pp | ПП | A | – | – | [1-pp-stampa.txt](refundacija/slucaj-1/1-pp-stampa.txt) |
| 2-pr1 | ПР | A, F1–F7 | 1-pp | 20:012345678 | [2-pr1-stampa.txt](refundacija/slucaj-1/2-pr1-stampa.txt) |
| 3-kr1 | КР | A, K, C1–C3 | 2-pr1 | 20:012345678 | [3-kr1-stampa.txt](refundacija/slucaj-1/3-kr1-stampa.txt) |
| 4-pr2 | ПР | A, F1–F5, F7 (no КР: card only) | 1-pp | 20:012345678 | [4-pr2-stampa.txt](refundacija/slucaj-1/4-pr2-stampa.txt) |
| 5-pr3 | ПР | A, F1–F7 | 1-pp | 20:012345678 | [5-pr3-stampa.txt](refundacija/slucaj-1/5-pr3-stampa.txt) |
| 6-kr3 | КР | A, K, C1–C3 | 5-pr3 | 20:012345678 | [6-kr3-stampa.txt](refundacija/slucaj-1/6-kr3-stampa.txt) |

### [refundacija/slucaj-2](refundacija/slucaj-2/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-pr | ПР | A, F1–F6, F7 (advance's part any type, ADR-0025) | ПП `…-32` of avansi/slucaj-1 | 20:012345678 | [1-pr-stampa.txt](refundacija/slucaj-2/1-pr-stampa.txt) |
| 2-kr | КР | A, K, C1–C3 | 1-pr | 20:012345678 | [2-kr-stampa.txt](refundacija/slucaj-2/2-kr-stampa.txt) |
| b-1-pr | ПР | as 1-pr (Cash + Wire) | ПП `…-32` | 20:012345678 | [b-1-pr-stampa.txt](refundacija/slucaj-2/b-1-pr-stampa.txt) |
| b-2-kr | КР | A, K, C1–C3 | b-1-pr | 20:012345678 | [b-2-kr-stampa.txt](refundacija/slucaj-2/b-2-kr-stampa.txt) |

### [refundacija/slucaj-3](refundacija/slucaj-3/README.md)

| Receipt | Kind | Rules | Reference | Buyer ID | Printed |
|---|---|---|---|---|---|
| 1-pr1 | ПР | A, F1–F7 | ПП1 `…-32` of avansi/slucaj-3 | 20:012345678 | [1-pr1-stampa.txt](refundacija/slucaj-3/1-pr1-stampa.txt) |
| 2-kr1 | КР | A, K, C1–C3 | 1-pr1 | 20:012345678 | [2-kr1-stampa.txt](refundacija/slucaj-3/2-kr1-stampa.txt) |
| 5-pr2 | ПР | A, F1–F7 | ПП2 `…-59` of avansi/slucaj-3 | 20:012345678 | [5-pr2-stampa.txt](refundacija/slucaj-3/5-pr2-stampa.txt) |
| 6-kr2 | КР | A, K, C1–C3 | 5-pr2 | 20:012345678 | [6-kr2-stampa.txt](refundacija/slucaj-3/6-kr2-stampa.txt) |

