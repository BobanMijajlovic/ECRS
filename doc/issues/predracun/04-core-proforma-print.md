# feat(proforma): printing the predračun and the РР

- Status: approved by the user, 2026-12-15; not yet on GitHub (no repository yet)
- Area: Predračun
- Depends on: 2

## Goal

What is printed, per ADR-0032 "Printed" (fiscal answer `proforma-print-content.md`).

## Acceptance criteria

- The PFR journal text as it is: nothing left out or changed (`ПРЕДРАЧУН` and `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` at double size come from the PFR).
- **After the PFR text, in a smaller font, never sent to the PFR:**
  - `Важи до: dd.mm.yyyy`;
  - `Уплата на рачун: … · Позив на број: <PFR number>`;
  - `Напомена: …` only when there is one;
  - nothing else (P-03).
- **РР:** only its journal text (P-30b).
- **`Štampaj ponovo`** and a repeated **`Štampaj РР`:** the stored text with `ПОНОВЉЕНА ШТАМПА`; nothing is sent (P-32, P-30b).
- **The АП from a predračun:** `По предрачуну: <РП no.>, <date>`.
- **The final ПП after an advance:** `Последњи аванс: …` and `По предрачуну: …` (P-20).
- Receipt printer only (PLANNING 27).
