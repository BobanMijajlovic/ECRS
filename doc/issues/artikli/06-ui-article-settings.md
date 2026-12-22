# feat(ui-artikli): Podešavanja artikala

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Artikli
- Depends on: 01, 02, 03

## Goal

The settings screen as on the canvas boards **Podešavanja artikala**, **Etikete sa vage**, **Kategorije**, **Nova kategorija** and **Jedinice mere**, with no scroll on Mali.

## Acceptance criteria

- The **Uvoz i izvoz** card has `PREUZMI ŠABLON`, `IZVEZI` and `UVEZI`.
- **Kategorije** and **Jedinice mere** cards:
  - the count, and `+ DODAJ` in the top right corner (disabled at 20 categories);
  - the first 5 names, then `… i još N · prikaži sve`.
- The add dialog has one field, a message, and `OTKAŽI` / `DODAJ`.
- The "all" dialog has two columns and no scroll; names are renamed in place, `×` deletes an unused one, and `ZATVORI` closes it. It has no `+ DODAJ`.
- The **Vaga** card:
  - shows the prefix summary and `PODESI`, which opens the 20–29 dialog with a switch per prefix and the collision warning with `PRIKAŽI ARTIKLE`;
  - has the switch `Artikal na kg ili g samo sa otkucanom masom` right on the card, saved when pressed.
- Changes are saved at once and sent to the tills.
- `scan_touch.py` passes, and a visual check confirms there is no scroll on 1024×768.

## Out of scope

- Setting tax labels as allowed or not.

## ADR

0034, 0036, 0031
