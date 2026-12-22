# RF-05 Several refunds of one receipt

D. Again later · [all refund tests](README.md)

A receipt can be refunded several times, each time other lines or part of a line, until
nothing is left (ADR-0025 "Several refunds of one receipt"). The receipts:
[slucaj-1](slucaj-1/README.md).

## What is left, after each refund

| After | Stolica (6) | Sto (1) | Štof (2,5) | Cash left (17.993,00) | Card left (40.000,00) | Nađi račun |
|---|---|---|---|---|---|---|
| ПП `…-30` | 6 | 1 | 2,5 | 17.993,00 | 40.000,00 | no `Vraćeno` |
| ПР1 `…-41` (2 chairs, cash) | 4 | 1 | 2,5 | 7.995,00 | 40.000,00 | `Vraćeno 9.998,00` |
| ПР2 `…-57` (1 chair + 1 m, card) | 3 | 1 | 1,5 | 7.995,00 | 33.801,00 | `Vraćeno 16.197,00` |
| ПР3 `…-66` (the rest) | 0 | 0 | 0 | 0,00 | 0,00 | disabled, `Ceo račun je vraćen` |

## On Prodaja, before ПР2

| Check | Result |
|---|---|
| the source line | `Račun Y9ANWU3Y-Y9ANWU3Y-30`, under it `već vraćeno: ПР …-41`; the ПР tappable to view |
| `Stolica Oslo` | quantity 4; under the name `vraćeno 2` in red |
| `Sto Oslo`, `Štof Lana /m` | 1 and 2,5, nothing extra |
| the item dialog on Stolica | `Najviše 4 kom`; typed 5 stops at 4 |
| the payout | `Gotovina do 6.199,00` for a 6.199,00 refund; 7.995,00 left in cash |

## Before ПР3

| Check | Result |
|---|---|
| the source line | `već vraćeno: ПР …-41 · ПР …-57` |
| `Štof Lana /m` | 1,5; under the name `vraćeno 1` in red; `Najviše 1,5 m` |
| the payout | `Gotovina 7.995,00` + `Platna kartica 33.801,00`, exactly the rest of each |

## In Dokumenti

| Check | Result |
|---|---|
| `…-30` | under `Veze` all three: `ПР …-41`, `ПР …-57`, `ПР …-66`; in its items each returned part marked with its ПР |
| each ПР | links to `…-30`; КР1 links to ПР1, КР3 to ПР3 |

## The core checks again

The UI never offers these; the core refuses them anyway, nothing sent to the PFR:

| Request | Error |
|---|---|
| after ПР1, Stolica 5 | `REFUND_QTY_OVER_LEFT` |
| after ПР1, Gotovina 8.000,00 | `REFUND_PAYMENT_TYPE_NOT_PAID` (7.995,00 left in cash) |
| after ПР3, any line | `REFUND_NOTHING_LEFT` |
| the same refund sent twice (a retry) | one ПР only, checked by `RequestId` ([slanje.md](../slanje.md)) |

## Reports

Each ПР counts on the day it is made, under its payout type (ADR-0024): 05.12. cash −9.998,00;
08.12. card −6.199,00; 12.12. cash −7.995,00 and card −33.801,00. Stock: the returned
quantities go back in (ADR-0020).
