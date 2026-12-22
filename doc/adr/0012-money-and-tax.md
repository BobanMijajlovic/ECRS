# ADR-0012: Money as decimals, taxes only from the PFR

- Status: Accepted. Amended 2026-12-02 (price changes and line discounts, how a discount is printed), 2026-12-12 (quantity decimals no longer depend on the unit), 2026-12-22 (who may change a price; no discount note below the end line)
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
- A discount on the whole receipt is spread over its lines before sending, because the PFR
  has no receipt discount.
- **Printing:**
  - The fiscal part shows only the discounted price. TaxCore (Create Invoice) says
    `unitPrice` and `totalAmount` must not include the value of the discount. So there is no
    discount line, no negative amount and no discount text in the item name inside the
    fiscal part, which the ESIR must not change anyway (§9 П2).
  - ~~The discount is printed **below `КРАЈ ФИСКАЛНОГ РАЧУНА`** … one line per discounted item
    (`Popust 10% na Hleb beli: −16,00 RSD`) and then the total discount.~~ **Dropped 2026-12-22**
    (user, audit decision A2, PLANNING 40: nothing beyond the rules is printed): the receipt
    shows only the discounted price; the discount stays on the receipt record and on the screen.
  - A changed price with no discount gets no note: the receipt shows only the new price.
- The list price, the changed price and the discount stay on the receipt record, so reports
  and ESIR Plus can see them (ADR-0020 `receipt.issued`).
