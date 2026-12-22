# feat(ui-naplata): Naplata of a predračun

- Status: approved by the user, 2026-12-15; not yet on GitHub (no repository yet)
- Area: Naplata
- Depends on: 1, 2, 5, klijenti 6

## Goal

Boards **Predračun · Naplata, Podaci, Uplata, BezRacuna, NaplataPo, NaplataAvansPo** (ADR-0032 "Issuing").

## Acceptance criteria

- **The screen:** no payment column; `ŠTAMPAJ PREDRAČUN` in place of NAPLATI.
- **Card PREDRAČUN** (`IZMENI ▸`): `VAŽI DO`, `KUPAC`, `NAPOMENA`; it opens **Podaci predračuna**: Važi do as days or a date, the buyer, the note.
- **Card UPLATA:**
  - `TEKUĆI RAČUN` from Firma;
  - `POZIV NA BROJ: broj predračuna (dobija se pri izdavanju)`, read-only;
  - it opens **Podaci za uplatu**: the account, for this predračun only;
  - `Zapamti kao podrazumevano` is on when Firma is empty.
- **No or wrong account:** `ŠTAMPAJ PREDRAČUN` is off, with the reason (P-06).
- **The wait dialog** while the PFR signs and while it prints.
- **From a predračun:** one line at the top, `Predračun <PFR number>`.
- `scan_touch.py` passes.
