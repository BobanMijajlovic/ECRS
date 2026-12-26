# ADR-0024: Sales reports and closing the day

- Status: Accepted 2026-12-24
- Date: 2026-12-03
- Updated: 2026-12-10: Rad kasira moved to the web; Zaključi dan logs out the cashier (ADR-0023)
- Updated: 2026-12-11: no CSV export on the till, print stays; tabs moved into the header
- Updated: 2026-12-11: Artikli moved to the web; no report is required by law
- Updated: 2026-12-11: Zaključi dan removed; the till keeps only Presek stanja
- Builds on: ADR-0012 (taxes only from the PFR), ADR-0021 (payment types), ADR-0023 (cashier on
  every receipt)

## Context

- A shop needs to know, for a day or a period: turnover per tax rate, and how much money came in
  by each payment type. Cashiers in Serbia are used to a "presek stanja" during the day and a
  daily closing at the end of it, from the old fiscal registers.
- With ESIR and the PFR, fiscalization happens per receipt. These reports are not fiscal
  documents; they are our summaries of receipts already fiscalized.
- The manager also wants to know what sold: quantity and amount per article.
- The design is on the "ECRS Sale Screen Concepts" canvas: `PC-IzvFinansije`, `PC-IzvArtikli`,
  `PC-Zakljucak`, each also on Mali (`S9-*`, 1024×768). `PC-Izvestaj` (Rad kasira) stays
  on the canvas only as a sketch for the web report.

## Decision

- **The till's reports are in Izveštaji**, as tabs: **Finansijski · Presek stanja**.
  **Rad kasira and Artikli are not on the till**; they are web reports (ADR-0023, user's
  decisions 2026-12-10 and 2026-12-11). The law requires no report from the ESIR: PURS,
  *Obaveze obveznika fiskalizacije* 2025-01, p. 34, „не постоји обавеза штампања дневних и
  периодичних извештаја, већ се сви подаци о промету могу претражити у ЕСФ“; guide v1.17 has
  no report requirement.
- **The sales reports show only this till** (the device they are opened on). There is no
  choice of till and no "all tills" total in them.
- **Finansijski** (period report):
  - period: today (default), yesterday, this week, this month, last month, or from–to dates
  - totals: net turnover, VAT, receipts (and refunds), average receipt
  - **per tax rate:** base, VAT, total, net of refunds
  - **per payment type:** sales, refunds, net (what was actually taken)
  - **per day:** receipts, total per rate, VAT, cash, card, other, net, and whether the day is
    no closing column; tapping a day shows the report for that day only
- **Artikli** (web report, same period choice): per article quantity sold, quantity refunded, net
  amount and share; search and sort by amount, quantity or code. Its total equals the net in
  Finansijski for the same period.
- **Presek stanja**, for this till and today (the calendar day, from midnight):
  - turnover from the first receipt today until now: per tax rate base, VAT and total;
    refunds; per payment type the net; receipt and refund counts; from–to time
  - it closes nothing, has no number and can be printed any number of times; the print is
    marked `OVO NIJE FISKALNI RAČUN`
  - its use: the cashier checks the money in the drawer at the end of a shift
- **No day closing (Zaključi dan)** (user's decision 2026-12-11): the law does not require it
  (see above), and a day is the calendar day. There are no closing numbers, no list of earlier
  closings and no "day closed" state; reports by day are on the web.
- **Numbers come from the receipts:** tax amounts are the ones returned by the PFR (ADR-0012);
  payments are what stayed in the till (cash without change, ADR-0021). Reports are computed
  in the ESIR core of the till, from its own receipts.
- **Print, no export:** every report can be printed (`ŠTAMPAJ` in the header of Finansijski; Presek stanja has its own print). No report on the till is
  exported as CSV; if export is needed, it belongs in the web reports. Where print lives may
  still change. The law requires neither (PURS, *Obaveze obveznika fiskalizacije* 2025-01,
  p. 34: „не постоји обавеза штампања дневних и периодичних извештаја“); print is kept because
  cashiers expect it.
- **Layout:** the tabs sit in the header next to the title `Izveštaji`, as on Računi; all tabs
  look the same, the open one is green with white letters.

## Consequences

- One place for all reports; the period choice works the same everywhere.
- A shop with several tills sees each till's numbers on that till; a total for the whole shop
  is not in these reports.
- Presek stanja is per till, because every till has its own cash drawer.
- Without a closing, a refund counts on the day it is made, not on the day of the sale, and
  a day ends at midnight, also for a shop open past midnight.
- Open: counting cash in the drawer at the presek (expected vs counted); whether the presek
  print must follow any wording rule for non-fiscal documents; per-category totals in Artikli (web); a whole-shop report (all tills) in the back office.

## Alternatives considered

- **One daily closing for the whole shop:** simpler, but the cash of each drawer cannot be
  checked.
- **Zaključi dan, a numbered daily closing** (the old fiscal register's Z report): it gave
  each day a fixed end and logged out the cashier, but the law no longer requires it and it
  was one more step for the cashier; dropped 2026-12-11.
- **Separate report pages in the menu:** more menu items; tabs keep them together.
