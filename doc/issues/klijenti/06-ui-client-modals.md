# feat(ui-naplata): Traži klijenta, Novi klijent and Vrsta dokumenta modals

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

One set of modals for every place that needs a client: the Kupac form, Podaci avansa, Podaci predračuna and the corporate card (ADR-0021 "TRAŽI KLIJENTA", "Novi klijent").

## Acceptance criteria

- **Traži klijenta**: over the whole screen, the search field focused; at most 50 rows of 64 px; `Svi klijenti: N` / `Pronađeno: N` and `… i još N`; inactive clients left out; the `＋` button opens Novi klijent; a tap fills the caller's fields and closes; **ODUSTANI** only closes.
- **Novi klijent**: the same fields and rules as the form of issue 5; what was typed in the search comes along; saved from a receipt the client is picked at once; from the corporate card the type is fixed to 10; **OTKAŽI** / **SAČUVAJ KLIJENTA**.
- **Vrsta dokumenta**: 19 types in four columns on one screen, **◂ NAZAD** in the last row.
- `scan_touch.py` passes.

## Out of scope

The Kupac form and the Korporativna kartica dialog themselves (Naplata issues).
