# feat(items): CSV import and export of the article list

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 01

## Goal

Guide v1.17 Deo 11 П6, mandatory. Import and export as ADR-0035 decides: all or nothing, with every change under the user's control.

## Acceptance criteria

- Export writes `plu;barkod;naziv;jedinica;oznaka;cena;kategorija` with labels in Cyrillic and a decimal comma. The template file has the same columns.
- Stage 1 checks every row, lists every error with row and column, and saves nothing while any error is left. The error messages are the ones in ADR-0035, including:
  - `-` in a required column;
  - a new article without name, label or price;
  - a scale-prefix barcode;
  - a leading `NN:`;
  - a category over 20 characters, or one that takes the shop over 20.
- An empty cell keeps the old value. `-` clears `kategorija`, `barkod` or `jedinica`.
- Tax labels are accepted as Cyrillic, Latin (`Đ`/`DJ`, `E`, `G`, `A`) or their number 1–4.
- New categories and units are one yes-or-no for the whole file, matched by the key.
- A suspended article in the file is asked about before stage 2.
- Stage 2 is a diff per article and field. Each change is decided on its own or for a whole field. The import is confirmed only when every change is decided, and once more at the end.
- A label that is not allowed is a warning, not an error. The article is imported but can't be sold.
- The ADR-0035 example file gives exactly the result in its table.

## Out of scope

- Excel files.
- Import on the web (PLANNING 33).

## ADR

0035, 0034, 0013
