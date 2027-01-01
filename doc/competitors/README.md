# Competing POS systems

How other Serbian fiscal systems solve what we are building. Ask through the `competitor-docs`
skill. Our ADRs and requirements stay the truth; what is here only helps to find missing
requirements and edge cases.

- `answers/`: what was found, one file per topic (in git).
- `sources/`: the vendors' public pages, manuals and API specifications as text (not in git, it is
  their content). Download or refresh, about two minutes:
  `uv run --script .claude/skills/competitor-docs/fetch_sources.py [system]`

## What each system offers (looked at 2027-01-01)

| System | Main sources | Good for | Limits |
|---|---|---|---|
| **Teron** | Retail manual and HoReCa manual (web, updated 2026-12-27, with many screenshots), API documentation (api.teron.rs) | The closest to us: till, cashiers and rights, advances, cash drawer, catalog, variants, stock, portal, L-PFR | No OpenAPI file, the API is described on a page |
| **BokaPOS** | API guide and OpenAPI specification, user manual 1.0.1 (13 pages) | API design, idempotency, webhooks, errors, advances and refunds, roles, change history | Only remote trade over the V-PFR; no offline work |
| **Tezga** | API guide (40 pages), OpenAPI, FAQ, connection guide, topic pages | Stock, price changes, roles, gift vouchers, behaviour when PURS doesn't answer | Much of it is product and marketing text |
| **Galeb** | G-Winapp manual (57 pages), Windows L-PFR manual (18 pages), user questions | Windows till, advances also from the old fiscal system, suppliers, L-PFR operation, real user problems | 11 question pages are dead links on their site |
| **ePOS** | Online manual (about 40 articles), user manual for ESIR 1.1.4.43 (36 pages), HCC-Z100 till manual v2.3 (2023), questions | Android till, L-PFR, stock | PDF manuals are from 2023 and early 2025 |
| **Interpos** | Technical documentation (26 pages), guide, API page | Small web ESIR, switching to the L-PFR when the internet fails | Small product, little beyond issuing receipts |
| **Halkom** | Product pages and advice | List of what retail shops are offered (KEP, kalkulacija, SEF, web shop) | No manual published; also sells Teron |

## Plan

We go part by part, when a part is being decided or built, instead of one big report up front: a
report on everything ages before we reach most of it.

1. Before a part is designed: run `competitor-docs` with the part and the open questions.
2. The agent writes `answers/<topic>.md`: how they do it, compared with our ADRs, edge cases,
   suggestions, each with its class.
3. We go through the suggestions together. Only what the user accepts goes into an ADR, PLANNING
   or an issue.
4. Anything a competitor claims about the law is checked with `fiscal-docs` first.

Order of topics, following the research brief:

| # | Topic | Covers from the brief |
|---|---|---|
| 1 | Cashiers, rights, shifts, cash drawer | users and permissions, cash register and shifts |
| 2 | Catalog | products, categories, variants, barcodes, prices, discounts |
| 3 | Sale and payment | cart, held receipts, split payment |
| 4 | Refunds, advances, proforma | partial refunds, advances, receipt lifecycle, journal |
| 5 | PFR, offline work, errors | fiscal processor, offline, recovery, duplicates |
| 6 | Devices | printers, scales, payment terminals, activation |
| 7 | Web administration | locations, customers, suppliers, stock, reports |
| 8 | Sync, API, audit, security | synchronization, conflicts, API, audit log, tenants |

When all eight are done, the summary files of the brief (feature matrix, recommendations and the
rest) are put together from the answers.
