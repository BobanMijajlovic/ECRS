# feat(ui-artikli): article list

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 01

## Goal

The Artikli screen on the till as on the canvas board **Artikli**, Mali 1024×768.

## Acceptance criteria

- Header: the counts, the warning button `⚠ N` (only while there are articles that can't be sold), a 68×48 gear, and `NOVI ARTIKAL`.
- Search by name, PLU and barcode. Filters Kategorija, Oznaka (with `· ne prodaje se`) and Status. The chip `barkod počinje sa 23` appears only when opened from the Vaga dialog.
- A row opens the article. The barcode shows under the PLU. A suspended article has a yellow `Suspendovan` chip. A label that can't be sold shows as a red chip.
- `Artikli koji ne mogu da se prodaju` lists each article with its reason and has `ZATVORI`.
- `scan_touch.py` passes and the ecrs-screens rules hold: nothing under 48 px, capital action buttons, no button shadows.

## Out of scope

- Stock.
- Reports by article (on the web).

## ADR

0034, 0031
