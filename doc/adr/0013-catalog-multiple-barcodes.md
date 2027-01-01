# ADR-0013: Catalog items can have many barcodes

- Status: Accepted. Amended 2026-12-01 (finding an item with or without the check digit), 2026-12-04 (the same item entered on two tills), 2026-12-11 (**one barcode per item**, see the amendment below), 2026-12-12 (**the unit is optional**, a chosen unit is always printed, two `kom` options; scale labels, ADR-0036). Partly amended by ADR-0034 (no `allow_price_change` on the article form, unit rules, categories). Amended 2026-12-30 (no `origin_till` and no `created_by` on an article)
- Date: 2026-11-29

## Context

In practice one product often carries several barcodes:
- the manufacturer changed the EAN while old stock is still on the shelf
- different suppliers or importers
- country variants and promo packaging
- an internal label added to the original EAN

The PFR's `gtin` field accepts only a valid GTIN (8–14 digits with a check digit).

## Decision

- An `items` table:
  - `code` is a short PLU, unique per company: **a number** from 1 to 99 999 999 (at most 8
    digits), any one the shop chooses (user's decision, 2026-12-11). Being a number, leading
    zeros mean nothing: `0001` is PLU `1`, `00123` is `123`. It is only for entering the item
    on the keypad; it is not on the receipt and is not sent to the PFR
    - **Not sure (2026-12-11):** Zakon o fiskalizaciji čl. 5 t. 6 puts on the receipt „шифру
      уколико је обвезник фискализације користи за означавање добра“. If that means the PLU,
      the PLU must go on the receipt (probably in the name sent to the PFR), and the 2026-12-04
      amendment can't treat a PLU as free to change. Asked as PURS-QUESTIONS 32; until the
      answer, nothing here relies on the PLU being off the receipt for good.
  - `name` is printed on the receipt; the unit, when the item has one, is appended by the core
    after `/`, e.g. `Sok /Lit.` (guide v1.17 Deo 12 П8, p. 26: „назив артикла одвојен знаком
    дељења од јединице мере (или без у случају комадних производа или појединачне услуге)“)
  - `unit` is **optional** (user's decision, 2026-12-12; it defaulted to `kom`). No unit means
    a piece or a service, and only the name is printed: older tills printed just `Mleko`, and
    many shops never entered units
  - **A chosen unit is always printed, `kom` included; with no unit only the name is printed**
    (user's decision, 2026-12-12). The guide lets a piece go without a unit but does not ask
    for it to be left out, and its own examples show both `Пардон штапићи (ком)` and
    `00: Хаљина` (v1.17 Deo 17, p. 45–52). The core has no special rule that hides `kom`.
  - So the unit dropdown has **two `kom` options**: `kom (bez štampe)`, first and the default
    for a new article, stored as `unit = NULL` and printed as just `Mleko`; and `kom`, stored as
    `kom` and printed as `Mleko /kom`. Reports and the article list show `kom` for both
  - **Warning, so the difference is known:** the two differ only on the receipt, so the article
    form says it under the field (ADR-0034). `kom (bez štampe)` is only for pieces and services:
    an article sold by weight or volume must have `kg`, `l` or `m`, or its receipt lacks the unit
    that Zakon o fiskalizaciji čl. 5 t. 6 requires
  - `tax_label`, `price` (gross), optional `category_id`, `allow_price_change`, `active`
  - `origin_till`: empty for an item made in the back office, otherwise the till it was
    entered on, with `created_by` and `created_at`. It never changes after that, so the back
    office can list "items entered on tills" and check their price and tax label
- **One barcode per item** (amended 2026-12-11; it was an `item_barcodes` table with many):
  - `barcode` on the item, optional, digits only, at most 15; unique per company
  - an item has a `code`, a `barcode` or both, never neither
  - an `is_gtin` flag that is computed, not entered
- The core sends `gtin` to the PFR only when the barcode is a valid GTIN, and never for a
  13-digit code starting with 20–29 (ADR-0036, PURS-QUESTIONS 18).
- A different price or quantity is a **different item**, not another barcode
  (e.g. a single bottle vs a 6-pack).
- Search: exact lookup by barcode or `code`, and FTS5 / prefix search by name.

### Finding an item with or without the check digit

- **The problem:** the same EAN can arrive in different forms, and they get mixed:
  - an imported old database stores EAN-13 **with** the check digit (13 digits), or only the
    12-digit data part
  - a scanner may be set **not to send** the check digit (12 digits for an EAN-13, 7 for an
    EAN-8)
  - a scanner may send a UPC-A as 12 digits, or as an EAN-13 with a leading `0`
  - Excel drops leading zeros, so `0123456789012` becomes `123456789012`
- **When a barcode is saved** (entry, import, sync), the ESIR core keeps the code exactly as
  given, and computes a **GTIN key**: the full GTIN with its check digit, padded with zeros
  to 14 digits. Both are indexed.
  - The key is `items.gtin_key`, unique per company (amended 2026-12-11; it was a small
    `barcode_gtin_keys` table). Codes that aren't GTINs have no key.
  - A code that only makes sense **without** its check digit (7 or 11 digits, or 12 digits
    that fail the UPC-A check) gets the key of the code with the check digit added.
  - **A 12-digit code that passes the UPC-A check gets two keys:** as a UPC-A, and as an
    EAN-13 data part with the check digit added. About 1 in 10 data parts pass the UPC-A
    check by chance, and without the second key they would never match a scanner that sends
    the full EAN-13.
- **When a code is scanned or typed, the ESIR core searches in this order** and stops at the
  first step that finds something:
  1. **Exactly as it arrived,** against the stored code. This also finds internal codes
     (Code 128, PLU).
  2. **As a full GTIN:** if the code is 8, 12, 13 or 14 digits and its check digit is valid,
     its GTIN key against the stored keys. This matches a stored code that lacks leading
     zeros, or has them.
  3. **As the data part without the check digit:** the ESIR core adds the check digit (7 →
     EAN-8, 11 → UPC-A, 12 → EAN-13) and searches that GTIN key. This matches a stored
     code with its check digit when the scanner didn't send it.
- **12 digits can mean two things:** a UPC-A with its check digit, or an EAN-13 without it.
  The ESIR core tries both (steps 2 and 3).
  - One item found: it is used.
  - Two different items: `ITEM_AMBIGUOUS` with both, and the cashier picks one. The import
    report warns about such pairs in advance.
- **To the PFR,** the ESIR core always sends the full GTIN with the check digit, from the GTIN
  key, as 8, 12, 13 or 14 digits, never the data part. The PFR accepts only a valid GTIN.
- **The import report** lists what it did: how many codes had a valid check digit, how many
  were taken as "without the check digit", how many got leading zeros back, and every
  ambiguous pair.
- **Not touched by this:** in-store codes for weight or price (EAN-13 starting with 20–29)
  follow the shop's scale-label rule, and internal codes are matched exactly only.
  - Since 2026-12-12 (ADR-0036): a 13-digit code whose prefix (20–29) the shop has **on** is
    read as a scale label **before** step 1, and its article is found by barcode, then by PLU.
    No article may have a 13-digit barcode with a prefix that is on, so nothing is hidden by
    this. A prefix that is off goes through steps 1–3 as any code.
- **Test cases** (`pos-domain` unit tests), all of which must find the same item:

  | Stored | Scanned | Found by |
  |---|---|---|
  | `8600123456788` | `8600123456788` | step 1 |
  | `8600123456788` | `860012345678` | step 3 |
  | `860012345678` | `8600123456788` | step 2 |
  | `0123456789012` | `123456789012` | step 2 |
  | `96385074` | `9638507` | step 3 |
  | `123456789012` (a data part that passes the UPC-A check by chance) | `1234567890128` | step 2, through its second key |

### Amendment 2026-12-04: the same item entered on two tills

- Every item has one UUID, made by whoever creates it (a till or the back office) and kept
  everywhere (ADR-0006). There is no separate server ID.
- Two tills without internet can enter the same goods, each with its own UUID. The server
  finds and resolves this when the items arrive:

  | The new item has | Meaning | The server |
  |---|---|---|
  | a barcode another item already has | the same goods, entered twice | merges it: `merged_into` = the first item. The tills get the merge by pull; the barcode finds the first item |
  | the same `code` (PLU), but another barcode or none | different goods that took the same free PLU | keeps both; the second loses its PLU (an item may be without one, and there is no "next free" PLU, 2026-12-11) and the back office lists it for the manager to give it another. Without a barcode too, it is found by name until then. The PLU is not on the fiscal receipt, so this is safe |
  | no barcode, a similar name | maybe the same, maybe not | decides nothing. The back office lists possible duplicates, and the manager merges with one button |

- Issued receipts never change, so their lines keep the merged item's UUID. Reports, stock
  and refunds follow `merged_into`.
- With internet, the till asks the server before saving, so none of these cases happen.

### Amendment 2026-12-11: one barcode per item (user's decision)

- **An item has one PLU and at most one barcode.** The cases in Context (an old and a new EAN
  at the same time, two suppliers) are rare in the small shops we serve, and many of their
  items have no barcode at all. When a product gets a new EAN, the shop changes the barcode
  on the item; when two codes really are on the shelf at once, the shop makes a second item.
  - What it costs: in that rare case the product's sales are split across two items in
    reports, and a price change is made on both.
  - What it gains: one field on the form, one column in the import file, one uniqueness
    check, and no import case where an item has more barcodes than the file.
- **Storage:**

  ```sql
  items (…, code, barcode, gtin_key, gtin_key_alt, …)
    UNIQUE (company_id, code)       -- the PLU
    UNIQUE (company_id, barcode)    -- the barcode as written
    UNIQUE (company_id, gtin_key)   -- the same GTIN written another way
    INDEX  (company_id, gtin_key_alt)
  ```

  - `gtin_key` is the full GTIN padded to 14 digits (above). It is **unique**, so
    `0123456789012` on one item and `123456789012` on another are refused when the second is
    saved; they are the same GTIN.
  - `gtin_key_alt` is only for a 12-digit code that passes the UPC-A check: its second key,
    as an EAN-13 data part. That key is a guess, so it is **not** unique; when it matches
    another item, the scan gives `ITEM_AMBIGUOUS` as above.
- **Up to 15 digits** (user's decision): internal codes can be longer than a GTIN. Only a
  valid GTIN (8, 12, 13 or 14 digits with a valid check digit) is sent as `gtin` to the PFR;
  any other code only finds the item on the till.
- The scanning steps, the test cases and the 2026-12-04 amendment stay as they are.

## Consequences

- One scan always finds exactly one item. Sales and stock are not split across duplicate items.
- Since 2026-12-11 no extra table: the barcode and its keys are columns on `items`. Barcode
  lookup is at most three indexed queries.
- Codes with and without the check digit, and with or without leading zeros, always find the
  same item.
- Required by the guide: product list import and export (v1.17 §11 П6).

## Amendment 2026-12-30: an article keeps no `origin_till` and no `created_by`

- **`origin_till` is dropped** (user, 2026-12-30): we work with one till (the one-till
  scope of 2026-12-14), so which till entered an article is of no interest. That an article
  was made on a till, and not on the web, stays as a yes/no flag (ADR-0034, amendment
  2026-12-30).
- **`created_by` is dropped** (user, 2026-12-30): who entered an article is not recorded.
- **The till keeps no `merged_into`** (user, 2026-12-30). An article from the server whose
  code or barcode a different article on the till already has is refused by the till and
  reported on the web (ADR-0006, amendment 2026-12-30, "a pulled row obeys the same
  rules"); nothing is merged on the till.
