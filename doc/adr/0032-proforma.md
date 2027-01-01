# ADR-0032: Proforma (Predračun): issuing, the Predračuni list, turning it into a receipt or an advance

- Status: Accepted 2026-12-24
- Date: 2026-12-09. Amended 2026-12-10 (Otkaži issues an РР), 2026-12-14 (no own number: a
  predračun is named by its РП's PFR number; `<counter>` and `K1-…` below mean that number;
  poziv na broj is built from the РП's PFR counter, user 2026-12-14), 2026-12-15 (the `Vrsta
  računa` list replaces the switch everywhere; poziv na broj is the РП's PFR number; print
  content checked against the rules, user), 2026-12-15 (the buyer's optional field, user), 2026-12-26 (the predračun screens work as the Račun screens, see "Amendment 2026-12-26")
- Builds on: ADR-0011 (PFR, journal text), ADR-0020 (stock, roles), ADR-0021 (payment screen),
  ADR-0026 (guarded input), ADR-0029 (advances: the chain, the Avans card, Otkaži avans)
- Amends: ADR-0029 (the Račun/Avans switch is replaced by the `Vrsta računa` list, which adds Predračun)
- Design: canvas "ECRS · Mali 1024×768 (15″)", pages **Predračun** (12 boards: Prodaja, Naplata,
  Podaci, Uplata, BezRacuna, Računi · Predračuni, Vezan, Otkaži, Avans · OtkaziPredracun,
  PoPredracunu, AvansPo; Izmena removed 2026-12-15) and **Podešavanja** (Firma, FirmaPrazno, Licenca, LicencaKasni,
  PFR, Uređaji, Ažuriranja, O programu), 2026-12-10

## Context

A customer, usually a company, asks for a predračun before buying, pays it (often by wire) and
takes the goods. ECRS issues Račun (ПП) and Avans (АП/АР); the predračun is the third kind.
The Basic ESIR class must support it, so it is needed for approval whatever the UI does.

**The rules** (texts in `fiscalization-serbia/sources/`):

- **Pravilnik 31/21 čl. 2 st. 4–10:** a predračun is a fiscal *document*, not a fiscal
  *receipt*. It is issued **before** a sale and before an advance, to tell the buyer the data
  of the future sale or advance. It must look clearly different from ПП and АП and carry
  `ПРЕДРАЧУН` and `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, printed so they can't be changed or erased, in a
  font at least twice the size of the rest.
- **Pravilnik čl. 11 st. 1 t. 4–5:** a ПП for a sale made on the data of a predračun, and an
  АП for a payment made on the data of a predračun, show the reference to that predračun.
  t. 2: a ПП paid by advance references the advance receipts.
- **Zakon čl. 3, 4 st. 2, 6:** every sale and every received advance is fiscalized whatever
  the payment method (wire included), at the moment of the sale or of receiving the advance.
  čl. 5 st. 2 t. 16: the reference is shown "уколико постоји потреба".
- **TaxCore:** `invoiceType: Proforma` (1) with `transactionType: Sale` = **РП / PS**, refund
  **РР / PR**. "Proforma Sale and Proforma Refund invoices are completely optional and they do
  not affect taxpayers' tax liability." Create-Invoice: "Each invoice must contain at least
  one payment element." The PFR signs it (PFR number, counter, QR) and it goes to SUF like
  every other type.
- **Technical guide v1.17:** Basic class supports РП and РР; samples **П13** (Предрачун
  Продаја) and **П5** (with buyer ID) for classes 2 and 3, and **П6** (Предрачун Рефундација
  with buyer ID), also for classes 2 and 3. v1.17 removed only the old П16, the РР without a
  buyer ID (corrected 2026-12-10; this line said all РР samples were removed). Ref. broj:
  "Промет Продаја се позива на Предрачун Продаје, ово поље је опционо". §9.1: after an advance
  the final ПП references the АР (required) and its advert field must show the last АП.
- **PURS help "Референтни број"** (colours read from the raw HTML): ПП → РП optional,
  РП → РП/РР optional, РР → РП required, **АП → РП not allowed**. This contradicts Pravilnik
  čl. 11 t. 5 (PURS question 30).
- **PURS FAQ, Pitanje 4:** when the buyer has paid the whole predračun amount, the final ПП
  can be issued at the moment of the sale; the reference to the predračun is optional.
  Pitanje 2 and *Обавезе* p. 21: a wire seen only the next day → АП by the next working day,
  with the payment date in ЕСИР време.

**Which rules are law and which are PURS's:** what is issued and when comes from the Zakon and
the Pravilnik (both binding). How it is done (АР before the final ПП, the reference chain, "by
the next working day") comes from the technical guide and PURS's answers; the guide is
binding for approval of the ESIR.

## Decision

### What is sent

- `invoiceType: Proforma`, `transactionType: Sale`, the cart's items, the optional `buyerId`.
  It always goes through the PFR: we never print an unsigned "ponuda" from the till.
- **Payment:** the cashier enters none. The core adds one technical element
  `{ amount: 0, paymentType: WireTransfer }`, decided in one place. **Provisional:** check on
  the sandbox that the PFR accepts amount 0 on an РП; if not, send the total. The PFR prints
  this payment line in the journal text, so the paper shows `Пренос на рачун: 0,00`.
- Stock does not change. A predračun is in no sales, cash or tax total and not in the presek
  (ADR-0024). It is in Računi, under its own filter.

### Issuing: Prodaja and Naplata

- **The `Vrsta računa` list replaces the Račun/Avans/Predračun switch** (user, 2026-12-14;
  decided for every screen 2026-12-15: the three-part switch no longer exists; the predračun
  boards get the list first, the other boards later; anything new is added to the list, not as
  another switch). Same place, Prodaja and Naplata. One button, filled in the colour of what is
  issued (Račun azure, Avans green, Predračun yellow), with the action's own icon and a chevron.
  The list has two columns: `Novi dokument` (Račun, the default; Avans; Predračun) and `Iz
  postojećeg` (Doplata avansa, Račun po avansu, Račun po predračunu, Avans po predračunu), and
  the red `Povraćaj` group (Refundacija računa, Poništavanje računa,
  Refundacija avansa, Poništavanje avansa; user, 2026-12-15, without the small `Avans`
  sub-heading since 2026-12-23; ADR-0025, ADR-0029), and below it
  the `Kopija` group (Kopija računa, Kopija avansa, Kopija refundacije; user, 2026-12-23; ADR-0033).
  What is off on Naplata is greyed out, and the group's title carries one small chip `mod
  prodaje` (user, 2026-12-23: the text `Samo na prodaji` under each was unclear).
  The dropdown is 10 px wider to the left so each Iz postojećeg label fits on one line, and
  10 px wider to the right so the subtitles fit on one line too (user, 2026-12-23). An
  `Iz postojećeg` action opens a picker of open chains or open predračuni (one search field, as
  in Računi), then loads Prodaja as the existing entry points do, which stay. Those four are off
  on Naplata. After any issued document and after
  OČISTI (the trash button) the action is Račun. The link rules below stay; Račun po predračunu ↔ Avans po
  predračunu keeps the link as Račun ↔ Avans did. Training mode: ADR-0038 (2026-12-17).
  **Items are read-only from an existing document** (user, 2026-12-14): in Račun po
  predračunu and Avans po predračunu tapping an item opens nothing, the items are only shown
  and the cashier goes to NAPLATI; in Račun po avansu an item can only be removed (ADR-0029).
  In all three, Brzi izbor and Traži stay in place, disabled: no item can be added. They look
  plainly disabled (user, 2026-12-15): muted grey text, no fill, border or press, so they never
  look tappable; the same in the refund modes. `Stavke` keeps its selected green but is drawn
  disabled the way the disabled PLU key is; nothing in that bar can be pressed.
- The header shows the kind; the print button reads `ŠTAMPAJ RAČUN` / `ŠTAMPAJ AVANS` / `ŠTAMPAJ
  PREDRAČUN`.
- **A predračun goes through Naplata**, because the buyer is entered there. Naplata of a
  predračun has **no payment column** (amount 0); `NAPLATI` is replaced by `ŠTAMPAJ
  PREDRAČUN`. Two cards sit above it, in the Račun blue (#075985) instead of the Avans green,
  built like the Avans card (ADR-0029):
  1. **PREDRAČUN** (chip on the top border, `IZMENI ▸`): `VAŽI DO`, `KUPAC`, `NAPOMENA`. A tap
     opens `Podaci predračuna`, the `Podaci avansa` form with `Važi do` in place of `Uplaćeno
     dana`. `Važi do` defaults to **today + 30 days**; the cashier enters either a number of
     days (`Važi 15 dana`) or a date. There is no KUPAC button on a predračun.
     `Podaci predračuna` has the OPCIONO POLJE row of the Kupac form under the buyer's
     document (ADR-0021; user, 2026-12-15), and `KUPAC` on the card shows the field in its
     second line.
  2. **UPLATA:** `TEKUĆI RAČUN`, taken from **Settings** (the company's default, set by the
     manager), and `POZIV NA BROJ`. A tap opens `Podaci za uplatu`: the account can be changed
     for this predračun only (Settings stay as they are).
     `Podaci za uplatu` has `Zapamti kao podrazumevano`, on when Settings are empty.
- **Poziv na broj is the РП's PFR number** (user, 2026-12-15), the number printed on the
  predračun, which the buyer brings back and we scan or type. No model, no prefix, no own
  number; it is not in Settings and can't be changed. The PFR gives it only when it signs, so
  before that the card shows `POZIV NA BROJ: broj predračuna (dobija se pri izdavanju)`.
- **The account is required.** If Settings has none, the card shows it as missing and
  `ŠTAMPAJ PREDRAČUN` stays off, saying why (ADR-0026). The account is checked (18 digits,
  control number mod 97).
- **Printed, required:** the PFR journal text as is (`ПРЕДРАЧУН`, `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` at
  double size, items, tax, PFR number and counter `x/yРП`, QR); nothing of it left out or
  changed (Pravilnik čl. 2 st. 4–10; guide v1.17 П10, §9). That is all the rules ask for a
  predračun (fiscal answer `proforma-print-content.md`, 2026-12-15).
- **Printed, our additions** (user, 2026-12-15: only what is agreed one by one): no rule asks
  for or forbids `Важи до`, the bank account, the payment's poziv na broj or a note. Extra
  text is allowed, in a smaller font than the rest (Zakon čl. 5 st. 3, Pravilnik čl. 12), after
  the PFR text, not sent to the PFR. **Agreed (user, 2026-12-15):** `Важи до: dd.mm.yyyy`,
  `Уплата на рачун: … · Позив на број: <PFR number>` and one `Напомена` (the PREDRAČUN card's
  note; the separate payment note is dropped). The РР gets no addition. Nothing else is printed
  until agreed. The phone, e-mail and bottom text of the predračun in Settings are dropped
  (2026-12-15); a footer for every receipt is audit decision 3 (2026-12-21, K-14).
- **v1 prints on the receipt printer only.** `Štampaj na…` (another printer or computer,
  Sačuvaj kao PDF, Pošalji mejlom) is a follow-up (PLANNING).

### Where predračuni live

- **Računi** (the journal) has a `Predračuni` tab with every predračun issued on this till,
  whatever its status; the status is written in the row. One search field (number, firm, PIB
  or a scanned QR) and a period button narrow the list (user's decision, 2026-12-10).
- **The Predračuni tab carries the number of open predračuni** (not expired), e.g.
  `Predračuni 2`, as a reminder; with none open it shows no number. There is no separate menu
  item (user's decision, 2026-12-10: the tab in Računi makes it redundant).
- **One till only:** a predračun is seen and used only on the till that issued it (as advance
  chains, ADR-0029 "Several tills"). Other tills are a follow-up.

### A predračun record

Stored in `esir.db` with the signed РП: PFR number and time, items and prices, buyer, važi do,
payment details, notes, the stored journal text, and links to the ПП / АП made from it.

| Status | Meaning | Counted on the Predračuni tab | Otkaži |
|---|---|---|---|
| `Otvoren` | issued, nothing linked | yes | yes |
| `Otvoren · istekao` | open, `važi do` has passed (shown, not stored) | no | yes |
| `U avansu` | an АП was issued from it; followed in Avansi | no | no |
| `Realizovan` | the final ПП was issued | no | no |
| `Otkazan` | cancelled by the cashier | no | – |

There is no legal expiry: a predračun stays open until it is used or cancelled. After `važi
do`, → Račun and → Avans still work after a warning (`Predračun je istekao 15.01. Nastaviti?`);
the seller decides whether the old prices hold.

### Actions on an opened predračun

- **`→ Račun`** and **`→ Avans`** (ADR-0029). The items load
  into Prodaja (header `RAČUN · po predračunu <counter>`) or into + NOVI AVANS, with the buyer.
  **Amended 2026-12-14 (user):** both open Prodaja exactly as if the cashier had picked the
  predračun there: `Vrsta računa` set to **Račun po predračunu** (`→ Račun`) or **Avans po
  predračunu** (`→ Avans`, not + NOVI AVANS any more), with all its items (read-only) and its
  buyer. `Otkaži` is unchanged. One way in, two doors: Računi → Predračuni and the Prodaja
  list lead to the same screen. The app switches to the Prodaja menu; there is no NAZAD back to Računi.
- **The link is always in sight** (2026-12-13): the yellow strip `Račun po predračunu <counter>`
  (`Avans po …`) with buyer and `važi do` stays fixed above the item list and does not scroll
  with the items; Naplata shows the same strip in one line at its top, above the cards.
  With the `Vrsta računa` list (user, 2026-12-14) the action is already in the list button,
  so the strip becomes one plain line naming only the source: `Predračun <PFR number>` (or
  `Avans <first АП PFR number>` for Račun po avansu and Doplata avansa), no yellow
  background, no buyer, no money. The buyer may be changed: no rule binds the РП's buyer to
  the ПП/АП (fiscal answer `proforma-buyer-on-pp-ap.md`, 2026-12-14). The buyer's optional
  field comes along with the buyer and may be changed or removed in the same way (2026-12-15).
- **The items can't be changed** while the link holds (read-only, user 2026-12-14). The link is
  dropped only by the trash button (OČISTI, below); the predračun stays open. Changing the buyer, or paying an
  advance smaller than the predračun (or several), does **not** drop the link.
- **The `Vrsta računa` list** (user, 2026-12-13, 2026-12-15): `Račun po predračunu ↔ Avans po
  predračunu` keeps the link. A loaded predračun can only be realized as it is, so there is
  no warning dialog and no new predračun made from its items: the `Novi dokument` entries are
  off while it is loaded. The trash button (OČISTI, ADR-0029) asks `Očistiti račun?`, then
  drops the items and the link; the predračun stays open.
- **`Otkaži`**, only while nothing is linked: issues an **РР** (Предрачун Рефундација), so SUF
  also knows the predračun is cancelled. Status `Otkazan` with the РР's number. The РР
  references the РП, has the same items and the same buyer ID (none if the РП had none, PURS
  question 31) with the same optional field, moves no money and changes no tax. In Računi → Predračuni, **Otkaži** opens a
  small dialog: `Otkazati predračun <counter>? Poreskoj se šalje storno (РР).` with
  [Otkaži i štampaj] [Otkaži bez štampe] [Nazad]. Both first send the РР; the first then prints
  it (user, 2026-12-10). No legal rule
  requires an РР on every cancellation (TaxCore: РП and РР are "completely optional"); sending
  it always is our choice, so our list and SUF never disagree. The ESIR must be able to issue
  it anyway (§7.2.3, sample П6). Cancelling only locally is not offered.
- **`Štampaj РР`**, in a cancelled predračun's details, any time: the stored РР journal text;
  from the second print on with `ПОНОВЉЕНА ШТАМПА` below the end line, as for the РП. Nothing
  else is added (user, 2026-12-15: the РР itself says `ПРЕДРАЧУН РЕФУНДАЦИЈА` and carries the
  РП's number).
- **`Štampaj ponovo`:** the stored journal text again, with `ПОНОВЉЕНА ШТАМПА` below the end
  line. No new РП, and not a Копија (Pravilnik čl. 2: a copy is of a ПП or АП). For now.
  **Not on a cancelled predračun** (user, 2026-12-15): it has only `Štampaj РР`, so the buyer
  never gets the paper of a predračun that can't be paid.
- **Why Otkaži stays** (user, 2026-12-15): no rule asks to cancel a predračun, and an unused
  one may stay `Otvoren · istekao` for ever; but the ESIR must be able to issue an РР (guide
  v1.17 §7.2.3) and sample П6 is required for approval, and Otkaži is the natural place for it.
  An issued РР goes to SUF like every signed document. Expired predračuni are not counted on
  the tab; overviews of them belong to the web.
- **The РР is not a row of its own** in Računi (user, 2026-12-15): it lives in the cancelled
  predračun's detail as `Storno РР …-N · dd.mm.yyyy`. Searching the РР's number or QR finds
  and selects that predračun.
- **No payment shown for a predračun** in Računi (user, 2026-12-15): the row shows the amount
  in grey with no payment type under it, and the detail has no payment part (Uplata and Poziv
  are above). The technical `Пренос на рачун: 0,00` stays on paper, because the PFR prints it.
- **The wait dialog** (2026-12-13), the same as everywhere a receipt is sent or printed, with
  its own text: `Šalje se storno (РР)…` while the PFR signs the РР (both Otkaži buttons),
  then `Štampa se…` while printing (Otkaži i štampaj, Štampaj РР, Štampaj ponovo).

### The two cases, and the references

1. **Paid and picked up at once:** `→ Račun` → **ПП**, reference **РП**, payment as actually
   paid: cash or card at the till, `Prenos na račun` for a wire (no rule ties the payment type
   to the predračun). Status `Realizovan`. Nothing else is sent for the РП: no РР, no closing.
2. **Paid now, goods later:** `→ Avans` → **АП** (by the next working day after the payment,
   ADR-0029), later **АР + ПП**. Status `U avansu`, then `Realizovan`.

**Goods before money (deferred payment) is not supported** from a predračun. **Which case
applies is the user's call** (user, 2026-12-13): the till does not know when a wire arrived, so
it checks no dates and decides nothing on its own. The user guide says the rule (money before
goods → АП by the next working day after the payment, PURS *Обавезе* p. 21); the documents give
no grace period for a ПП on a wire received earlier.

The reference field holds one number:

| Document | Reference field | Below the end line |
|---|---|---|
| ПП, case 1 | РП | – |
| АП from a predračun | none (PURS help forbids АП → РП; provisional) | `По предрачуну: <РП no.>, <date>` |
| АР, closing | last АП (ADR-0029) | – (not given to the buyer) |
| Final ПП, case 2 | АР (required) | `Последњи аванс: <АП no.>, <date>` (required) · `По предрачуну: <РП no.>, <date>` |

All four documents are linked in `esir.db`, so a predračun shows its chain and a receipt shows
its predračun. If the sandbox or PURS allows АП → РП, the АП gets the reference; one place in
the core decides it.

### Advance from a predračun returned in full

When the advance is refunded in full (Refundacija avansa, ADR-0029), the cashier is
asked `Predračun <counter>: otkazati ga ili ostaviti otvoren?`. **Otkaži** → РР without printing (Štampaj РР later in Računi), `Otkazan`;
**Ostavi otvoren** → `Otvoren` again (counted on the Predračuni tab, Otkaži allowed), with the
cancelled chain in its history. A partial refund asks nothing.

### Refund or cancellation of a receipt made from a predračun

(User, 2026-12-15; fiscal answer `proforma-realization-cancel-refund.md`.) SUF keeps no state
for an РП, and cancelling a ПП sends nothing for its РП; no rule limits an РП to one ПП, and
the ПП → РП reference is optional. So the statuses are ours to set:

- **A refund (ПР), partial or whole,** of a ПП made from a predračun does not touch the
  predračun: it stays `Realizovan`. The ПР references only the ПП (ADR-0025).
- **Poništavanje of a ПП made from a predračun** (ADR-0025 "Poništavanje računa on Prodaja"):
  the predračun goes back to `Otvoren` (counted on the Predračuni tab, Otkaži allowed), with
  the cancelled ПП and its ПР in its history. Nothing is sent for the РП.
  - There is no IZDAJ ISPRAVAN RAČUN (user, 2026-12-15, ADR-0025): the cashier realizes the
    open predračun again from `Vrsta računa` → `Račun po predračunu` (reference to the same
    РП), or cancels it (РР) and issues a new one when its items were wrong.
- **Poništavanje of every АП of an advance from a predračun** (the chain becomes `Poništen`,
  ADR-0029): the predračun goes back to `Otvoren` (user, 2026-12-15). Cancelling only a later
  payment leaves it `U avansu`.
- **Poništavanje of the final ПП after an advance from a predračun:** the predračun goes back
  to `U avansu`; the new receipt is made as `Račun po avansu` on the same advance (ADR-0025).
- **Provisional:** whether the PFR accepts a second ПП referencing the same РП is tried on the
  test card (SANDBOX-TESTS 37). If it refuses, the correct ПП goes without the reference and
  `По предрачуну: <РП no.>, <date>` is printed after the PFR text; one place in the core
  decides it.

## Amendment 2026-12-26: the predračun screens work the same as Račun

Accepted by the user on the boards; the look is in ADR-0021, "Amendment 2026-12-26".

- A predračun has the same totals block as a receipt, at the bottom of the items and at the
  top of the payment card, and takes line and receipt discounts the same way (ADR-0012).
- The `Predračun` card on Naplata has the chip `DODAJ KUPCA` / `IZMENI` and opens `Podaci
  predračuna`.
- `Podaci predračuna` and `Podaci za uplatu` are windows over the dimmed screen; their
  fields and buttons are unchanged.
- Račun po predračunu and Avans po predračunu keep their locks: the lines, the prices and
  the discount come from the predračun.

## Consequences

- Approval gets П13, П5 and П6 (from Otkaži on a predračun with a buyer) from the normal
  flow; no screen exists only for PURS.
- The predračun reuses the Avans card, the Podaci form and Naplata, so there is one new form
  (`Podaci za uplatu`) and one tab in Računi with a count of the open ones.
- Settings (Podešavanja → Firma) gain the company's bank account and the default validity (8, 15, 30 or 60 days)
  (the bottom text, phone and e-mail were dropped 2026-12-15, K-14). Name, PIB and address are shown read-only, from the PFR.
- The paper always shows a payment line (`Пренос на рачун: 0,00`), because the PFR writes it.
- A predračun issued on one till can't be used on another until the multi-till follow-up.

## Open, for the sandbox and PURS (PURS-QUESTIONS.md 29–31)

- **29:** the payment element on an РП and an РР: is amount 0 accepted, and which type is
  expected?
- **30:** АП made from a predračun: Pravilnik čl. 11 t. 5 says to show the reference, PURS
  help forbids it. Until answered, the АП carries none.
- **31:** must an РР carry a buyer ID when its РП had none, and must it be given to the buyer?

## Alternatives considered

- **An always-visible Predračuni menu:** rejected, predračuni are rarely used.
- **A `Predračuni (n)` menu item shown only while one is open:** first chosen, then dropped
  (2026-12-10): the Predračuni tab in Računi reaches the same list, and its count keeps the
  reminder.
- **Skipping Naplata:** rejected, the buyer is entered only there.
- **An unsigned "ponuda" from the till:** rejected, a predračun from an ESIR is an РП.
- **Locked items on → Račun:** replaced by editable items that drop the link after a warning.
- **Otkaži without an РР (only in `esir.db`):** rejected 2026-12-10. Legal, but SUF would keep
  the predračun open while we show it cancelled.
- **Asking the cashier whether to send the РР:** rejected, a choice the cashier can't judge.
- **Reference to the РП on the final ПП after an advance:** impossible, the field must hold
  the АР; the predračun is shown as text.
- **Deferred payment (goods first):** not supported in this version.

## Amendment 2026-12-27: ЕСИР време only on an АП (decided 2026-12-22, audit N-I)

- The ESIR sends `dateAndTimeOfIssue` ("ЕСИР време") only on an Аванс Продаја (ADR-0029). A Предрачун (РП, РР) never
  carries it. Why: the PURS help says "may", the manual-testing guide says it must be off outside
  the АП; we follow the stricter one.
