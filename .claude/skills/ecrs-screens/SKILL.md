---
name: ecrs-screens
description: Use when designing, changing or reviewing any ECRS screen — a canvas board (.dc.html), a dialog, a filter row, a list, or UI code for the till (Tauri/React or Compose). Covers touch size, capital action buttons, card labels in normal letters, four colours used sparingly, keeping the existing look, readable type (14–20 px), button tiers, keypad and keyboard rules, guarded input, plain messages and the 1024×768 canvas.
---

# ECRS screen rules

The ADRs in `doc/adr/` are the source of truth; this is a digest. If a rule here and an ADR disagree, the ADR wins: report the mismatch. When a design needs something no rule covers, say so instead of inventing a rule.

## Rules

| # | Rule | Source |
|---|------|--------|
| 1 | The canvas has one size only: Mali, 15″ 1024×768 (since 2026-12-09). Every screen is drawn there first and everything must fit. | ADR-0031 "Design order" |
| 2 | **Touch size:** every button and every link is easy to touch, at least **48 CSS px** tall (calendar days 56×56, a dense grid), on every screen: buttons, links (text links in lists and tables too), filter chips, tabs, icon buttons (48×48, also × and row edit icons), switches, inputs, selects. A checkbox's whole label row is ≥ 48; the box may be 22–24. A smaller visible shape only inside a 48 px hit area. **Since 2026-12-27 (user): on the 1024×768 canvas every button and switch is at least as tall as a keypad key, 60 CSS px; rows of lists and the controls inside them keep their heights. Where 60 would cost a counted row or break the fit, leave it and report it. 48 px stays the floor for everything else.** | ADR-0031 "Touch size on every screen" |
| 3 | **Readable type** on the 15″ 1024×768 (4:3) till, 1 px ≈ 0,3 mm: at least **14 px** for everything (labels, captions, counts, hints), **16 px** for the main text (list rows, buttons, fields, dialog text), at most **20 px**. Exceptions only on Prodaja: keypad digits 28, Naplati amount 24, display 20; and the receipt-kind code (ПП, РП…) at the start of a Računi list row, a small chip in its colour with white 11 px bold text (user's decision). One font, Inter; small text weight ≥ 500; grey text at least `#5B6372` on white (contrast ≥ 4,5:1), never the border grey `#AEB4BE`. | ADR-0031 "Type size" |
| 4 | Prodaja button tiers on Mali: A keypad keys 60 / tiles 78; B Naplati 68; C now-and-then actions 48, text 16; D status, cashier 48. Most-pressed is biggest and never moves. | ADR-0031 "Button sizes by use" |
| 5 | The receipt total is always visible, Naplata included. | ADR-0031 |
| 6 | Keypad on the right; receipt and lists on the left. | ADR-0026 §7 |
| 7 | Numbers (quantity, price, amount) come only from our keypad: a numeric field is a `<button>` showing a value, never an `<input>` (or `inputMode="none"`). | ADR-0003 |
| 8 | Prevent, don't refuse: a field accepts only its format while typing; an action that can't be done is disabled; date pickers can't go before the first receipt or after today and default to today. | ADR-0026 §1, §3 |
| 9 | Esc closes only the topmost dialog or clears the typed number; never cancels the receipt, leaves Prodaja or closes the app. | ADR-0026 §4 |
| 10 | Every message is in Serbian, says what is wrong and what to do, names and highlights the field. Codes only behind `Detalji`. | ADR-0026 §8 |
| 11 | The system keyboard fits the field and never hides it; digits-only fields open the numeric keyboard or use our keypad with an `ABC` button. | ADR-0026 §9 |
| 12 | Each payment type has one icon and one colour, the same everywhere. | ADR-0021 |
| 13 | Cashier PIN login only on the sale screen, for tracking, not permissions. | ADR-0023 |
| 14 | The UI only shows and sends commands; the ESIR core holds the state and checks the rules. | ADR-0020 |
| 15 | **Action buttons in capitals:** every button that does something is written in capitals: dialog and form buttons (OK, `SAČUVAJ`, `POTVRDI`, `OTKAŽI`, `NAZAD`, `ZATVORI`, `OTKAŽI I ŠTAMPAJ`) and the action buttons of a panel or list (`KOPIJA`, `POVRAĆAJ`, `→ RAČUN`, `ŠTAMPAJ PONOVO`). Use `text-transform: uppercase`, so the label in code and translations stays normal. Not filters, tabs, menu items, list rows or links to another record. | ADR-0031 "Action buttons in capitals" |
| 16 | **Keep the design:** a change keeps the look the canvas already has: the same colours, radii, borders, fonts, spacing and components. A fix (e.g. a bigger touch area) changes the size, not the style; a smaller visible shape goes inside a 48 px hit area. A new element copies the nearest existing one. Any new look is proposed to the user first, never slipped in. | user's decision, 2026-12-10 |
| 17 | **Four colours, few per screen (modern, calm look):** azure `#075985` (Račun / promet, as on the Račun button of the `Račun | Avans | Predračun` switch) and green `#0F766E` (Avans, and the app's accent: menu, selected filters, main buttons) are the brand colours; dark yellow `#A16207` for Predračun and otherwise only for warnings; violet `#6D28D9` only for Obuka (training mode), so it never looks like a real document (user's decision, 2026-12-10). Each document keeps its colour everywhere it appears (switch, cards, dialogs, tabs, the buyer form): Račun azure, Avans green, Predračun dark yellow (user's decision, 2026-12-10); dark red `#B91C1C` only for delete, cancel, refund and errors. Light tints of the same four for backgrounds, and neutrals (white, greys, text `#14171F`). A screen uses one brand colour for its selected states and main action; yellow and red appear only where something needs attention. No colour-per-category (dots, chips, rows) where text says it; the payment-type colours of ADR-0021 and the shop's own tile colours (ADR-0022) are the only exceptions. Any other colour is proposed to the user first. | ADR-0031 "Four colours" |
| 18 | **One side menu, the same everywhere, three states:** every screen, Prodaja included, has the same side menu: the same eight entries (Prodaja, Avansi, Dokumenti, Artikli, Klijenti, Kasiri, Izveštaji, Podešavanja; no `Kartica`, that is a tab of Podešavanja → L-PFR), the same sizes, long by default. States: long (icon above text, 94 px + 3 px padding a side = 100 px), short (icon only, buttons 64×48 with 4 px padding a side = 72 px; the name as `title` and `aria-label`) and hidden. An icon-only button (« / ») at the bottom switches long and short, with `Skupi meni` / `Proširi meni` only as `title` and `aria-label`, no visible text. Hiding is done only on Prodaja (its title `Prodaja «`); while hidden, every screen shows the same icon-only » button at the left end of its header that brings the menu back (`Prikaži meni` as `title`/`aria-label`). The state is kept on the till (user's decision, 2026-12-24). | ADR-0031 "Side menu" |
| 19 | **Detail panels: total on top, buttons always reachable:** a panel or dialog with a record (receipt, advance, predračun) has three parts: top, fixed: kind and number, then the key data with **Ukupno** as the last row, same type as the others; middle, the only part that scrolls: items in a white box with how it was paid at the end of the box, then links; bottom, fixed: the note and the action buttons. Action buttons are never scrolled out of reach, and the total is not repeated at the bottom. | ADR-0031 "Detail panels" |
| 20 | **Dropdowns:** a choice from a list is a button that opens a list (as `Nivo` on Kasiri, `Kategorija`/`Oznaka` on Artikli), never a native `<select>`. The arrow is a chevron **24 px**, stroke 2.4, `#343A46`, **16 px** from the field's right edge (`padding-right: 16px`, text `ellipsis` so it never runs under the arrow); it turns 180° while open. Options ≥ 52 px, the picked one in green tint with ✓. Options the user may not use (e.g. a tax label the firm can't use) stay in the list, disabled, with the reason in the second line. A list long enough to need managing (categories) opens as a dialog with an add row, not a dropdown. | ADR-0031 "Dropdowns" |
| 21 | **On/off is a switch:** a setting that is on or off is a switch (`role="switch"`, track 56×32, green `#0F766E` on, grey `#8A919E` off, white knob), the whole row ≥ 48 px pressable, never a checkbox. | ADR-0031 "On/off is a switch" |
| 22 | **Every card has a label on its top edge:** a card (white bordered box grouping content) shows its name as a pill on its top border, as `Uvoz i izvoz` on Podešavanja artikala: `<h2>` with `position: absolute; top: -14px; left: 16px; margin: 0; padding: 3px 12px; border-radius: 7px; background: #0F766E; color: #FFFFFF; font-size: 16px; font-weight: 800` (or a fieldset `<legend>` with the same pill), the document's colour where the card belongs to one. **Normal letters, never capitals** (no `uppercase`). Card `position: relative; padding-top: 26px`; ≥ 28 px between stacked cards. No name of its own: use its `aria-label`. Not cards: dialogs, a screen's main list/table, filter bars, keypad. | ADR-0031 "Every card has a label" |
| 23 | **No button shadow:** buttons are flat, with no drop shadow and no press-down effect (no `box-shadow` or `translateY` on a button), main buttons such as `SAČUVAJ`, `POTVRDI`, `+ NOVI …` and `ŠTAMPAJ` included; every button looks and behaves like the others. `.ecrs-press` keeps only the brightness change on hover and press: `.ecrs-press{transition:filter 60ms ease}`, `:hover{filter:brightness(1.15)}`, `:active{filter:brightness(0.9)}`. Remove such a shadow wherever a board still has it. Dialogs and dropdown lists keep their own shadow. | user's decision, 2026-12-11 |
| 24 | **Required star on the label's line:** the `*` of a required field always sits on the same line as the label text, right after it (`Naziv firme *`), never wrapped to its own row. Keep label text and star in one element: in a flex label, `{{ label }} *` as bare text becomes two flex items and the star drops to its own row, so wrap it, `<span>{{ label }} *</span>`, with the input after the span. | user's decision, 2026-12-13 |
| 25 | **Dialog footer:** a dialog's buttons sit in a footer with a thin top line (1 px, divider grey), 10 px above and 10 px below the line. ODUSTANI / NAZAD has ≥ 20 px padding left and right of its text, font 16–18 px. On trial on the S9-Prodaja boards first. | ADR-0031 "Dialog footer" |
| 26 | **One wait screen for every print:** whenever anything is issued or printed (receipt, copy, KR for signature, proforma, report, Kartica avansa, test page), the shared full-screen `PC-Obrada` overlay shows (`<dc-import name="PC-Obrada" title="Štampa se…" sub="Sačekaj, ne dodiruj ekran.">`) until the job ends; it takes every tap. Never a print without it, never a screen's own wait dialog. | ADR-0031 "One wait screen for every print" |
| 27 | **No scrolling at 1024×768:** every screen is laid out so nothing has to scroll on the 15″ till; only a list or table whose length comes from data may scroll, inside its own area, with the title, filters and action buttons fixed. When a pane would overflow, compact it: one card per group instead of a boxed row per value, `dl` rows, one-line notes, fewer gaps. Never accept a scroll as the fix. | user's decision, 2026-12-21 |

Feature screens follow their own ADR (payment 0021, tiles 0022, reports 0024, refunds 0025, card 0028, advance 0029, money back 0030, proforma 0032, articles 0034). Fiscal wording on screens and receipts: use the `fiscal-docs` skill.

## Who does what

- The main conversation, with this skill loaded, talks the design through with the user and
  decides. It does not edit boards itself: it writes each decided change out in full (what, which
  boards, a scratch folder) and hands it to the `ecrs-screens` agent in the background, then goes
  on with the user. When the agent reports, it tells the user the result in short.
- One agent at a time changes the canvas: two would clash on the version. Changes decided while it
  works are collected and sent to the same agent as its next task (a follow-up message), not to a
  new one, so it keeps its context.
- The agent also does reports of how boards look now and reviews before publishing.

## The canvas

- "ECRS · Mali 1024×768 (15″)", slug `4555761e-02eb-4d0e-b043-858bb7683028`,
  https://claude.ai/artifact/9ZaMBtk4scUwAGrF52Q5sV. A Design-type canvas: files under `project/`,
  boards in `project/canvas.json` (`boards`, `order`, `notes`, `pages`; written with indent 1).
- Read files fresh before changing them (`read_file`): the user may have edited them by hand.
- Publish with `publish_files`, mode `patch`, `base_version` = the version you read, only the
  changed files; `remove` to delete one. A new or moved board must not cover another on its page.
- A board with working controls gets `"is_interactive": true`; its controls and links work only in Play.

## Checking a board

Before publishing a changed board:

1. Run the touch scan on every changed component (not the `S9-*` wrappers, which only embed one):
   `python3 .claude/skills/ecrs-screens/scan_touch.py FILE...`
   It resolves `{{z.key}}` heights from the `sm` size table (Mali); pass `--size md` or `--size xl` for the others. `OK: nothing under 48px` means it passed. It reads only inline `height`/`min-height`: an element sized by padding alone is not seen, so look at those by hand.
2. Read the changed markup against rules 3–22 that apply. For rule 15 look at every dialog and form footer; for rule 16 compare with the version before the change (or the nearest screen of the same kind).
3. The scan cannot see layout: a taller element can push content out of the 768 px board. Name the boards whose height grew so they get a visual look.
4. For a full review, run the `ecrs-screens` agent with the changed files.

## The section description

Every section has a point-by-point description in `doc/sekcije/<section>.md` (with a Serbian twin `<section>.sr.md`), an HTML page made from it, and on its canvas page a small info icon before the page title that opens that page (`doc/sekcije/README.md`). Don't update it after each change. When you change a board of a section that has a description, add one line (date, what changed, files) under that section in `doc/sekcije/README.md` "Changes not yet in the description", and at the end of the answer warn in one line that the description is behind the screens and ask whether the section is finished. Only when the user confirms, run the `ecrs-docs` skill with the section, the changed canvas files and an output folder: it runs in its own clean context (the `ecrs-docs` agent), not in this conversation.

## Answer shape

- One line per finding: `file:line — what is wrong — rule # (source)`.
- Then the fix in one line each, smallest change first.
- `No findings` when there are none. Say which rules you could not check (e.g. layout without a render).
