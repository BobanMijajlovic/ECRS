# ADR-0024: Sales reports and closing the day

- Status: Accepted 2026-12-24
- Date: 2026-12-03
- Updated: 2026-12-10: Rad kasira moved to the web; Zaključi dan logs out the cashier (ADR-0023)
- Updated: 2026-12-11: no CSV export on the till, print stays; tabs moved into the header
- Updated: 2026-12-11: Artikli moved to the web; no report is required by law
- Updated: 2026-12-11: Zaključi dan removed; the till keeps only Presek stanja
- Updated: 2026-12-27 (user): the daily report is back, as on the old fiscal registers: it
  closes the state; Presek stanja shows the same without closing, see "Amendment 2026-12-27"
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

## Amendment 2026-12-27: Dnevni izveštaj and Presek stanja

This replaces "No day closing (Zaključi dan)" and the Presek stanja point above (user,
2026-12-27, from a daily report of an old fiscal register; audit D-28).

- **Two reports with the same content:**
  - **Dnevni izveštaj** sums everything from the previous daily report until now and closes
    the state: after it the counting starts from zero. It is written to the till's database
    with its sums (user, 2026-12-27; `DATABASE.md` §5), never changed afterwards, and can be
    printed again later from the list of earlier daily reports.
  - **Presek stanja** shows the same, from the last daily report until now. It closes nothing
    and can be printed any number of times.
- **Content**, in this order (user, 2026-12-27, after the first boards; modelled on the old
  registers' slip):
  - every tax label with its rate, as the PFR returns them, also the labels this taxpayer does
    not use;
  - turnover per label and in total, then tax per label and in total; a label with nothing
    prints `0,00`. These rows count only the turnover receipts (Promet: sales and their
    refunds), not the advance receipts (user, 2026-12-27; this replaces the "Turnover per
    label (as SUF)" column of ADR-0029 "Reports and presek" on these slips). The advances are
    seen only in the `Avans` block below. The two blocks have no headings (`Promet po oznakama`, `Porez po
    oznakama` are dropped): the totals say what they are;
  - the payment types of the turnover, without a heading, only those that are not zero: one
    amount per type, then the total;
  - below it a block `Avans`: the payment types of the advances, again only those that are
    not zero, one amount per type, then the total. The columns `Promet` · `Avans` · `Ukupno`
    are dropped for these two blocks one under the other (user, 2026-12-27);
  - **refunds:** every amount is net, so no refund gets a row of its own, also not a refund
    of an advance (user, 2026-12-27). Money paid back shows as a smaller amount of its payment
    type, with a minus when more went out than came in (`Gotovina -300,00`);
  - only when the report has at least one advance, a third block `Promet + Avans`: all the
    payment types again, each the sum of the two blocks above, then the total (user,
    2026-12-27). With no advance, neither the `Avans` block nor this one is printed;
  - at the bottom, together: the date and time of the report, the number of receipts, and the
    number of the report. The first and the last receipt are not printed. A daily report prints no period from – to; only the period report
    has one;
  - the print is marked `OVO NIJE FISKALNI RAČUN`.
- **Easy to see and to reach** (user): the menu of the `Vrsta računa` selector on the sale
  screen, where Račun, Avans, Refundacija and Kopija are chosen, has one more entry
  `Izveštaji`, the last one in the right column. Dokumenti has it as a tab too. It shows three large buttons, the first two with the
  old name in brackets on a second line:
  - `ZAKLJUČI DAN SA RESETOM` / `(dnevni izveštaj)`;
  - `IZVEŠTAJ BEZ RESETA` / `(presek stanja)`.
  - `PERIODIČNI IZVEŠTAJ`: the cashier picks the dates from and to on a calendar and one of
    two ways of counting, with a switch in the same window (user, 2026-12-27):
    - **by closed daily reports** (the default): sums the daily reports closed in the period;
      receipts not yet closed by a daily report are not in it. The slip prints which daily
      reports it summed, as their numbers from – to (user, 2026-12-27);
    - **by receipts**: counts straight from the receipts in the database issued from the
      first to the last calendar day of the period, closed or not.
    The slip is the same in both, says which way it was counted, and resets nothing.
    Why two ways (user): the shop should close once a day and start typing again the next
    day, and then both give the same. But that is not enforced, so a closing may come late,
    twice or not at all; then only the count by receipts follows the calendar.
  Each button opens a window that shows the report as the paper slip, with `ŠTAMPAJ` at the
  bottom, the same as the window for a copy of a receipt (user, 2026-12-27).
  Closing asks once before it closes, because it cannot be undone.
- **The report number comes from the database** (user, 2026-12-27; replaces "no report
  number" of the same day): it is the number of the saved daily report's row, so it needs no
  counter kept beside the data. Presek stanja is not saved and has no number.
- **One closing a day is the expected use, not a rule** (user, 2026-12-27): the shop should
  make one report with reset a day, but the till does not forbid more. A second one the same
  day gets its own number and covers what came after the first.
- **A skipped daily report blocks nothing.** The next one covers everything since the previous
  one, however many days. The law asks for no report (see above), so the till does not force
  one (central ADR, "Other laws").
- **Every cashier** may make both reports.
- **Finansijski** stays the period report and still sums by calendar day.
- **Day:** a daily report's period is from closing to closing, not the calendar day. A shop
  open past midnight gets its whole shift in one report.
- Not a fiscal document; the numbers come from the receipts as before (taxes as returned by
  the PFR).
- **Decided 2026-12-27 (user), after the boards:**
  - **Entries:** the three reports open from the `Vrsta računa` menu. The tab `Izveštaji` on
    Dokumenti stays for the list of earlier daily reports. `Izveštaji` in the side menu still
    opens Finansijski.
  - **Finansijski stays:** it alone has the table by day, refunds apart and the base per rate.
  - **After printing** the sale screen shows a short message: `Izveštaj odštampan`, after a
    closing `Dan zaključen`.
  - **Printer not working:** the day is not closed until the report is printed.
  - **Obuka:** the reports work on the training receipts, carry the training mark and do not
    touch the real state or the real numbers.
  - **A second closing the same day:** the confirm adds a line that a daily report was already
    made today, with its time. The cashier may still go on.
  - **`Broj dokumenta` is not in the preview before closing:** the database gives it when the
    report is saved; it is on the print and on a reprint.
  - **One calendar:** the calendars on Prodaja and on Finansijski take the size of the report
    calendar (day 67×64, `ODUSTANI` 60).
  - **Touch height:** nothing active in the report windows is lower than a keypad key, 60 px.
    The same floor goes on every button and switch on the other screens; rows of lists keep
    their heights.
- Still open: counting the cash in the drawer (expected against counted).
