# feat(ui-klijenti): client form (Novi klijent, Izmena klijenta)

- Status: approved by the user, 2026-12-12; changes approved 2026-12-13; 2026-12-22: `E-mail` field and the choice `Račun kupcu` (`Samo štampan`, `Samo elektronski`, `Elektronski i štampan`) on every type (ADR-0021), boards by the ecrs-screens agent; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

The form as on the canvas boards **Novi klijent · ista strana, prazna**, **Izmena klijenta**, **Izmena klijenta · strano lice (30)**, **Izmena klijenta · budžetski korisnik (12)** and the two **Brisanje** boards.

## Acceptance criteria

- The card label and the name label follow the type's group (`Firma`, `Budžetski korisnik`, `Poljoprivredno gazdinstvo`, `Fizičko lice`, `Strano lice`).
- `Vrsta dokumenta` opens the 19-type picker; 11 and 15 are disabled with `JMBG se ne čuva — upiši ga na računu.`; for a saved client the types it can't take are disabled with their reason (`Sačuvan klijent menja vrstu samo između 10, 12 i 14.`, `Klijent ima korporativne kartice.`).
- The name with its label above the field (full card width); the number, `JBKJS` and the slot (`Matični broj` / `Dodatno`) one per row, label beside the field, except the read-only number of a saved 13, 20–23, 30–36 or 40, drawn like the name (label above, full-width field); a label too long for its column wraps to a second line, never cut with `…`; a required field's `*` on the same line as its label.
- Every message from the ADR, under its field, the field highlighted.
- A saved client: the locks of issue 1 shown read-only (the number always; the name editable for every type; `JBKJS` editable on 12); no explanatory lines on the form (PLANNING 37).
- The `Aktivan` switch in the page header on Izmena, no hint under it.
- The card `Brisanje klijenta` in the right column (under `Računi` when there is one), holding only `OBRIŠI KLIJENTA`, rendered only when `dodat_na_kasi` is true and the client has no receipts; it asks `Obrisati klijenta?` (name, type, number, `Ovaj klijent će biti izbrisan.`, `OTKAŽI` / `OBRIŠI`) and returns to the list with `Obrisano: <naziv>`.
- The `Računi` card only for 10, 12, 14 and 16, not rendered for the others (bank filled from the first 3 digits); with neither `Računi` nor `Brisanje klijenta` there is no right column and the first card spans the full width; and the `Korporativne kartice` card: a row (or its pencil) opens `Izmena kartice` (note editable, number read-only, `Aktivna` switch, `OBRIŠI` only for a card never used for a payment, else disabled with `Kartica je korišćena za plaćanje — može samo da se blokira.`); the status as text, `Blokirana` in red; the note only with 0 or 1 card (0: `Klijent nema korporativnih kartica.`); `+ DODAJ KARTICU` always at the bottom; the list scrolls inside the card, which takes only the height it needs.
- Every dialog has its title as a chip on its top edge.
- `SAČUVAJ` stays off until the form is valid and something changed; `NAZAD` drops the changes.
- `scan_touch.py` passes.
