# ADR-0031: Screen sizes: three layouts chosen by the CSS viewport, not by inches

- Status: Accepted 2026-12-24. Amended 2026-12-21 (only Mali is worked on, see the amendment)
- Date: 2026-12-07
- Builds on: ADR-0003 (separate desktop and Android UIs), ADR-0021 (payment screen)

## Context

- Until now the canvas drew three fixed screens, 16″ (1920×1080), 11″ (1366×768) and
  9″ (1024×600). They came from a guess, not from what shops in Serbia use.
- The user's survey of what Serbian suppliers sell (21 desktop POS models from Halkom,
  SamproPOS, POS Srbija, PC Office, ePOS; 2026-12-07): 15–15,6″ is 52% of the models, 10,1″
  19%, 7–8″ 14%, 17″ and larger 14%. This is the share of models on offer, not of devices
  sold or installed; no such statistic was found.
- The common resolutions in that offer: 15,6″ at 1366×768 and 1920×1080, 15″ at 1024×768
  (older 4:3 touch POS), 10,1″ at 1280×800, 17–19″ at 1280×1024, 7″ at 1024×600, and phone
  fiscal registers at 720×1280 and up.
- A resolution is physical pixels. The layout sees CSS pixels (dp on Android), and the two
  differ by the system scaling and the device pixel ratio:

  | Device | Scaling | Viewport the layout sees |
  |---|---|---|
  | 1920×1080 Windows | 100% / 125% / 150% | 1920×1080 / 1536×864 / 1280×720 |
  | 1366×768 Windows | 100% / 125% | 1366×768 / 1093×614 |
  | 1280×800 Android 10,1″ | DPR 1 / 1,5 | 1280×800 / 853×533 |
  | 720×1280 phone | DPR 2 | 360×640 |

## Decision

Accepted from the survey (user's decision, 2026-12-07):

- **Supported resolutions: only these four, all P0** (user's decision, 2026-12-07, "od sada
  ovo nas zanima"; it replaces the earlier P0/P1/P2 list):

  | Resolution | Screen | Device |
  |---|---|---|
  | **1024×768** | 15″ | classic tills (4:3 touch POS) |
  | **1280×800** | 10,1″ | compact Android tills |
  | **1366×768** | 15,6″ | standard POS PCs (the main design size) |
  | **1920×1080** | 15,6″ and larger | modern POS PCs |

  1024×600 (7″), 1280×1024, 1600×900 and the phone sizes are not targets any more: nothing is
  designed or tested for them. **Mobile is set aside for now** (user's decision, 2026-12-07):
  the phone app (ADR-0003) and its `M-*` boards are not worked on until it is taken up again.
- **Worked on now: three devices** (user's decision, 2026-12-08, "radimo ovo", "i treća je ova"):

  | Screen | Resolution | Layout |
  |---|---|---|
  | 15,6″ LED | 1366×768 | Srednji (drawn at this size) |
  | 10,1″ HD | 1280×800 | Srednji (check boards `C1280-*`) |
  | 15″ 4:3 | 1024×768 | Mali (drawn at this size) |

  Veliki (1920×1080) is set aside like mobile: its boards stay on the canvas as they are and
  are not changed until it is taken up again.
- **Three layouts, not four** (decision of 2026-12-07, after a check of the devices):
  1280×800 and 1366×768 differ by 86 px of width and 32 px of height, so they share Srednji;
  a fourth layout would only be a second copy to keep in step. Reference devices: Mali, a 15″
  4:3 touch POS (Elo 15E2, Posiflex XT-3815); Srednji, a 15,6″ 1366×768 AIO (Partner Tech
  POS-156M2, EloPOS HD) and a 10,1″ 1280×800 Android till (Sunmi D2 Mini, about 149 PPI, close
  to Android's 160 dpi, so about 1280×800 dp); Veliki, a 21,5″ 1920×1080 monitor. A 15,6″
  1920×1080 (EloPOS Full HD; Sunmi D2s and D3 Pro on Android) is Srednji at Windows' usual
  125%; the Android app sets the density so that it is Srednji too.
- **No layout for one fixed resolution.** The UI picks one of three desktop layouts by the
  viewport it gets, and fills the space it has (the receipt list shows as many lines as fit,
  no horizontal scrolling on the sale screen):

  | Layout | Viewport at least | Covers |
  |---|---|---|
  | **Veliki** (was 16″) | 1920×1080 | 1920×1080 at 100% (21,5″ and larger; a 15,6″ set to 100%) |
  | **Srednji** (was 11″) | 1280×768 | 1366×768 (15,6″), 1280×800 (10,1″), 1536×864 (15,6″ 1920×1080 at 125%) |
  | **Mali** (was 9″) | 1024×768 | 1024×768 (15″) |

  The minimums are the sizes each layout is drawn at, in width (the three columns of Srednji
  need 1176 px with the full menu) and in height (the keypad keys and the payment buttons are
  sized for 1080, 768 and 768; Mali was drawn at 1024×600
  until 2026-12-07, and its boards move to 1024×768). **Extra height** above the minimum goes to the receipt list
  and the payment card (and, on Mali from 120 px more, the payment area fills the column);
  extra width goes to the tiles and the list.

  Below 1024×768, or in portrait, the app is not designed for (the phone app is ADR-0003).
- **Three layouts only, picked by the CSS viewport after the system scaling** (decision of
  2026-12-07, after the second survey: "the app depends on the viewport it gets, not on the
  diagonal or the resolution"). The app runs full screen (Tauri full screen and kiosk, Android
  immersive) and follows the system scaling: Windows picks it by the physical size, so a 15,6″
  1920×1080 at its default 125% gets Srednji with normal type, and a 21,5″ at 100% gets
  Veliki. On Android the activity's density is set so that a 10,1″ 1280×800 till sees
  1280×800 dp (Srednji). The till has a setting `Veličina prikaza: Auto / 100% / 125% / 150%`
  (Auto = the system) for screens that report a wrong size; the rest is PLANNING.md 21.
- **Design order: Mali first.** Every screen is drawn first at 1024×768 (everything must fit
  there), then at 1366×768 and checked at 1280×800 (86 px narrower, 32 px taller).
- **The receipt total is always visible**, on every layout and in Naplata too (on Mali, where
  Naplata hides the receipt list, a row `Ukupno … RSD` above the payments).
- **Input:** touch, mouse and keyboard everywhere, and barcode scanners (keyboard wedge and
  serial). Every function of the sale and the payment can be done from the keyboard (ADR-0003
  key handler, ADR-0026). Interactive elements at least **48×48 CSS px**.
- **Touch size on every screen** (user's decision, 2026-12-10): the 48 px minimum holds on
  every screen and every layout, Mali included, not only on Prodaja. It covers buttons, filter
  chips (period, type, status), tabs, links that act as buttons, icon buttons (48×48, also ×
  and the edit icon in table rows), switches, inputs and selects. For a checkbox the whole
  label row is the target and is at least 48 px tall; the box itself may be 22–24 px. A
  smaller visible shape is allowed only inside a 48 px hit area (the 28 px × in the Kupac
  filter of Računi, the 56×32 switch on Kasiri). Calendar days are 56×56: a grid of 35–42
  targets side by side is easy to miss at 48 (user's decision, 2026-12-10). Every board is checked with
  `.claude/skills/ecrs-screens/scan_touch.py` before it is published.
- **Action buttons in capitals** (user's decision, 2026-12-10): every button that does
  something is written in capitals: the buttons that confirm or close a dialog or a form (OK,
  `SAČUVAJ`, `POTVRDI`, `OTKAŽI`, `NAZAD`, `ZATVORI`, `OTKAŽI I ŠTAMPAJ`) and the action
  buttons of a panel or a list (`KOPIJA`, `POVRAĆAJ`, `→ RAČUN`, `ŠTAMPAJ PONOVO` in Računi),
  as `NAPLATI` and `ŠTAMPAJ RAČUN` already are (ADR-0021). The capitals come from `text-transform: uppercase`, so the label in code and in
  translations stays normal. Filters, tabs, menu items, list rows and links to another record stay as they are.
- **Four colours, few per screen** (user's decision, 2026-12-10; a modern, calm look matters):
  - brand: azure `#075985`, the colour of Račun (promet) on the `Račun | Avans | Predračun`
    switch, and green `#0F766E`, the colour of Avans and the app's accent (menu, selected
    filters, main buttons);
  - dark yellow `#A16207`, the colour of Predračun, and otherwise only for warnings;
  - violet `#6D28D9`, only for Obuka (training mode), so it looks like neither a document nor
    a warning (user's decision, 2026-12-10; white text 7 : 1);
  - each document keeps its colour everywhere it appears (switch, cards, dialogs, tabs in
    Računi, the buyer form): Račun azure, Avans green, Predračun dark yellow (user's decision,
    2026-12-10);
  - dark red `#B91C1C`, only for delete, cancel, refund and errors (it replaces `#B42318`).
  All four are the same depth and carry white text (contrast 7,6 / 5,5 / 4,9 / 6,5 : 1).
  Backgrounds use light tints of the same four; everything else is neutral (white, greys,
  text `#14171F`). A screen uses one brand colour for its selected states and main action;
  yellow and red appear only where something needs attention. No colour per category (dots,
  chips, rows) where the text already says it. Exceptions: the payment-type colours
  (ADR-0021) and the shop's own tile colours (ADR-0022). Any other colour is proposed to the
  user first.
- **Type size:** text, labels and buttons at most **20 CSS px** (user's decision, 2026-12-07).
  What the cashier types and pays with on Prodaja is the exception: the sizes in "Button sizes
  by use" below (keypad digits 32 / 28 px, Naplati amount 28 / 24 px, display 22 / 20 px).
  20 px is about 5 mm on 15,6″ 1366×768, 6 mm on 15″ 1024×768 and 3,4 mm on 10,1″ 1280×800.
- **Side menu, long and short** (user's decision, 2026-12-10): every screen with the side
  menu has two versions: long (icon above the name, 94 px plus 3 px padding a side, 100 px; until 2026-12-17 84 + 8,
  widened so `Podešavanja` fits when selected; the short menu is unchanged)
  and short (icon only, buttons 64×48 with 4 px padding a side, 72 px; the name as tooltip
  and for screen readers). An icon-only button (« / ») at
  the bottom of the menu switches them, with no visible text (`Skupi meni` / `Proširi meni`
  only as tooltip and for screen readers), and the till remembers the choice. Since
  2026-12-24 (user's decision) the menu has a third state, hidden, and is **one menu, the
  same on every screen, Prodaja included**: the same eight entries (Prodaja, Avansi,
  Dokumenti, Artikli, Klijenti, Kasiri, Izveštaji, Podešavanja; `Kartica` is a tab of
  Podešavanja → L-PFR, ADR-0028, not an entry), the same widths (long 100 px, short 72 px),
  the same button heights, and long when nothing has been chosen yet. The till remembers the
  state. Hiding is done on Prodaja, by its title (`Prodaja «`), where the space matters; the
  other screens do not hide it. While the menu is hidden every screen shows, at the left end
  of its header, the same icon-only button (») that brings it back (`Prikaži meni` only as
  tooltip and for screen readers), as Prodaja already does.
- **Detail panels: total on top, buttons always reachable** (user's decision, 2026-12-10): a
  panel or dialog that shows one record (a receipt in Računi, an advance, a predračun) has
  three parts. Top, fixed: the kind and the number, then the key data (issued, buyer) with
  **Ukupno** as the last row, in the same type as the other rows. Middle, the only part
  that scrolls: the items in a white box with how it was paid at the end of the box, then
  the links. Bottom, fixed: the note and the action buttons, which are never scrolled out
  of reach. The total is not repeated at the bottom.
- **Dropdowns** (user's decision, 2026-12-11): a choice from a list is a button that opens a
  list (Nivo on Kasiri, Kategorija and Oznaka on Artikli), never a native `<select>`, whose
  arrow is small and sits too close to the edge. The arrow is a chevron of **24 px**, stroke
  2.4, `#343A46`, **16 px** from the field's right edge; the text ends with `…` before it and
  the arrow turns over while the list is open. Options are at least 52 px tall, the picked one
  in the green tint with ✓. An option the user may not use stays in the list, disabled, with
  the reason in its second line (a tax label the company may not use, ADR-0034). A list that
  needs managing (categories) opens as a dialog with an add row instead.
- **On/off is a switch** (user's decision, 2026-12-11): a setting that is on or off is a switch
  (`role="switch"`, a 56×32 track, green `#0F766E` on, grey `#8A919E` off, a white knob), never
  a checkbox; the whole row is the target and is at least 48 px tall.
- **One wait screen for every print** (user's decision, 2026-12-14; the shared overlay of
  2026-12-13 made global): whenever something is issued or printed, on any screen (a receipt,
  a copy, a КР for signature, a proforma, a report, the Kartica avansa, a test page), the same
  full-screen overlay `PC-Obrada` covers the screen: spinner, a title of what is happening
  (`Izdaje se račun…`, `Štampa se…`) and `Sačekaj, ne dodiruj ekran.` It takes every tap, so
  nothing is pressed twice, and closes by itself when the job is done or fails; the result
  shows after it. No print starts without it, and no screen has its own wait dialog.
- **Dialog footer** (user's decision, 2026-12-14): the buttons of a dialog sit in a footer
  separated from the content by a thin top line (1 px, the divider grey), with 10 px above
  and 10 px below the line. ODUSTANI / NAZAD has at least 20 px padding left and right of
  its text and a readable font (not smaller than the other dialog buttons, 16–18 px). On
  trial on the S9-Prodaja boards first, then everywhere.
- **Every card has a label on its top edge** (user's decision, 2026-12-11): a card (a white,
  bordered box that groups content on a screen) carries its name as a label sitting on its top
  border, as `Uvoz i izvoz` on Podešavanja artikala: a pill `padding: 3px 12px`, radius 7 px,
  green `#0F766E` (the document's colour where the card belongs to one), white text 16 px,
  weight 800, **in normal letters, never capitals** (no `text-transform: uppercase`). It is the
  card's `<h2>` (`position: absolute; top: -14px; left: 16px`) or a fieldset's `<legend>`; the
  card gets `padding-top` 26 px and at least 28 px between cards stacked above each other, so
  the label never covers the card above. A card with no name of its own takes the one its
  `aria-label` gives. Not cards: dialogs (their own title), the main list or table of a screen,
  filter bars and the keypad.
- **Readable type, at least 14 px** (user's decision, 2026-12-10, for the 15″ 1024×768 4:3
  till, where 1 px is about 0,3 mm): everything at least **14 px** (about 4,2 mm): labels,
  captions, counts, hints; the main text (list rows, buttons, fields, dialog text) **16 px**
  (about 4,8 mm). 11–13 px (3,3–3,9 mm) is too small to read from where the cashier stands.
  One font, Inter; small text at weight 500 or more; grey text at least `#5B6372` on white
  (contrast 4,5:1 or more), never the border grey `#AEB4BE`. One exception (user's decision,
  2026-12-10): the receipt-kind code (ПП, РП, ПР…) at the start of a Računi list row is a
  small chip in its colour with white 11 px bold text, so the row's second line can start at
  the left edge.
- **Button sizes by use** (Prodaja, user's decision, 2026-12-08): what is pressed most is the
  biggest and always in the same place. Sizes in CSS px, Srednji (15,6″ 1366×768 and 10,1″
  1280×800) / Mali (15″ 1024×768):

  | Tier | Used | Elements | Srednji | Mali |
  |---|---|---|---|---|
  | A | every article | keypad keys; digits; PLU, C | 72; 32; 24 | 60; 28; 20 |
  | A | every article | Brzi izbor tiles (name, price) | 92 (16, 20) | 78 (14, 18) |
  | B | once a receipt | Naplati (label, amount) | 80 (24, 28) | 68 (20, 24) |
  | C | now and then | Vrsta računa list, Brzi izbor / Traži, groups, RESET, Traži rows and field | 56, text 18 | 48, text 16 |
  | D | rarely | status (gear), cashier (initials) | 48 | 48 |

  Key gap 8 px; the amount display 22 px on Srednji, 20 px on Mali (15 characters fit).
- **View tabs in the keypad** (user's decision, 2026-12-08): Brzi izbor / Traži (and Račun on
  Mali) left the header for the keypad card, across its width, centred in the free space
  between the display and PLU, a little bigger than tier C: 64 / 56 px tall, text 20 / 18,
  reaching 6 px past the keys on each side. The header is lower (48 px content,
  padding 6 px; the status and cashier buttons stay 48), and the height it frees goes to the
  content. To make room on Srednji the display is 80 px (was 84) and the extra gap above the
  digits is gone. Messages (errors, `Izmenjeno`,
  `Račun izdat`) show in the display in place of the hint, at most two lines, until the cashier
  types again; they no longer add a box under it.
- **Mali is drawn about 15% smaller than Srednji** (rule for now, user's decision,
  2026-12-08): a 15″ 1024×768 pixel is about 0,30 mm, a 15,6″ 1366×768 one about 0,25 mm, so
  the same px look about 18% bigger on Mali. With Mali 15% smaller the buttons and the type have
  about the same size in mm on both 15″ tills (keypad key about 18 mm, digit about 8 mm, text
  about 5 mm), and Mali gets more room for the list and the tiles. Nothing on Mali goes below 48
  px (about 14 mm there). The rule holds while 10,1″ runs as Srednji: if 10,1″ is ever moved to
  Mali at 125%, it is reviewed, as Mali would then be too small there.
- **Customer display:** a second screen for the buyer (Sunmi-type secondary display, a second
  monitor on the PC) is supported; its design is not part of this ADR (PLANNING.md 22).
- **Platforms:** Windows and Linux (Tauri + React), Android (Kotlin + Compose), as ADR-0003.
  The survey's "React for Android and Windows" is not taken over: Android stays native.

## Amendment 2026-12-21: only Mali is worked on

User's decision of 2026-12-09, written down here after audit K-01: since then every screen is
designed and reviewed only for **Mali, 15″ 1024×768**. The Srednji and Veliki boards stay on
the canvas as they are and are not kept up to date. The rules of this ADR (viewport, system
scaling, touch sizes, type) stay; the three-layout mechanism is kept in the code, but nothing
is drawn or checked for Srednji and Veliki until the user says so.

## Consequences

- The canvas names boards by resolution, not inches. The three sets of boards are the three
  layouts: 1920×1080 (Veliki), 1366×768 (Srednji), 1024×768 (Mali), plus check boards at
  1280×800 (Srednji, `C1280-*`). Srednji is drawn at 1366×768 but must also fit 1280 wide.
- The Mali boards (`S9-*`) are drawn at 1024×768 (2026-12-08); the 600 px height limit of
  ADR-0021 is gone. Mali has the key, payment-button and display heights of Srednji and keeps
  its own widths. The `C1024-*` check boards are removed (the Mali boards are that size now).
- A test pass covers the three devices worked on, 15,6″ 1366×768, 10,1″ 1280×800 and 15″
  1024×768; 1920×1080 is added when Veliki is taken up again.

## Alternatives considered

- **The till sets its own zoom and ignores the system scaling** (the first version of this
  ADR): a 15,6″ 1920×1080 would get Veliki with 20 px type at about 3,6 mm, too small.
- **Lay out by inches** (16/11/9″): the same inches come at different resolutions (15,6″ at
  1366×768 and at 1920×1080), and the layout never sees inches.
- **One fluid layout from 1024 to 1920:** the keypad, the tiles and the payment buttons need
  different arrangements, not only different sizes; three layouts are easier to check.

## Amendment 2026-12-27: buttons and switches are at least as tall as a keypad key

- Everything is touch, so on the 1024×768 canvas every button and switch is at least 60 px
  tall, the height of a keypad key (user, 2026-12-27). Rows of lists and the controls inside
  them keep their heights; 48 px stays the floor for those and for links and fields.
- Where 60 would cost a counted row or break the fit without scrolling, the control stays as
  it is. Known cases: the totals row on Prodaja (48), the entries of the `Vrsta računa` menu
  (56), two switches on the Firma tab (48), the × of a payment row (52), the action buttons on
  the linked-predračun panel (52).
- Calendars: day 67×64, arrows 64, `ODUSTANI` 60, the same on Prodaja, Finansijski and the
  period report.
