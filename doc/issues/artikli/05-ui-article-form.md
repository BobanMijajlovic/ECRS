# feat(ui-artikli): article form (Novi artikal, Izmena artikla)

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 01

## Goal

The form as on the canvas boards **Novi artikal**, **Izmena artikla** and **Novi artikal · barkod počinje sa 21**.

## Acceptance criteria

- **Required:** name, price, tax label, and a PLU or a barcode (at least one of the two).
  - `SAČUVAJ ARTIKAL` stays disabled until all of them are entered, and its title names what is missing (`Upiši PLU ili barkod`).
  - Category and unit are optional.
- Naziv: at most 40 characters. The colon after leading digits is refused, with the hint.
- PLU and barcode: digits only.
- Kategorija: a dialog with an add row. A new article starts with `Bez kategorije`.
- Jedinica mere:
  - a dropdown with an add row;
  - `kom (bez štampe)` is first and is the default, then `kom`;
  - the hint is under the field.
- Poreska oznaka:
  - lists every label from `/status`;
  - labels that are not allowed are disabled, with no reason line;
  - **default on a new article:** the label of the last article entered on this till, if it is still allowed; otherwise the first allowed label.
- Price: 2 decimals, with the base and the VAT under it.
- A barcode that starts with a scale prefix:
  - on `SAČUVAJ`, the warning `Ovaj barkod je za vagu` opens, with only `OK`;
  - the barcode field is marked dark yellow, and nothing is saved.
- Previews:
  - the tile looks exactly as on Prodaja: 2 rows, no shadow;
  - the receipt line shows `/unit` only when the article has a unit.
- `Aktivan | Suspendovan`.
- On Izmena:
  - `OBRIŠI ARTIKAL` asks first: `OTKAŽI` / `SUSPENDUJ` / `OBRIŠI`;
  - the category and the unit can be removed (`Bez kategorije`, `kom (bez štampe)`).
- `scan_touch.py` passes.

## Out of scope

- A per-article price-change setting (Račun section, PLANNING 29 b).
- Brzi izbor tiles (ADR-0022).

## ADR

0034, 0013, 0036, 0026
