# feat(ui-klijenti): client list

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

The list as on the canvas board **Klijenti**.

## Acceptance criteria

- Columns `Naziv`, `Dokument` (code, short name, number), `Računi`, `Korporativne kartice`; `—` where a type has none.
- Header with the count `N klijenata · N korporativnih kartica` and **+ NOVI KLIJENT**.
- One search over name, document number, matični broj, `Dodatno`, account and card; a hit found only through a matični broj, `Dodatno` or a card shows that under the name.
- An inactive client is greyed with `neaktivan` and is still found.
- A tap on a row opens the client's form (issue 5).
- Long and short side menu (ADR-0031).
- `scan_touch.py` passes.
