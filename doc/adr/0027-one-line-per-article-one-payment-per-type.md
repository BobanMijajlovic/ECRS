# ADR-0027: One line per article, one payment per type

- Status: Accepted 2026-12-24. Amended 2026-12-27 (payments are no longer merged)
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
    A discount on the whole receipt does not make lines different: it applies to every line,
    so merging goes on as without it (2026-12-26).
- **Payments are not merged** (user, 2026-12-27, audit decision D-23; this replaces "One
  payment per type" below, which stays only as history). Every entered payment is its own
  row: on the payment card, on the receipt and as its own `payment` entry to the PFR.
  Gotovina 100, then Gotovina 200 are two rows.
  - Why: we declare split payment (guide v1.17 part 10 П8), and the PURS manual test asks for
    "бар један начин плаћања поновљен на истом рачуну". The guide allows it: "исти тип или
    износ плаћања може да се појави више пута". No rule forbids a repeated type
    (`fiscalization-serbia/answers/split-payment-and-change.md`).
  - The **X** on a row removes that one payment.
  - Change is still worked out from all the cash of the receipt together, in any order
    (ADR-0021, "Payment rules"): on a receipt of 1.000, cash 100 and cash 200 leave 700; a
    card payment of 800 is accepted (change 100), 1.000 is accepted (the 300 cash goes back),
    1.001 is refused.
  - **The rows are only how payments are shown; the core still counts per type** (user,
    2026-12-27). Everything worked out from payments stays as it was, on the sum of each
    type: what is left to pay, the change, the refund limits per type (ADR-0030), the
    reports. Cards count as one amount, cash as one amount.
  - **Change is taken from the cash as a whole**, not from one cash row. A cash row is never
    sent to the PFR as 0,00.
  - **What the PFR gets** (user, 2026-12-27): the payments as they were typed, one `payment`
    entry per row. Only when there is change, the cash goes as one entry with the amount that
    stays in the register (TaxCore Create Invoice, `payment`), and as none when nothing
    stays. On a receipt of 1.000: cash 100 + cash 200 + card 700 is sent as three entries;
    cash 100 + cash 200 + card 800 (change 100) as Cash 200 and Card 800; cash 100 + cash 200
    + card 1.000 (change 300) as Card 1.000 only.
  - Once the receipt is paid in full, no further payment is taken (ADR-0021, "Paid in full").
  - Lines of the same article are still merged, as above.
- ~~**One payment per type.**~~ A second payment of a type already on the receipt is added to that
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
