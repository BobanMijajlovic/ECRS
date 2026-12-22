# Testovi: proforma (Predračun)

Scenarios for ADR-0032. Conventions in [README.md](README.md). Unless a scenario says
otherwise: one till, the article "Sto" at 1.000,00 Ђ, Settings hold the company's account
`160-0000000012345-67`, today is 09.12.2026. A predračun is named by its РП's PFR number
(`…-20` is its tail); poziv na broj is that number.

## A. Issuing

### P-01 Predračun from the sale screen

- **Steps:** "Sto 1.000" in the cart, `Vrsta računa` → **Predračun**, **NAPLATI** → Naplata
  shows the PREDRAČUN and UPLATA cards, no payment column, **ŠTAMPAJ PREDRAČUN**. UPLATA shows
  `POZIV NA BROJ: broj predračuna (dobija se pri izdavanju)`.
- **Sent:** РП `…-20`: `invoiceType: Proforma`, `transactionType: Sale`, Sto 1 × 1.000,00 Ђ,
  no `buyerId`, payment provisional `[{ amount: 0, WireTransfer }]` (PURS 29).
- **After:** predračun `Otvoren`, `važi do` 08.01.2027; the Dokumenti tab reads `Predračuni 1`
  and lists it. Stock of Sto unchanged; presek unchanged. `Vrsta računa` is back on Račun.

### P-02 Buyer ID on the predračun (sample П5)

- Podaci predračuna: `PIB 108765434`. РП carries `buyerId: "10:108765434"`; printed `ИД купца`.

### P-03 Print marks

- The printout is the PFR journal text: `ПРЕДРАЧУН` and `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` at double
  size (ADR-0032, Pravilnik čl. 2 st. 9), the payment line `Пренос на рачун: 0,00`.
- After the PFR text, in a smaller font: `Важи до: 08.01.2027`, `Уплата на рачун:
  160-0000000012345-67 · Позив на број: <the РП's PFR number>`, `Напомена: …` if there is one.
  Nothing else (ADR-0032 "Printed"). None of these lines is in the request.

### P-04 Važi do: days or a date

- Default today + 30 → 08.01.2027. Cashier types `15 dana` → 24.12.2026; or picks 31.12.2026.
  The print always shows the date.

### P-05 Payment details changed for one predračun

- On UPLATA the cashier types another account. The print shows it; Settings still hold the
  default; the next predračun shows the default again.
- Poziv na broj can't be typed or changed in `Podaci za uplatu`; the form has no payment note.

### P-06 Payment details missing

- Settings have no account. UPLATA shows `Unesite tekući račun`; **ŠTAMPAJ PREDRAČUN** is off
  with the reason. A wrong account (`160-123`, or a bad control number) keeps it off with
  `Tekući račun nije ispravan.`

### P-07 The PFR refuses amount 0 (provisional fallback)

- Sandbox answers an error for amount 0: the core sends `amount = total` from the same single
  place; the test asserts that place decides it.

## B. → Račun (case 1)

### P-10 Paid at the till

- **Steps:** Dokumenti → Predračuni → `…-20` → **→ Račun** (or on Prodaja `Vrsta računa` →
  **Račun po predračunu** → pick `…-20`): Prodaja shows `Račun po predračunu`, the line
  `Predračun <PFR number>`, Sto 1.000 read-only; Naplata, cash 1.000.
- **Sent:** ПП `…-31`, `ref …-20`, `referentDocumentDT` = the РП's PFR time, Sto 1.000, Cash
  1.000, the buyer of the predračun.
- **After:** predračun `Realizovan`, no number on the Predračuni tab (it was the only open one); Otkaži not offered.

### P-11 Wire received, picked up the same day

- As P-10, payment `Prenos na račun 1.000` (`WireTransfer`).

### P-12 Items can't be changed; the trash button drops the link

- After → Račun, tapping an item opens nothing; Brzi izbor and Traži are disabled; in
  `Vrsta računa` the `Novi dokument` entries are off. No warning dialog exists.
- The trash button (no label) → `Očistiti račun?` **NAZAD** → nothing changed. **OČISTI** →
  empty Račun, no link; predračun still `Otvoren`, counted on the Predračuni tab.

### P-13 The buyer changed: the link stays

- The cashier changes the buyer in Naplata: no warning, ПП `ref …-20`.

### P-14 Expired predračun

- Today is after `važi do`. The predračun is not counted on the Predračuni tab, shown
  `Otvoren · istekao` in Dokumenti. → Račun asks `Predračun je istekao 08.01. Nastaviti?`; **Da** → P-10.

### P-15 Račun po predračunu ↔ Avans po predračunu

- After → Račun the cashier picks `Avans po predračunu` in `Vrsta računa`: the link stays, the
  line still reads `Predračun <PFR number>`; back to `Račun po predračunu`, the same.

## C. → Avans (case 2)

### P-20 Half paid as an advance, the rest at pickup

- **Steps:** `…-20` → **→ Avans** (`Avans po predračunu`), amount 500 (cash). Later
  `Vrsta računa` → **Račun po avansu** on that chain, pays 500.
- **Sent:** АП `…-34`, no `ref` (provisional, PURS 30), `10: Аванс (Ђ)` 500 · АР `…-40` ref
  `…-34`, `10: Аванс (Ђ)` 500 · ПП `…-41` ref `…-40`, Sto 1.000, Cash 500.
- **Printed:** АП below the end line `По предрачуну: …-20, 09.12.2026`. Final ПП below the end
  line `Последњи аванс: …-34, <date>` and `По предрачуну: …-20, 09.12.2026`.
- **After:** predračun `U avansu` after the АП (not counted on the Predračuni tab, no Otkaži), `Realizovan` after
  the ПП.

### P-21 Two advance payments

- АП1 300 and АП2 700 on the chain: the link stays; the predračun is `U avansu` until the ПП.

### P-22 Wire seen the next day

- As ADR-0029 H-01: АП with ЕСИР време = payment date, plus `По предрачуну` below the end line.

### P-23 Advance returned in full: keep or cancel the predračun

- Chain from P-20 before delivery, **Refundacija avansa** of everything (ADR-0029). After the АР: `Predračun
  20: otkazati ga ili ostaviti otvoren?`
  - **Otkaži** → РР as in P-30, `Otkazan`.
  - **Ostavi otvoren** → `Otvoren`, counted on the Predračuni tab again, Otkaži allowed; the
    cancelled chain is in its history.
- A partial refund (the advance stays open) asks nothing.

### P-24 Avans without the Advanced class

- On a Basic-class till **→ Avans** is not shown; → Račun and Otkaži are.

## D. Otkaži, reprint, lists

### P-30 Otkaži an open predračun

- **Otkaži** → dialog `Otkazati predračun 20? Poreskoj se šalje storno (РР).` [Otkaži i štampaj]
  [Otkaži bez štampe] [Nazad]. **Otkaži bez štampe:**
- **Sent:** РР `invoiceType: Proforma`, `transactionType: Refund`, `referentDocumentNumber` /
  `referentDocumentDT` = the РП's PFR number and time, the same items, no `buyerId` (the РП had
  none), payment provisional `[{ amount: 0, WireTransfer }]` (PURS 29, 31).
- **After:** status `Otkazan` with the РР's number, no longer counted on the Predračuni tab,
  still listed there. Nothing printed. Stock and presek unchanged.
- **Otkaži i štampaj:** the same РР is sent, then printed as in P-30b (first print).
- **Nazad:** nothing sent, still `Otvoren`.

### P-30a Otkaži with a buyer (sample П6)

- P-02, then Otkaži. The РР carries `buyerId: "10:108765434"`, as the РП.

### P-30b Štampaj РР

- In the cancelled predračun's details, **Štampaj РР**: the stored РР journal text,
  `ПРЕДРАЧУН РЕФУНДАЦИЈА`, `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` at double size, `Реф. број` of the РП.
  No added line. Nothing is sent.
- Again later: the same text with `ПОНОВЉЕНА ШТАМПА` below the end line.
- The cancelled predračun offers only **Štampaj РР**: no Štampaj ponovo of the РП, no → Račun,
  → Avans or Otkaži. Its detail shows `Storno РР …-N · 09.12.2026`.

### P-30d The РР in Dokumenti

- The РР is no row of its own in any tab (SVE, Predračuni).
- Searching the РР's PFR number, or scanning its QR, finds the cancelled predračun and selects
  it.

### P-30c Otkaži while the PFR doesn't answer

- No РР, the status stays `Otvoren`, message `Predračun nije otkazan: PFR ne odgovara.` (no
  document without the PFR's answer, check. 9 П1).

### P-31 Otkaži refused when linked

- After P-10 or the first АП of P-20 the action is not offered; the core refuses it too.

### P-32 Štampaj ponovo

- Prints the stored journal text with `ПОНОВЉЕНА ШТАМПА` below the end line. Nothing is sent.
- Offered on `Otvoren`, `Otvoren · istekao`, `U avansu` and `Realizovan`; never on `Otkazan`.

### P-35 No payment shown for a predračun

- In Dokumenti the predračun's row shows its amount in grey with no payment type under it; the
  detail has no payment part, only `Uplata` and `Poziv` at the top. The paper still shows
  `Пренос на рачун: 0,00` (the PFR prints it).

### P-33 The count on the Predračuni tab

- No open predračun: the Dokumenti tab reads `Predračuni`, no number. Two open: `Predračuni 2`.
  One cancelled: `Predračuni 1`. Both realized or cancelled: the number is gone. The side
  menu has no Predračuni item in any case.

### P-34 Another till

- A predračun issued on one till is not visible on another.

## E. Rules

### P-40 Never in totals or stock

- A day with P-01, P-10: sales, cash, tax and presek count only the ПП; the РП is in the
  journal and in SUF.

### P-41 Tax rate changed after the predračun

- РП at Ђ 20%; the rate changes before → Račun. The ПП uses today's rates from the PFR; the
  gross price stays as on the predračun. (Provisional: the warning when totals differ.)

### P-42 Poništavanje of a ПП made from a predračun

- **Given:** P-10 done: ПП `…-31` ref `…-20`, predračun `Realizovan`. The cashier entered card
  instead of cash.
- **Steps:** Prodaja → `Vrsta računa` → **Poništavanje računa** → `…-31`; the screen warns
  `Poništavanjem se raskida veza sa predračunom …-20.` → **PONIŠTI RAČUN**.
- **Sent:** ПР `…-32`: `buyerId: "10:<our PIB>"`, ref `…-31`, all lines of `…-31` (ADR-0025).
  Nothing is sent for the РП.
- **After:** predračun `…-20` is `Otvoren` again, counted on the Predračuni tab, Otkaži
  allowed; its history shows ПП `…-31` and ПР `…-32`.
- No result dialog: the ПР is printed, Prodaja is empty. A new receipt is the cashier's
  choice.
- **If the cashier picks it again:** `Vrsta računa` → **Račun po predračunu** → `…-20`, cash
  1.000. **Sent:** ПП `…-33`, ref `…-20` (SANDBOX-TESTS 37). **After:** predračun `Realizovan`.

### P-43 Poništavanje of the final ПП after an advance from a predračun

- **Given:** P-20 done: predračun `Realizovan`, final ПП `…-41` ref `…-40`.
- **Steps:** poništavanje of `…-41` (ADR-0025).
- **After:** predračun `U avansu`; the advance is in the `Račun po avansu` picker again
  ([avansi H-04](avansi.md)); a ПП on it makes the predračun `Realizovan` again.

### P-44 Refund of a ПП made from a predračun

- **Given:** P-10 done.
- **Steps:** a refund of Sto (whole) or, with two articles, of one line (ADR-0025).
- **After:** the ПР references `…-31` only; the predračun stays `Realizovan`, not counted on
  the Predračuni tab, Otkaži not offered.

### P-45 Every АП of an advance from a predračun cancelled

- **Given:** P-20's first АП `…-34` only (no АР yet), predračun `U avansu`.
- **Steps:** poništavanje of `…-34` ([avansi H-02](avansi.md)).
- **After:** the advance is `Poništen`; predračun `…-20` is `Otvoren` again, counted on the
  Predračuni tab, Otkaži allowed. With a later payment cancelled only, it stays `U avansu`.
