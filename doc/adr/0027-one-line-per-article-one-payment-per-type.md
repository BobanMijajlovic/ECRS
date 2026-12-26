# ADR-0027: One line per article, one payment per type

- Status: Accepted 2026-12-24
- Date: 2026-12-04
- Builds on: ADR-0003 (`qty × PLU`), ADR-0012 (prices and discounts), ADR-0021 (payment screen)

## Context

- A cashier often adds the same article more than once on a receipt: 5 pieces, then other
  articles, then 3 more of the first one.
- Many registers add a new line each time. The receipt gets longer, the buyer can't see how
  much of an article they bought, and a refund later has to find the article on several lines.
- The same happens with payments: two cash payments show as two rows.

## Decision

- **An article already on the receipt is not added as a new line.** Its quantity is added to
  the existing line: 5 + 3 = one line with 8.
  - The line keeps its place on the receipt. The sale screen scrolls to it and highlights it
    for a moment, so the cashier sees the quantity change.
  - Weighed articles add up the same way (1,250 kg + 0,480 kg = 1,730 kg).
  - **A line is merged only if it has the same article, the same unit price, the same discount
    and the same tax label.** If the price was changed or a discount was set on the existing
    line, the new pieces go on a separate line. Merging would otherwise change the price of
    pieces already counted, and a fiscal line has one `unitPrice` (ADR-0012).
- **One payment per type.** A second payment of a type already on the receipt is added to that
  payment's amount: Gotovina 1.000 + Gotovina 500 = Gotovina 1.500.
  - The payment card on Naplata shows one row per type, and its **X** removes that type's
    whole amount (ADR-0021).
  - Change is worked out from the summed cash.
  - The PFR gets one `payment` entry per type.
- **The ESIR core merges**, when a line or a payment is added, not the UI. Desktop, phone and
  ESIR Plus all behave the same, and the receipt stored and sent to the PFR is already merged.

## Consequences

- Shorter receipts, and the buyer sees the total quantity of each article at once.
- A refund (ADR-0025) finds each article on one line of the original.
- The quantity on a line can grow while the cashier is somewhere else on the receipt. The
  highlight shows where it went.
- Removing "the last 3 pieces" means lowering the line's quantity, because they are no longer
  a line of their own.

## Alternatives considered

- **A new line for every entry, as on many registers:** easier to undo the last entry, but this
  is the long receipt cashiers and buyers complain about.
- **Merge only when the same article is entered twice in a row:** the case in the Context (5,
  other articles, 3 more) would still give two lines.
- **Merge lines even with a different price:** would change the price of pieces already
  counted, or need two prices on one fiscal line, which the PFR doesn't allow.
