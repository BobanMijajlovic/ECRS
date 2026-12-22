# Predračun screens and Podešavanja, Mali 1024×768 (design)

Draft for the user's approval, 2026-12-09. A project: about 16 boards in the Mali canvas.

## Intent

Draw what ADR-0032 decided for the predračun, and the Podešavanja screen the side menu already
links to (`href="#"` today), so the company's bank account and the predračun defaults have a
home. Only the Mali canvas (1024×768, `4555761e-…`); the old canvas stays as it is.

## Goals, non-goals

- **Goals:** every predračun step and every Podešavanja submenu as a board; each board works
  in **Play**, where the other states (empty, error, filled) are reached by clicking.
- **Bitni ekrani** (user, 2026-12-09) also get a board of their own, so they are seen
  without Play (list below).
- **Non-goals:** a board per error or empty state; other screen sizes; the Obuka mode; PDF or
  mail (PLANNING 27); a predračun on another till (PLANNING 28).

## Approaches

1. **Picked: the existing pattern.** Predračun is a third mode inside `Main` (like Avans);
   Računi (`PC-Racuni`) gets the filter and the detail; a new component `PC-Podesavanja` with
   a `tab` prop; each board is a thin `S9-*` wrapper that sets props, as all S9 boards do.
   Cost: the side menu is copied in `Main` and each `PC-*` component (15), so the Podešavanja link and
   the `Predračuni (n)` item go into all of them.
2. New boards drawn straight at 1024×768: Naplata and the menu duplicated; every later change
   twice. Rejected.
3. One Podešavanja board switching submenus by click only: the canvas shows one submenu.
   Rejected.

## Boards

New canvas pages **Predračun** and **Podešavanja**.

| Board | Component and props | Shows |
|---|---|---|
| `S9-Predracun-Prodaja` | Main `kind=predracun` | switch on Predračun, header PREDRAČUN, cart |
| `S9-Predracun-Naplata` | Main `pay`, `kind=predracun` | cards PREDRAČUN + UPLATA, no payment column, `ŠTAMPAJ PREDRAČUN` |
| `S9-Predracun-Podaci` | Main `pay`, `kind=predracun`, `form=podaci` | form Podaci predračuna: Važi do (dana or datum), kupac, napomena |
| `S9-Predracun-Uplata` | Main `pay`, `kind=predracun`, `form=uplata` | form Podaci za uplatu: tekući račun, poziv na broj, napomena za uplatu |
| `S9-Predracun-BezRacuna` | Main `pay`, `kind=predracun`, `noAccount` | UPLATA missing, button off with the reason (bitan ekran) |
| `S9-Predracun-PoPredracunu` | Main `fromProforma` | Prodaja after → Račun: header `RAČUN · po predračunu 20` |
| `S9-Predracun-Izmena` | Main `fromProforma`, `warnEdit` | the warning `Izmena prekida vezu sa predračunom 20. Nastaviti?` (bitan ekran) |
| `S9-Racuni-Predracuni` | PC-Racuni `filter=predracun` | list with statuses Otvoren / istekao / U avansu / Realizovan / Otkazan |
| `S9-Predracun-Detalj` | PC-Racuni `open=predracun` | one predračun: items, buyer, važi do, payment details, chain; → Račun, → Avans, Otkaži, Štampaj ponovo |
| `S9-Predracun-Vezan` | PC-Racuni `open=predracun-vezan` | a linked one: Otkaži off, the chain shown (bitan ekran) |
| `S9-Avans-OtkaziPredracun` | PC-Avans `askProforma` | after Otkaži ceo avans: `Predračun 20: otkazati ga ili ostaviti otvoren?` |
| `S9-Podesavanja-Firma` | PC-Podesavanja `tab=firma` | company: name, PIB, address (from the PFR, read only); tekući račun, poziv na broj; predračun: važi dana (30), tekst na dnu predračuna |
| `S9-Podesavanja-Licenca` | `tab=licenca` | state, due date, refresh, move to another device (ADR-0018) |
| `S9-Podesavanja-PFR` | `tab=pfr` | L-PFR / V-PFR, the default, address, PIN, certificate (ADR-0011) |
| `S9-Podesavanja-Uredjaji` | `tab=uredjaji` | printer, scanner, scale, customer display, test page (ADR-0008, ADR-0020) |
| `S9-Podesavanja-Azuriranja` | `tab=azuriranja` | ESIR version, Install now / tonight / later (ADR-0020) |
| `S9-Podesavanja-OProgramu` | `tab=o-programu` | manufacturer, serial number, versions and hash |

The side menu: **Podešavanja** links to `PC-Podesavanja`; **Predračuni (n)** shows only while
at least one predračun is open, last item, and opens Računi with the filter `Predračuni ·
Otvoreni` (no screen of its own: my call, the list is the same).

## Rules carried from ADR-0032 (not reopened)

Račun blue #075985 for both predračun cards; Važi do default today + 30 days, entered as days
or a date; both payment details required, account checked (18 digits, mod 97); amount 0, no
payment buttons; linked predračun can't be cancelled; buyer copied.

## Left to the builder

Exact spacing and copy inside the existing look of each component; mock data (predračun
`K1-20`, Sto 1.000, buyer Gradnja Plus d.o.o.); which submenu fields are editable in Play.
Licenca, PFR, Uređaji, Ažuriranja and O programu show what the cited ADRs list, nothing more.
