# feat(ui-artikli): import and export screens

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 03, 06

## Goal

The import flow as on the canvas boards **Uvoz artikala** (greške, nove kategorije, suspendovani, izmene).

## Acceptance criteria

- The file picker accepts only `.csv`.
- The error screen shows Red / Kolona / Greška i šta da uradiš for every error. Nothing is saved.
- Dialogs for new categories and units, and for suspended articles: accept all or cancel the import.
- The diff screen:
  - new articles are green, changes blue;
  - a tap on a field accepts or keeps it;
  - `PRIHVATI SVE IZMENE` opens `Izmene po poljima`;
  - a label that is not allowed is red, with its warning.
- `POTVRDI UVOZ` asks once more and lists what will be written.
- Export saves the file and says where.
- `scan_touch.py` passes.

## Out of scope

- Import on the web.

## ADR

0035, 0031
