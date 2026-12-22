# feat(ui-prodaja): Vrsta računa list with the predračun entries

- Status: approved by the user, 2026-12-15; not yet on GitHub (no repository yet)
- Area: Prodaja
- Depends on: 2 (the Avans entries: 3)

## Goal

The `Vrsta računa` list replaces the switch (ADR-0032, boards **Predračun · Prodaja, PoPredracunu, AvansPo**). This issue builds the list itself; the Avans entries are added with the advance issues.

## Acceptance criteria

- **The button:** one button in the colour of the action (Račun azure, Avans green, Predračun yellow), with the action's icon and a chevron.
- **The list columns:**
  - `Novi dokument`: Račun (default), Predračun;
  - `Iz postojećeg`: Račun po predračunu, Avans po predračunu (with issue 3).
- **`Iz postojećeg`:** opens the picker of open predračuni (one search field), then loads Prodaja.
- **The entries are off on Naplata.**
- **While a predračun is loaded:**
  - the items are read-only and a tap on an item opens nothing;
  - Brzi izbor and Traži are disabled;
  - the `Novi dokument` entries are off;
  - one line reads `Predračun <PFR number>`.
- **The trash button:**
  - no label, only the icon, right of NAPLATI;
  - asks `Očistiti račun?` (NAZAD / OČISTI);
  - afterwards the action is Račun.
- **After any issued document**, the action is Račun.
- Expired: `Predračun je istekao dd.mm. Nastaviti?` (P-14).
- `scan_touch.py` passes.

## Out of scope

Moving the other screens' switch to the list (later issues).
