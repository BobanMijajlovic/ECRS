# feat(settings): Podešavanja → Firma

- Status: approved by the user, 2026-12-15; scope changed 2026-12-21 (read-only tab + dialogs, phone/e-mail in); not yet on GitHub (no repository yet)
- Area: Podešavanja
- Depends on: none

## Goal

The company's data and the predračun defaults, as on the canvas boards **Podešavanja · Firma**, **FirmaPrazno**, **FirmaIzmena**, **RacunIzmena**, **PredracunIzmena** and **FirmaKasir** (ADR-0032 Consequences).

## Acceptance criteria

- The Podešavanja screen shell (side menu, header, the list of submenus) with only **Firma** working; the other submenus are shown but not built.
- The Firma tab is a read-only view (2026-12-21): name, PIB, address, naziv kase, phone and e-mail; tekući račun; predračun defaults. Each group has an `IZMENI` button that opens its own dialog (`Izmena podataka firme`, `Izmena tekućeg računa`, `Izmena predračuna`), edited there and confirmed with `POTVRDI`. Nothing is typed on the tab itself.
- Only a manager may open the dialogs; a cashier sees the values with `IZMENI` disabled and `Podatke menja menadžer.`
- PIB must equal the PIB the PFR reports; the dialog says so when it differs.
- Phone and e-mail belong to the firm; the Predračun card has two switches, `Telefon na predračunu` and `E-mail na predračunu`, that take effect at once.
- One tekući račun only; a list of accounts to pick from is deferred.
- **Tekući račun:**
  - 3-13-2 digits, the short form padded with zeros, mod-97 checked;
  - wrong: `Tekući račun nije ispravan.`;
  - empty is allowed, and then a predračun can't be issued (issue 2).
- **Default validity:** 8, 15, 30 or 60 days, default 30, chosen in the `Izmena predračuna` dialog together with the text at the bottom (≤ 160 chars).
- No poziv na broj field: it is the РП's PFR number (ADR-0032).
- The slip preview shows the PFR text ending with `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, then the agreed additions in a smaller font.
- Core: `settings.company.get` and `settings.company.update`, stored in `esir.db`. Only a manager may change them (ADR-0023).
- `scan_touch.py` passes.

## Out of scope

The general "Tekst ispod računa" on receipts (audit N-04); Licenca, PFR, Uređaji, Ažuriranja, O programu.
