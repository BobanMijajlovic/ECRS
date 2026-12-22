# Case 8: wire paid on 31 December, advance issued on 4 January

## In short

```
Pločice 40 m² × 500 = 20.000 Ђ · Gradnja Plus (PIB) · advance 12.000 by wire
wire 31.12.2026 (Thu) · seen on Mon 04.01.2027, the first working day after 1–3 Jan
АП 12.000 (ЕСИР време 31.12.2026, ПФР време 04.01.2027) ──► АР 12.000 ──► ПП 20.000 (card 8.000)
ref:  ПП …-153 → АР …-152 → АП …-140      (АР ref time = ПФР време of the АП, not 31.12.)
SUF 20.000,00 · VAT 3.333,33 · bank 12.000 + card 8.000
```

An АП whose payment date is not the day it is issued. Same conventions as
[case 1](../slucaj-1/README.md); scenarios H-01 and H-01a in [../../avansi.md](../../avansi.md),
ADR-0029 ("Payment date").

| # | Request | Response | Printed | Kind | ref |
|---|---|---|---|---|---|
| 1 | [1-ap-zahtev.json](1-ap-zahtev.json) | [1-ap-odgovor.json](1-ap-odgovor.json) | [1-ap-stampa.txt](1-ap-stampa.txt) | АП 12.000, issued 04.01.2027, paid 31.12.2026 | – |
| 2 | [2-ar-zahtev.json](2-ar-zahtev.json) | [2-ar-odgovor.json](2-ar-odgovor.json) | not printed | АР 12.000, 15.01.2027 | АП `…-140` |
| 3 | [3-pp-zahtev.json](3-pp-zahtev.json) | [3-pp-odgovor.json](3-pp-odgovor.json) | [3-pp-stampa.txt](3-pp-stampa.txt) | ПП 20.000, right after the АР | АР `…-152` |

## What the rules say

- *Обавезе обвезника фискализације* (Jan 2025, p. 21): the АП is issued at the latest the next
  working day after the advance is received. When the buyer paid by wire and the payment was
  not on the seller's account that same day, the seller issues the АП the next working day
  with the payment date, entered in the field ЕСИР време; on the slip the field may be named
  e.g. "уплаћено дана".
- Technical guide v1.17, change 5 and question П5: the АП carries ЕСИР време when the payment
  date (transfer to an account) is older than the ПФР date; it is mandatory only then.
- PURS help "Евидентирање вирманске уплате која је старија од издавања рачуна Аванс Продаја"
  (saved in [sources](../../../fiscalization-serbia/sources/purs-help-sr/)): the same rule; a
  seller who sees the wire the same day may issue the АП that day.
- TaxCore *Create Invoice*: `dateAndTimeOfIssue` is optional, any value from 1900 to 9999; no
  error code compares it with ПФР време. A malformed value is set to null in the audit package,
  so the test checks it in the PFR response and on SUF. The deadline is checked by the tax
  inspector, not by the PFR or SUF.
- 31.12.2026 is a Thursday; 1 and 2 January are holidays, 3 January is a Sunday, so Monday
  04.01.2027 is the next working day: this АП is on time, and the year boundary changes nothing.

## 1. АП: wire of 12.000 from 31.12., issued on 04.01.

- On the till (today 04.01.2027): Avansi → **+ NOVI AVANS** for Gradnja Plus (`10:108765434`)
  → 12.000, **Prenos na račun**, **Uplaćeno dana** 31.12.2026 from the
  date picker.
- `dateAndTimeOfIssue` = `2026-12-31T10:15:00`: the payment date with the time the АП is
  issued (ADR-0029, my call).
- `paymentType 4` (WireTransfer). `buyerId` because the buyer is a company; the АР and the ПП
  carry the same one.
- The response's `sdcDateTime` is 04.01.2027: the receipt is issued in 2027, only the payment
  date is 2026.
- Printed ([1-ap-stampa.txt](1-ap-stampa.txt)): `ЕСИР време: 31.12.2026 10:15:00` in the fiscal
  part, as the PFR returns it; `Уплаћено дана: 31.12.2026` as the first advert line.

## 2. АР: closing on 15.01.

- References the АП with `referentDocumentDT` = the АП's **`sdcDateTime`
  (2027-01-04T10:15:03)**, never its ЕСИР време. TaxCore requires the reference time to be the
  referenced receipt's PFR time ("must be earlier than sdcDateTime").
- Payment provisional: WireTransfer 12.000, what the chain received per type (ADR-0030).
- No `dateAndTimeOfIssue`: only the АП carries a payment date.

## 3. ПП: the tiles, rest by card

- References the АР. Items: Pločice /m² 40 × 500 = 20.000 Ђ. Payment: Card 8.000.
- Advert part:

  ```
  Последњи аванс:
    Y9ANWU3Y-Y9ANWU3Y-140  04.01.2027
  Плаћено авансом:           12.000,00
  ПДВ на аванс:               2.000,00
  За уплату:                  8.000,00
  -------------------------------------
  Уплаћено дана:             31.12.2026
  ```

  The date of the last АП is its ПФР date, the date under which SUF and the buyer find the
  receipt (my call).

## What SUF sees

| Receipt | ПФР време | ЕСИР време | Turnover | VAT Ђ |
|---|---|---|---|---|
| АП | 04.01.2027 10:15:03 | 31.12.2026 10:15:00 | +12.000,00 | +2.000,00 |
| АР | 15.01.2027 12:40:01 | – | −12.000,00 | −2.000,00 |
| ПП | 15.01.2027 12:40:02 | – | +20.000,00 | +3.333,33 |
| **Total** | | | **20.000,00** | **3.333,33** |

To check on the sandbox (`tap.sandbox.suf.purs.gov.rs`), with the test card:

- the АП verifies through its QR code, and the verification page shows ЕСИР време 31.12.2026
  next to ПФР време 04.01.2027;
- in the taxpayer portal's receipt list the АП shows both times; note which one the list and
  the export sort and filter by (December or January), and write the answer into ADR-0029;
- the АР with the reference time 04.01.2027 is accepted; the same АР with 31.12.2026 as the
  reference time is the negative test: write down what the PFR answers;
- **is a late АП refused?** Send, outside the till (the till never sends them), an АП with ЕСИР
  време 2 working days back, one 30 days back and one 40 days back. The documentation says the
  PFR and SUF accept all three; write down the answers and whether SUF marks them, and put the
  result into ADR-0029 ("What the PFR and SUF check").

## On the till (UI)

Canvas "ECRS Sale Screen Concepts": `S11-Avans-Uplata`, `S11-Avans-Uplata-Rok`,
`M-Avans-Uplata`, Dokumenti.

| Today | Payment date picked | The dialog shows | Štampaj avans |
|---|---|---|---|
| 04.01.2027 | – (opens) | today, 04.01.2027 · "U roku: od 31.12.2026 (prethodni radni dan) do danas. Stariji, najviše 30 dana unazad (od 05.12.2026), uz potvrdu kasira." | off until an amount |
| 04.01.2027 | 31.12.2026 (previous working day) | "četvrtak, 31.12.2026" · blue "Uplata od 31.12.2026 evidentira se danas, u roku." · "Na računu: ЕСИР време 31.12.2026 · na računu „Uplaćeno dana: 31.12.2026“" | issues, no question |
| 04.01.2027 | 02.01.2027 (Saturday, holiday) | the same blue note: between the previous working day and today | issues |
| 04.01.2027 | 30.12.2026 | yellow "Uplata od 30.12.2026 je trebalo da se evidentira najkasnije 31.12.2026 (sledeći radni dan). Rok je prošao; …" | asks: `Odustani` (default) or `Ipak izdaj sa ovim datumom` |
| 04.01.2027 | 05.12.2026 (30 days back) | the same warning | the same confirmation |
| 04.01.2027 | 04.12.2026 (typed) | red "Datum uplate može biti najviše 30 dana unazad, od 05.12.2026." | off; the core answers `ADVANCE_PAYMENT_DATE_OUT_OF_RANGE`, nothing goes to the PFR |
| 04.01.2027 | 05.01.2027 (typed) | red "Datum uplate ne može biti u budućnosti." | off; same refusal |
| 04.01.2027 | Kartica picked, 31.12.2026 | the same date field and the same blue note as for a wire (user's decision, 2026-12-07) | issues; ЕСИР време 31.12.2026 |

After issuing:

- **Dokumenti:** the АП is listed on 04.01.2027 (ПФР време). Its detail has `ESIR vreme: 31.12.2026`
  and the note "uplaćeno 31.12.".
- **Avansi → the advance:** the chain shows АП1 on 04.01. with "Prenos na račun"; the next
  receipt references АП1 …-140.
- **Copy of the АП** (КП): the same ЕСИР време as the original.

## The test checks

- The АП request has `dateAndTimeOfIssue` `2026-12-31T10:15:00`; the requests of the АР and the
  ПП have none.
- The АР's `referentDocumentNumber` / `referentDocumentDT` equal the АП response's
  `invoiceNumber` / `sdcDateTime`, not its ЕСИР време.
- The printed АП has `ЕСИР време: 31.12.2026 10:15:00` and `Уплаћено дана: 31.12.2026`:
  in the PFR `journal`, in the print model and in the bytes sent to the printer; the QR read
  back from the bytes is the response's `verificationUrl` ([../../stampa.md](../../stampa.md)).
- No warning and no confirmation for 31.12.2026 on 04.01.2027; a warning and one confirmation
  for 30.12.2026; no manager step in either.
- Out-of-range dates never reach the PFR.
