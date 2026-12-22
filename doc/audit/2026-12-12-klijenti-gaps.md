# Klijenti: what we have and what is missing (2026-12-12)

Sources: ADR-0021 "Klijenti", "Novi klijent", "Korporativna kartica"; ADR-0006, 0020, 0025, 0029,
0033; PLANNING 9, 12, 20, 23, 26, 31; tests P-07, P-09; canvas `1797091669-df55` (boards
**S9-Klijenti**, **S9-Klijenti-Izmena**, **S9-Klijenti-Novi**, **PC-Klijenti**, dialogs in
`Main.dc.html`); fiscal answer `doc/fiscalization-serbia/answers/buyer-data-klijenti.md`.

## What we have

- **Klijenti page** (main menu after Artikli): a list with search, columns Naziv firme, PIB,
  Matični broj, Računi firme, Korporativne kartice. A tap on a row opens a full-page form. The
  form has the cards Firma, Računi firme and Korporativne kartice, the dialogs `Novi račun firme`
  and `Nova korporativna kartica`, a delete confirmation, and `NAZAD` / `SAČUVAJ`.
- **Shared modals in Naplata:** `Traži klijenta` (search by anything, at most 50 rows), `Novi
  klijent` (type first, all 19 types) and `Vrsta dokumenta`. These are used by the Kupac form,
  Podaci avansa, Podaci predračuna and the Korporativna kartica dialog.
- **Rules decided:**
  - Formats for every buyer ID type.
  - The same type and number can't be saved twice.
  - Account check: 3-13-2 digits with mod-97. No account twice, on any company.
  - The bank comes from the first 3 digits of the account (PLANNING 31).
  - Cards are Aktivna or Blokirana. A blocked card is not offered at the till.
  - Sync goes only through our server (ADR-0006).
- **Fiscal side is covered:** buyer ID `10:PIB` and `50:` card number with payment Vaučer for
  corporate cards. The 19 buyer ID codes in ADR-0025 match guide v1.17 §9.8.

## A. Decisions to make

1. **Who Klijenti holds.** Decided 2026-12-12: every buyer with its document type is shown on
   the page (ADR-0021 updated). Background: on 2026-12-07 the list was for companies with a PIB only. On
   2026-12-08/09 it became every buyer with its document. The Naplata modals follow the new
   rule, but the Klijenti page still follows the old one. So a client saved from Naplata with a
   passport (or a farm with BPG) shows in `Traži klijenta` and never on Klijenti, where nobody
   can edit or delete it. To decide: the Klijenti page shows every type, with the type in the
   list and in the form.
2. **One Novi klijent or two.** Decided 2026-12-12: two layouts (page and modal), one set of fields, rules and messages. The ADR says `+ Novi klijent` on Klijenti opens the Naplata
   modal. The board opens its own empty full page instead, which has no type, requires a bank
   per account and uses other labels. The Naplata modal takes no bank. To decide which one
   wins, and which fields both share.
3. **Deleting or deactivating a client.** Decided 2026-12-12: a saved client and a saved card are never deleted; a client is deactivated (switch Aktivan), a card blocked (ADR-0021). Only accounts and cards can be removed today. PLANNING
   20 leaves open what happens to a company that already has receipts. Proposal: deactivate (it
   is hidden from the searches, and receipts keep their buyer ID), no hard delete once it has a
   receipt.
4. **Till or web.** Decided 2026-12-12: both, synced through our server; the later change wins by `updated_at`. ADR-0020 says business data, customers included, is mainly edited on the
   web. Artikli, stock and reports already moved there (2026-12-11). Klijenti is drawn only on
   the till. To decide: is it the till, the web, or both? If both, a conflict rule is needed,
   because ADR-0006 leaves "shared customers" to "last-write-wins or a new ADR".
5. **The name on a receipt.** Računi searches by the buyer's name (ADR-0033). Does the receipt
   store a copy of the client's name when it is issued, or read it from Klijenti (so a renamed
   or deleted client changes old receipts)? Proposal: keep a copy on the receipt.
6. **Storing JMBG (11, 15) and passport numbers.** Decided 2026-12-12: no JMBG is saved in
   Klijenti; 11 and 15 only on the receipt (ADR-0021 "Novi klijent"). Passports and ID cards
   are still saved. Background: The fiscal rules set no limit on what the till
   stores, but the personal data law (ZZPL) still applies, and PURS says not to use JMBG on
   refunds. To decide: are these stored in Klijenti, or only typed per receipt?
7. **Extra client data:** address, e-mail, phone. Nothing is decided. E-mail matters only if
   receipts or predračuni are sent by e-mail (G-14, PLANNING 27). Proposal: not in v1.
8. **A fixed optional field per client:** for example an embassy (`31:` with `20:` SNPDV or
   `21:` LNPDV), or a refakcija (`11:`). These come from PLANNING 23 and 26 and are not tied to
   a client. To decide: does a client carry its default optional field?
9. **Checking the PIB online and filling the name from NBS** (PLANNING 12, audit G-21). Under
   Law čl. 10а a wrong PIB sends the receipt to another company through SEF. To decide: is this
   in v1, and does Novi klijent fill the name from it?
10. **The monthly Promet Refundacija per company** (PLANNING 20, guide §9.4). One per company
    per calendar month, with buyer ID `10:PIB`, `60:ddmmyyyy_ddmmyyyy` and a reference to the
    last receipt of the period. Its screen, its menu and whether it is in v1 are all open. It is
    the only fiscal duty that Klijenti brings with it.
11. **Matični broj:** Decided 2026-12-12: the check digit is checked (mod 11); whether it may repeat is still open. whether its check digit is checked, and whether it may repeat across
    companies. Neither is decided.

## B. Documents that disagree (to fix once A is decided)

| Where | What |
|---|---|
| ADR-0021 "Klijenti" | Still says "companies with a PIB only" and "edited in the form beside the list". The board shows a full page, and 2026-12-08 widened the list to every buyer. |
| ADR-0021 "Klijenti" | Labels `Sačuvaj klijenta` / `Otkaži` / `+ Dodaj korporativnu karticu`. The board has `SAČUVAJ` / `NAZAD` / `+ DODAJ KARTICU` / `OBRIŠI`. |
| ADR-0021 "Klijenti" | The Avans card search for `Klijent` (at most 5) was replaced by `TRAŽI KLIJENTA` (ADR-0029). It is still in the ADR, and dead code remains in `Main.dc.html`. |
| ADR-0025 "Entering a document" | Says the type is picked from a native dropdown `<select>`. ADR-0021 (type buttons, `OSTALO` and the `Vrsta dokumenta` modal) and screen rule 20 say otherwise. `PC-Avans.dc.html:394` still has the `<select>`. |
| Test P-07 row 49 | `Klijent se dodaje na ekranu Klijenti.` The board shows `Novog dodaj dugmetom ＋.` (Novi klijent from the search, 2026-12-09). |
| Test P-09 rows 49–58 | Only the PIB-only form. Nothing covers the type-first modal, other types, `Klijent sa ovim dokumentom već postoji.`, the bank, or delete. |
| `doc/fiscalization-serbia/FLOW.md` | Its buyer ID codebook lacks 14, 15 and 16. The ADRs have them. |

## C. Not drawn

- Klijenti page:
  - The empty list.
  - Delete or deactivate a client.
  - A non-PIB client in the list and in the form.
  - The sync state: offline, last copy, a change not sent yet, a failure.
  - A save error.
  - Leaving with unsaved changes: `NAZAD` drops edits without asking.
  - A visible reason why `SAČUVAJ` is off. Today it is only a `title`, which a touch screen never shows.
  - The error for a missing `Naziv firme`.
  - A long list (scroll or paging) and the order of the rows.
- No separate boards for `Novi klijent`, `Traži klijenta` or `Vrsta dokumenta`. They open only
  in Play from Naplata.
- No way to edit an existing client from `Traži klijenta`.
- There is no **Klijenti-Info** icon and no `doc/sekcije/klijenti.md` yet. No issues are drafted
  (`doc/issues/` has only Artikli).

## D. Screen rule findings

The touch scan passes on `PC-Klijenti.dc.html` and `Main.dc.html`.

PC-Klijenti.dc.html:

- :26-57: menu labels are 12 px (rule 3).
- :135: the gap between stacked cards is 22 px; it should be at least 28 px (rule 22).
- :182-185: `Aktivna | Blokirana` is a two-part toggle, not a switch (rule 21). It may be
  acceptable as a status choice. To decide.
- :219: the account field has `inputmode="numeric"`, but it needs `-` (rule 11).
- :132: the reason `SAČUVAJ` is off is only a `title` (rules 8 and 10).
- :143-144: the Matični broj error shows from the first digit typed (rule 8).

Main.dc.html, the client dialogs:

- Text of 11–13 px in several places (rule 3):
  - the `KUPAC` tag;
  - the type tiles;
  - `Vrsta dokumenta`;
  - the labels and errors of `Novi klijent`.
- :288: the number field is 22 px; the limit is 20 (rule 3).
- Errors use `#B42318` instead of `#B91C1C` (rule 17).
- :274: the Kupac card label does not follow the card-label spec (rule 22).
- :983-987: the dropdown on the `Novi klijent` type is wrong (rule 20):
  - the chevron is 22 px;
  - the padding is 14;
  - it doesn't rotate.
- :965, :388: native checkboxes should be switches (rule 21).
- :994: the `Novi klijent` number field is not highlighted on error (rule 10).
- :921–1024: these action links are not in capitals (rule 15):
  - `+ Upiši PIB i karticu`;
  - `+ Dodaj klijenta`;
  - `+ Nova kartica`;
  - `+ Dodaj račun`;
  - `+ Dodaj korporativnu karticu`;
  - `Ukloni`.
- :290: check the value of `box-shadow: {{kd.moreBs}}` (rule 23).

Not checked: layout and Esc (no render).
