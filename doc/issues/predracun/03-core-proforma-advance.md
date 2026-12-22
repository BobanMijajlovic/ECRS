# feat(proforma): advance from a predračun

- Status: approved by the user, 2026-12-15; not yet on GitHub (no repository yet)
- Area: Predračun
- Depends on: 2, the advance chain core (ADR-0029, no issue yet)

## Goal

`Avans po predračunu` and its chain: case 2 of ADR-0032 "The two cases".

## Acceptance criteria

- An АП from a predračun carries **no** reference (provisional, PURS 30, decided in one place).
- The predračun moves to `u_avansu`; it may get several АП (P-21).
- The final ПП references the АР (ADR-0029), and the status becomes `realizovan` (P-20).
- `Račun po predračunu` ↔ `Avans po predračunu` keeps the link (P-15).
- **After `Refundacija avansa` of the whole available amount:** the core asks for `otkaži` or `ostavi otvoren`:
  - `otkaži` → РР without printing, `otkazan`;
  - `ostavi otvoren` → `otvoren`, with the cancelled chain in its history;
  - a partial refund asks nothing (P-23).
- Only with the Advanced class (P-24).
- Unit tests for scenario C.
