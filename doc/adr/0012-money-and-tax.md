# ADR-0012: Money as decimals, taxes only from the PFR

- Status: Accepted. Amended 2026-12-02 (price changes and line discounts, how a discount is printed), 2026-12-12 (quantity decimals no longer depend on the unit), 2026-12-22 (who may change a price; no discount note below the end line), 2026-12-26 (discount lines are printed again; discount on the whole receipt), 2026-12-30 (a changed tax rate is kept as a new row)
- Date: 2026-11-29

## Context

Floating-point money causes rounding errors. The ESIR must not calculate official tax: the
PFR calculates it and returns the tax items to print. The guide (v1.17 §11 П4) requires
rounding to 2 decimals, half-up.

## Decision

- Money and quantities use `rust_decimal` in Rust and `NUMERIC` in PostgreSQL, never floats.
- Prices are stored **gross** (VAT included). Discounts are applied before sending, so
  `unitPrice` and `totalAmount` are already discounted.
- Quantities have at most 3 decimals, for every article, `kom` and an article without a unit
  included (user's decision, 2026-12-12; it was "defined per unit"). The PFR takes 3 decimals
  for any item (Create Invoice, `quantity`), and nothing in the guide asks for whole pieces.
- Rounding is half-up to 2 decimals, in one place in `pos-domain`.
- Cart totals shown before fiscalization are previews. The receipt's tax items always come
  from the PFR response.

## Consequences

- No rounding drift between devices and the server, which share `pos-domain`.
- The UIs never format or compute money themselves; they show values from the core.

## Amendment 2026-12-02: price changes and line discounts

- The cashier taps a receipt line to change its quantity or price, give it a discount, or
  remove it. Changing a price is mandatory for the Advanced class (guide v1.17 §11 П3).
  Line discounts and removing lines are optional (§10 П3, П4).
  **Who and where** (user, 2026-12-22, audit A5): every cashier, no permission and no PIN;
  only on Prodaja, in the line's Izmena stavke (board S9-Izmena), for that receipt only; the
  catalog price never changes from there (ADR-0034). Lines of a receipt by an advance or a
  predračun are locked (ADR-0029, ADR-0032, 2026-12-15).
- A discount is a percentage or an amount in RSD **per unit**. Taking a fixed amount per
  unit keeps `unitPrice × quantity` exact.
- Limits in the line edit dialog (they apply only to what the cashier enters there, not to
  receipt discounts or discounts that ESIR Plus adds):
  - A percentage discount can't be more than 100%.
  - An RSD discount can't be more than the line's unit price, after any price change.
  - At the limit the item is free, and that is allowed: TaxCore takes items priced 0.00
    (Create Invoice, `labels`).
  - The quantity must be above 0 (at most 3 decimals, for any unit; amended 2026-12-12, it
    was whole numbers for items sold per piece), and a changed price must be above 0. `kom`
    is only a label: a shop may sell half or a quarter of a loaf, so the cashier may type any
    quantity; the **+** / **−** keys step by 1 and − stops before 0 (user, 2026-12-14).
  - While any value breaks a limit, the confirm button is disabled and the dialog shows
    the reason.
- For each line the core keeps the list price, the changed price (if any), and the discount
  type and value. It sends:
  - `unitPrice`: the changed or list price minus the discount, rounded half-up to 2 decimals
  - `totalAmount`: `unitPrice × quantity`, rounded half-up to 2 decimals
- A discount on the whole receipt is applied to each line before sending, because the PFR
  has no receipt discount (amendment 2026-12-26).
- **Printing:**
  - The fiscal part shows only the discounted price. TaxCore (Create Invoice) says
    `unitPrice` and `totalAmount` must not include the value of the discount. So there is no
    discount line, no negative amount and no discount text in the item name inside the
    fiscal part, which the ESIR must not change anyway (§9 П2).
  - The discount is printed **below `КРАЈ ФИСКАЛНОГ РАЧУНА`**, only on a receipt that has a
    discount: one line per discounted item (`Popust 10% na Hleb beli: −16,00 RSD`) and then
    `Ukupan popust`. Dropped 2026-12-22 (audit decision A2), **restored 2026-12-26** (user,
    audit 2026-12-24 D-22): we declare the line discount (§10 П4), and the manual test asks
    that the discount is visible on the receipt. Neither the place nor the text is prescribed
    (`answers/line-discount-and-zero-price.md`).
  - A changed price with no discount gets no note: the receipt shows only the new price.
- The list price, the changed price and the discount stay on the receipt record, so reports
  and ESIR Plus can see them (ADR-0020 `receipt.issued`).

## Amendment 2026-12-26: discount on the whole receipt

- **Percentage only.** An amount in RSD on the whole receipt comes later (PLANNING 54).
- **Who:** every cashier, no permission and no PIN, as for the line discount (user,
  2026-12-27).
- **Where:** the window `Popust na račun`, opened from the totals block on Prodaja and on
  Naplata (ADR-0021, amendment 2026-12-26). On a Račun, a new Avans and a new Predračun. Not
  on a document made from another document (Račun po predračunu, Avans po predračunu, Račun
  po avansu: the discount comes from the source and is locked), not on a Doplata, a refund or
  a cancellation.
- **No limit except the line itself** (user, 2026-12-26): a discount can't be more than the
  line, so the receipt percentage goes up to 100%, as the line discount does. At 100% every
  line is 0.00, which is allowed.
- **Applied per line, after the line discount:** 15% on the line and 10% on the receipt give
  price × 0.85 × 0.90. For each line the core takes the unit price after the line discount
  (already rounded), lowers it by the receipt percentage and rounds half-up to 2 decimals.
  That is the line's `unitPrice`; `totalAmount` stays `unitPrice × quantity`.
- **The discount is a difference of totals, never a sum of discounts** (user, 2026-12-26).
  The core computes each line, adds the lines into the new total and subtracts it from the
  earlier total:
  - receipt discount = total after the line discounts − final total
  - `Ukupan popust` = total at the prices before any discount − final total
  - an item's discount = its line total before the discount − its line total after it
  Nothing is spread, so there is no remainder to place and no price with more than 2
  decimals. The amount may differ by a few para from the percentage of the sum.
- **Printing:** below `КРАЈ ФИСКАЛНОГ РАЧУНА`, after the lines of the item discounts, one line
  `Popust 10% na ceo račun` with its amount, then `Ukupan popust` (item and receipt discounts
  together).
- Nothing in the rules requires, forbids or describes a receipt discount
  (`answers/receipt-discount.md`).
- Goods whose price a law fixes (tobacco, Zakon o duvanu čl. 67) are not blocked from a
  discount, and **the till shows no warning for any discount** (user, 2026-12-26): not for
  such goods and not at 100%. The user manual describes it (central-adr, "Other laws";
  PLANNING 53).

## Amendment 2026-12-30: a changed tax rate is kept, not overwritten

- **The till keeps every rate a tax label has had** (user, 2026-12-30). When the PFR sends
  another rate for a label, the till writes a new row with the date from which that rate is
  used; the earlier rows stay.
- The rate in use is the newest row of the label. The rows go to our server with the sync,
  like the other catalog data.
- **A label is 1 to 4 characters** (user, 2026-12-30), stored exactly as the PFR returns
  it. Today's labels are one letter each, but no rule fixes that
  (`fiscalization-serbia/answers/tax-label-format.md`), so the till leaves room.
- **A rate has at most two decimals** (user, 2026-12-30). It is stored as the percent
  × 100, a whole number from 0 to 10 000 (20 % = 2000; 2,20 % = 220).
- **When the PFR sends new rates, the whole new set is saved** and holds from that date.
  A label that is not in the new set is kept, for the old articles and the old sales, and
  is marked as no longer returned. An article with such a label can't be sold until it
  gets a label that is defined (ADR-0034, the article's tax label).
- This follows `ecrs-database` section 6 ("a rate the PFR sent" is a new row). The shape of
  the table (what `tax_labels` keeps and what the row per rate holds) is written with the
  schema and reviewed there.
