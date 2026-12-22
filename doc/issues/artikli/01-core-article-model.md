# feat(items): article model and rules in the core

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: none

## Goal

The `items`, `categories` and `units` tables in `esir.db` and every Artikli rule in `pos-domain`, so the UI only sends commands (ADR-0020).

## Acceptance criteria

- `items`:
  - `code` (PLU 1–99 999 999, leading zeros ignored, unique per company);
  - `barcode` (optional, digits, ≤ 15, unique);
  - `name` (≤ 40);
  - `unit` (optional, NULL = `kom (bez štampe)`);
  - `category_id` (optional);
  - `tax_label`, `price` (gross, 2 decimals);
  - `active`, `deleted_at`;
  - `origin_till`, `created_by`, `created_at`.
- The core refuses to save an article without a name, a price, a tax label, and a PLU or a barcode.
- `items.name` has a `CHECK` against a leading `N:` / `NN:` (also `10 :`). The core does the same check last, on every write. Tests: `5:`, `10:`, `00 :`, `  12:` are refused; `100 g Kafa` and `Kafa 10:30` pass.
- Categories:
  - at most 20 per company, each name ≤ 20 characters;
  - unique by the ADR-0035 key (lower case, `č/ć→c`, `š→s`, `ž→z`, `đ→dj`, everything that is not a letter or digit dropped);
  - deleted only when no article uses one.
- Units:
  - `kom`, `kg`, `l`, `m` are built in and never deleted;
  - the shop's own units match `^[A-Za-zČĆŠĐŽčćšđž][A-Za-zČĆŠĐŽčćšđž0-9]{0,2}$`, are unique by the same key, and are deleted only when unused.
- The receipt name is `Naziv /unit`, or just `Naziv` when `unit` is NULL.
- Tax labels:
  - come from `/status`, and each has an `allowed` flag that Artikli only reads;
  - an article can't be saved with a label that is not allowed;
  - an article whose label is not allowed, or is no longer returned by the PFR, can't go on a new line.
- Suspend and delete:
  - a suspended or deleted article is refused on a new line;
  - delete only sets `deleted_at` and frees the PLU and barcode;
  - issued receipts keep their own copy of the line.
- A 13-digit barcode starting with a scale prefix that is on is refused on every write.
- Every rule has a test in `pos-domain`.

## Out of scope

- How the `allowed` flag is set (PLANNING 24).
- Sync with the web (PLANNING 33).
- Stock (PLANNING 29 c).

## ADR

0013, 0034, 0012, 0020
