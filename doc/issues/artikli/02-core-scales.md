# feat(scales): scale labels and weighed articles in the core

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 01

## Goal

The till reads scale labels by the shop's switches and handles articles sold by kg or g without a quantity (ADR-0036).

## Acceptance criteria

- `shop_settings` holds:
  - ten prefix switches, 20–29, all on by default;
  - the mass switch, off by default;
  - both are synced per shop (ADR-0006).
- Reading `2X CCCCC MMMMM K`:
  - a wrong check digit or mass 0 gives `Barkod nije ispravan. Skeniraj ponovo.`;
  - the code is looked up first as a barcode, then as a PLU, leading zeros ignored;
  - a non-`kg` article gives `„Hleb“ se ne meri: etiketa sa vage ne važi za njega.`;
  - quantity = grams / 1000, and the price comes from the article.
- A prefix that is off goes to the normal ADR-0013 lookup.
- Turning a prefix on is refused while an article has a 13-digit barcode with that prefix. The answer returns those articles, for the `barkod počinje sa` filter.
- With the mass switch on, a `kg`/`g` article without a typed quantity (PLU, barcode, tile, search) is refused with `„Jabuke“ se prodaje na kg. Unesi masu, pa ×.`. A scale label is never refused. With the switch off, the quantity is 1.
- A 13-digit code starting with 20–29 is never sent as `gtin`.
- The tests listed in ADR-0036 Consequences, including "PLU and barcode both `206`, the barcode wins".

## Out of scope

- Drawing the Prodaja messages (PLANNING 34).
- A scale connected to the till.
- A code length per prefix (PLANNING 32).

## ADR

0036, 0008, 0013, 0012
