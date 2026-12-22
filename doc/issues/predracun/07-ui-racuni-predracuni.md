# feat(ui-racuni): Predračuni tab

- Status: approved by the user, 2026-12-15; change approved 2026-12-15 (cancelled predračun, РР, no payment); not yet on GitHub (no repository yet)
- Area: Računi
- Depends on: 2, 4, the Računi screen (no issue yet)

## Goal

Boards **Računi · tab Predračuni**, **broj na tabu**, **Otkaži** (ADR-0032 "Where predračuni live", "Actions on an opened predračun").

## Acceptance criteria

- **The rows:** every predračun on this till, with its status in the row; the tab reads `Predračuni N` while N are open, and has no number when there are none.
- **The detail:** items, buyer, `Važi do`, the account, `Poziv` (the PFR number), and the chain (РП → ПП, or АП → АР → ПП).
- **Actions:**
  - **→ RAČUN** / **→ AVANS** open Prodaja as `Račun po predračunu` / `Avans po predračunu` and switch to the Prodaja menu;
  - **OTKAŽI** opens `Otkazati predračun …-N? Poreskoj se šalje storno (РР).` with [Otkaži i štampaj] [Otkaži bez štampe] [Nazad], plus the wait dialog;
  - **ŠTAMPAJ PONOVO** and **ŠTAMPAJ РР**.
- **Which actions are shown:** OTKAŽI only while the predračun is open and nothing is linked; → AVANS only with the Advanced class.
- **A cancelled predračun** offers only **ŠTAMPAJ РР** (P-30b).
- **The РР is no row of its own:** the cancelled predračun's detail shows `Storno РР …-N · dd.mm.yyyy`; searching the РР's number or QR finds and selects that predračun (P-30d).
- **No payment shown for a predračun:** the row shows the amount in grey with no payment type; the detail has no payment part (P-35).
- `scan_touch.py` passes.
