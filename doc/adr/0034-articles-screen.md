# ADR-0034: Artikli: the article list, the article form, categories and units

- Status: Accepted 2026-12-12. Amended 2026-12-12 (the unit is optional, units may have digits, the
  `Vaga` row, ADR-0036; every tax label has an allowed flag; a label that is not allowed can't be set;
  price change is not on the article; categories and units: cards only show, adding and editing in dialogs).
  Amended 2026-12-27 (name at most 48), 2026-12-29 (an article may be in more than one category; an article is changed in place), 2026-12-30 (the price is 0,01 to 99 999 999,99; the list is ordered by the name's key; the "added on a till" flag stays as a yes/no, in the schema `made_on_till`; one rule for the characters of every name; a live article has no deleted unit, a deleted article is in no category)
- Date: 2026-12-11
- Builds on: ADR-0012 (taxes only from the PFR), ADR-0013 (the `items` table), ADR-0022 (quick-select
  tiles), ADR-0026 (guarded input), ADR-0031 (screen rules: touch size, capitals, four colours,
  dropdowns, switches)
- Amends: ADR-0013 (`allow_price_change` is not set on the article; `unit` rules; `category_id`
  stays optional)
- Design: canvas "ECRS · Mali 1024×768 (15″)", page **Artikli**, boards **Artikli**,
  **Podešavanja artikala**, **Novi artikal**, **Izmena artikla** (all playable), 2026-12-11

## Context

Artikli is where the shop adds and changes its articles on the till. The first drawing had an
Excel import button, a pencil button on every row, a separate barcode column, a colour dot per
category, a native `<select>` for the category and the tax label, four fixed unit buttons,
a Skeniraj button next to the barcode, and three checkboxes (show on the sale screen, allow a
price change, keep stock). Its tile preview had three rows while the tile on Prodaja has two.

The guide asks for (v1.17 Deo 11, p. 25): the user can enter and configure a new product (П1,
mandatory); the user can change a product's price (П3, mandatory for the Advanced class, optional
for the others); products are chosen by name or by scanning a GTIN (П5, mandatory); the ESIR can
**import or export** the product list (П6, mandatory). Tax rates come only from the PFR (Deo 12
П1, П2: "ЕСИР мора применити само оне стопе које ПФР враћа"). Nothing in the guide asks for
stock or for a per-article price-change flag.

## Decision

### The list

- **Two tabs: `Artikli` (default) and `Brzi izbor`** (user's decision, 2026-12-23). Brzi izbor is
  the editor of the groups and tiles on Prodaja (ADR-0022). The tab changes the content in place,
  and unsaved changes stay when the user switches tabs. The gear, the warning button and
  `NOVI ARTIKAL` show only on the Artikli tab, `SAČUVAJ` only on Brzi izbor.
- Header: the title and the counts, then a **gear button** (68×48: the 48 px icon button plus
  10 px on each side, so it is easy to hit) that opens **Podešavanja artikala**, and
  **`NOVI ARTIKAL`** in capitals. No import button on this screen for now.
- **A row is the edit button.** Touching any part of a row opens the article; there is no pencil
  column. Rows are 4 px taller at top and bottom than before (14 px padding), so they are easy to
  hit.
- Column headers are in dark green `#0F5E57`, sentence case (not capitals), with the 2 px green
  line under them, as on Kasiri.
- The barcode is shown in small grey text **under the PLU** when the article has one; there is
  no barcode column.
- No colour per category (ADR-0031, four colours): the category is plain text.
- Filters: search (name, PLU, barcode), **Kategorija**, **Oznaka** and **Status** as dropdowns
  (ADR-0031; Status below, under suspending).
  `PRIKAŽI ARTIKLE` in the `Etikete sa vage` dialog (ADR-0036) adds a removable filter chip
  `barkod počinje sa 23`; it is not offered otherwise.
  **Oznaka** lists every label the shop's articles have, also one that can't be sold, with
  `· ne prodaje se` after its count.
- **Articles that can't be sold because of their tax label** (user's decision, 2026-12-11):
  a label the PFR no longer returns (after a rate change, `/status`, guide Deo 12 П6: „ЕСИР
  мора применити само оне стопе које ПФР враћа“), or one whose flag says not allowed (an old
  article whose label was allowed before, or one imported with a warning, ADR-0035). The core refuses such an article on a new
  line, as a suspended one, with a plain message.
  - A **warning button** before the gear, dark yellow with a triangle and the count (`⚠ 2`),
    shown only while there are such articles.
  - It opens `Artikli koji ne mogu da se prodaju`: each article with its PLU and the reason in
    red (`Oznaka Ж: PFR je više ne vraća`, `Oznaka А: nije dozvoljena`), the hint
    `Oznaku menjaš na artiklu. U listi ih nađeš filterom Oznaka.` and `ZATVORI`.
  - In the list their label chip is red. Changing the label is the shop's job: the article
    form, or an import.

### Podešavanja artikala (the gear)

Categories and units are managed here, not in a separate menu entry, and the scale-label
prefixes (ADR-0036).

- Two cards, **Kategorije** and **Jedinice mere**. The green chip with the card's name sits on
  the card's top edge, so the list starts higher.
- **The cards only show; adding and editing are in dialogs** (user's decision, 2026-12-12, so the
  lists have room now that the `Vaga` row is under them):
  - the card's top row: the count on the left (`12 od 20 kategorija`, `5 jedinica`) and
    `+ DODAJ` in the top right corner. It opens a small dialog `Nova kategorija` / `Nova
    jedinica mere`: one field, its message, `OTKAŽI` and `DODAJ`, with the same checks as below;
  - under it the first 5 names with their article counts, then `… i još 7 · prikaži sve`. The
    whole list is one button: a tap opens **all of them** in a dialog, two columns and no scroll
    (20 categories are 2 × 10 rows), where a name is changed by typing and an unused one deleted
    with ×, and `ZATVORI`. That dialog has no `+ DODAJ`: adding is only on the card.
- **Vaga** (2026-12-12, ADR-0036): a low row across the full width under the two cards,
  `Barkod 20–29 sa vage koriste: 21, 29` and `PODESI`, which opens the dialog
  `Barkodovi koji počinju sa 20–29` (a switch per prefix), and the switch `Artikal na kg ili g
  samo sa otkucanom masom`. The screen still does not scroll;
  the card lists get shorter.
- **Categories:**
  - at most **20** per shop, each name **at most 20 characters** (the field stops there, as the
    import, ADR-0035). The card shows `N od 20 kategorija`; at 20 `+ DODAJ` is disabled
    and the card says to delete an empty one first;
  - renamed by typing in the row's field, in the dialog with all of them; an empty or duplicate
    name is marked red. Duplicates
    are found by the key of ADR-0035 (case, `č`/`c`, spaces and `_` ignored), so `Kucna hemija`
    next to `Kućna hemija` is refused;
  - a category is **deleted only when no article uses it**; the × is disabled otherwise. Each
    row shows how many articles it has;
  - a category is **optional** on an article: a new shop starts with no categories, and an
    article without one is fine.
- **Units:**
  - **`kom`, `kg`, `l`, `m` are built in** and are never deleted, whether articles use them
    or not. They have no × button;
  - the shop can add its own. A unit is **up to 3 characters, in any case** (`pak`, `kut`, `PAK`;
    user's decision, 2026-12-11, it was 3 small or 2 capitals): a letter first, then letters or
    digits (`g`, `m2`, `m3`; 2026-12-12, it was letters only). Any unit may be sold with
    decimals (ADR-0012). The field takes
    only that while typing and stops at 3 (ADR-0026, prevent rather than refuse). Units are
    compared ignoring case, so `PAK` next to `pak` is refused. The short limit keeps the unit small where the core appends it to the
    name on the receipt (ADR-0013, `Sok /Lit.`);
  - an added unit is deleted only when no article uses it.

### The article form (Novi artikal, Izmena artikla)

- Header: `OTKAŽI` and `SAČUVAJ ARTIKAL` in capitals. `SAČUVAJ ARTIKAL` is disabled until the
  **name, a price, a tax label and a PLU or a barcode** are entered (user's decision,
  2026-12-12; the same as a new row in the import, ADR-0035). The category and the unit are not
  required.
- Sections **Osnovno** and **Cena i porez** carry the green chip on the fieldset's edge, as on
  Kasiri.
- **Naziv:** at most 48 characters (40 until 2026-12-27); the field stops there (as the import, ADR-0035).
- **A name never starts with a PURS code** (user's decision, 2026-12-11). The guide puts codes
  at the start of an item's name: `00:` promet bez naknade (9.7), `10:`–`13:` avans (9.1.1),
  `20:` jednonamenski vaučer (9.5); the PFR and the tax office read the line by them. So a
  name may not start with **one or two digits and a colon** (`5:`, `10:`, `00:`, also with
  spaces, `10 :`), after leading spaces are trimmed. Forbidden, not ignored:
  - **the form** does not take the colon after one or two leading digits and says under the
    field `Naziv ne sme da počne brojem i dvotačkom (npr. 10:). To je oznaka Poreske uprave
    za avans, poklon i vaučer.` (ADR-0026, prevent rather than refuse);
  - **the import** refuses the row in stage 1 (ADR-0035);
  - **the core, last, on every write to `items`** (form, import, sync, back office): if a name
    still starts so, an earlier check failed. The core removes the leading digits, colon and
    spaces from the name, logs it as an error, and refuses the write if nothing is left;
  - **the database** has a `CHECK` on `items.name` with the same pattern, so such a row
    can't be stored at all.
  These codes are added only by the ESIR itself on receipt lines (avans, ADR-0029; poklon and
  vaučer when they are built), never kept in an article's name.
- **Barcode:** one per article (ADR-0013, amended 2026-12-11), digits only, at most 15. A
  barcode or a GTIN another article already has is refused, naming that article. A 13-digit
  barcode that starts with a scale prefix that is on is refused too (ADR-0036), on `SAČUVAJ
  ARTIKAL` (user's decision, 2026-12-12): a warning dialog `Ovaj barkod je za vagu`, `Barkodovi
  koji počinju sa 21 su za etikete sa vage. Artikal nije sačuvan. Unesi drugi barkod ili isključi
  21 u Podešavanjima artikala → Vaga.` and only `OK`; the form stays open with the barcode field
  marked dark yellow. No Skeniraj
  button. The scanner is always on and types into the field that has
  the cursor; a hint under the barcode says so.
- **Kategorija** opens a dialog with all categories as large buttons, `Bez kategorije` first;
  a new article starts with `Bez kategorije` (2026-12-12).
  The dialog has an add row (`+ DODAJ I IZABERI`): the new category is added, picked and the
  dialog closes. The same limit of 20 applies. `OTKAŽI` in the dialog is red with white text.
- **Jedinica mere** is a dropdown with the units and an add row at its bottom (same rules as in
  Podešavanja artikala). It is **optional** (2026-12-12, ADR-0013): `kom (bez štampe)` is first
  and is the default for a new article (no unit stored), then `kom`, which is printed. Under the
  field: `kom (bez štampe): na računu samo naziv. kom: na računu „Naziv /kom“. Ako prodaješ na
  meru (kg, l, m), izaberi jedinicu.`
- **On Izmena artikla** the category and the unit can be changed or taken away the same way:
  `Bez kategorije` takes the article out of its category, `kom (bez štampe)` takes its unit away
  (2026-12-12). The category is deleted from Podešavanja only when no article uses it, as above.
- **Poreska oznaka** is a dropdown that lists **every label the PFR returns** (`/status`), with
  the ones that are not allowed **shown but disabled**, so they can't be picked (user's
  decision, 2026-12-12; no reason line, unlike ADR-0031 "Dropdowns"). Each label
  carries a flag, allowed or not; that flag is all Artikli knows (user's decision, 2026-12-12).
  How the flag is set is not part of Artikli and is decided later (PLANNING 24).
  **Default on a new article** (user's decision, 2026-12-12): the label picked on the last
  article entered on this till, if it is still allowed; otherwise the first label that is
  allowed.
- **Price:** digits and one comma, at most 2 decimals; the base and VAT under it come from the
  label's rate.
- **Na ekranu prodaje:** an example tile exactly as on Prodaja (Mali: 78 px high), **two rows:
  name and price**. A name that does not fit on one line ends with `…`. The example is shown
  without an explanation.
- **Na fiskalnom računu:** the item line as sent: the name with the unit appended when there is
  one (`Čokolada mlečna 100 g /kom`; without a unit just the name, FLOW.md: "the unit of measure is part of the name"), the label, then
  price, quantity and amount.
- **No "Prikaz i zalihe" section for now:** no "show on the sale screen" (tiles are made in
  Brzi izbor, ADR-0022), no per-article "allow a price change", no "keep stock": stock is kept in the web app from the
  sales the tills sync (user's decision, 2026-12-11, PLANNING 29(c)).

### Suspending and deleting an article (user's decision, 2026-12-11)

- **Prodaja: `Aktivan | Suspendovan`** at the top of the form's right column, drawn like the
  `Račun | Avans | Predračun` switch on Prodaja: Aktivan green, Suspendovan dark yellow (a
  warning, ADR-0031). A suspended article keeps all its data and can't go on a receipt; it is
  for an article the shop will sell again later (seasonal goods, out of stock for a while).
  - On Prodaja its tile stays where it is, grey and not pressable (tiles never move,
    ADR-0031); search shows it grey with `suspendovan`; a scan says
    `„Paradajz“ je suspendovan: ne može na račun. Uključi ga u Artikli.` (ADR-0026 §8).
  - Lines already on a held receipt, a predračun or an advance chain stay as they are.
  - The list shows a yellow `Suspendovan` chip after the name, and a **Status** filter
    (`Svi`, `Aktivni`, `Suspendovani`). This is `items.active` of ADR-0013.
- **`OBRIŠI ARTIKAL`** (Izmena only) at the bottom of the right column, red outline, away from
  `SAČUVAJ`. It asks first: `Obrisati artikal?` with what goes away (list, Brzi izbor) and what
  stays (issued receipts, reports), a yellow hint to suspend instead, and `OTKAŽI`,
  `SUSPENDUJ` (dark yellow, suspends and closes) and `OBRIŠI` (red).
  - The core never removes the row: it marks it deleted, so reports by article keep its name.
    Its PLU and barcodes are freed for a new article. A deleted article can't be brought back
    from the till in v1.
  - Receipts carry their own copy of the item line (name, label, price), so deleting or
    changing an article never changes an issued receipt.

## Consequences

- `items.allow_price_change` (ADR-0013) is not set from the article form. The price of every
  article may be changed at sale (user's decision, 2026-12-12); where, and who may do it, is the
  Račun section and the permissions, not Artikli (PLANNING 29 b). A flag per article maybe later.
- Every tax label the till keeps from the PFR has an `allowed` flag. The article form, the
  import (ADR-0035) and the core read it; nothing in Artikli sets it (PLANNING 24). The core
  refuses to sell an article whose label is not allowed.
- `items.category_id` stays optional; a `categories` table holds at most 20 rows per company,
  enforced by the core.
- A `units` list: four built-in rows that can't be deleted, plus the shop's own (pattern
  `^[A-Za-zČĆŠĐŽčćšđž][A-Za-zČĆŠĐŽčćšđž0-9]{0,2}$`, unique ignoring case), deletable when unused.
  `items.unit` may be empty.
- **Import and export of the article list (mandatory, П6)** are decided in ADR-0035: CSV, in
  Podešavanja artikala, not on the list screen.
- `items.name` gets a `CHECK` that refuses a name whose trimmed start is one or two digits,
  optional spaces and a colon (SQLite `GLOB` patterns, the same rule as the core's). Both are
  tested in `pos-domain` with `5:`, `10:`, `00 :`, `  12:` and with names that must pass
  (`100 g Kafa`, `Kafa 10:30`).
- `items` gets a flag **`dodat_na_kasi`** (true: added on a till; false: came from the server), as clients do (ADR-0021; user's decision, 2026-12-13); what it changes for articles is PLANNING 38.
- `items` gets a `deleted_at`; `active = false` means suspended. The core refuses a suspended
  or deleted article on a new line (scan, search, tile, import of a sale).
- The rules for dropdowns and switches are in ADR-0031 and the `ecrs-screens` skill (rules 20, 21).

## Alternatives considered

- **A separate menu entry for categories:** rejected; the gear on Artikli keeps the side menu
  short and puts categories and units next to the articles they belong to.
- **Deleting any category and leaving its articles without one:** rejected; a category with
  articles stays until they are moved, so nothing changes by accident.
- **Native `<select>` for category, unit and tax label:** rejected; its arrow is small and close
  to the edge, a disabled option can't explain itself, and a category list needs an add row.
- **Fixed unit buttons (kom, kg, l, m):** rejected; shops need their own units.

## Amendment 2026-12-27: the article name is at most 48 characters (audit N-D)

- **The article name takes at most 48 characters** (user, 2026-12-27: more is not needed).
  The form stops the typing at 48 (ADR-0026, prevent, don't refuse). The PFR itself would
  take 2048 (ADR-0011).
- It was 40 until now (form and import); the import refuses a longer name as before, now
  over 48 (ADR-0035).

## Amendment 2026-12-29: an article may be in more than one category

- **The database does not limit an article to one category** (user, 2026-12-29: a limit set
  now would stay in the database for good). `items.category_id` is gone; a table
  `item_categories` (article, category) holds one row per pair (`doc/schema/catalog.sql`).
- **The screens stay as they are for now.** The article form still picks one category or
  `Bez kategorije`, so an article made on the till has one row or none. The list, the filter
  and the import show the article's first category.
  - "First" is the one with the lowest id while the form allows only one (my reading; no
    order is stored).
  - A main category per article may be added later as a column (user).
- A category is still deleted only when no article is in it, and there are still at most 20.
- Reports by category are on the web (ADR-0024); how they count an article that is in two
  categories is decided there.

## Amendment 2026-12-29: an article is changed in place

- **An article is updated, not re-inserted** (user, 2026-12-29). A change of its name, price,
  tax label or any other field overwrites the row. The till keeps no history of prices: it
  does no nivelacija, and a receipt carries its own copy of the price it was issued with.
- **Every article row has `updated_at` and `synced_at`**: when it was last changed, and when
  the server confirmed that version (empty: the server doesn't have it). This is the rule
  for every table that is changed in place and goes to the server (ADR-0006, amendment
  2026-12-04).
- A receipt is different: it only goes to the server, and all that is tracked is whether it
  arrived (`synced_at`).

## Amendment 2026-12-30: the limits of the price

- **An article's price is at least 0,01 and at most 99 999 999,99 RSD** (user, 2026-12-30).
  A price of 0 is not allowed: not on the form, not in the import (ADR-0035 already says
  "greater than 0") and not in the database.
- In `items.price` (the value × 100, `ecrs-database` section 4) that is 1 to 9 999 999 999,
  kept by a `CHECK`; the form stops the typing at the limit (ADR-0026).

## Amendment 2026-12-30: the Artikli list is ordered by the name's key

- **The list is shown in the order of the name's key** (user, 2026-12-30), the key of
  ADR-0035 (lower case, č/ć→c, š→s, ž→z, đ→dj), so Č, Ć, Š, Ž and Đ stand next to C, S, Z
  and D and not after Z, where SQLite's own order puts them.
- **`items` gets the column `name_key`**, written by the core with every name, as `units`
  and `categories` have. Whether it gets an index is decided together with the search by
  name on Prodaja.

## Amendment 2026-12-30: "added on a till" stays as a yes/no

- **`items` keeps the flag `dodat_na_kasi`** as a plain yes/no (user, 2026-12-30): yes for
  an article made on a till, no for one that came from the server. It is kept as its own
  column although the article's id also carries where it was made (ADR-0006, amendment
  2026-12-29). In the schema the column is `made_on_till` (user, 2026-12-30).

## Amendment 2026-12-30: one rule for the characters of every name

- **A name has no space at its start or end and no invisible character** (user,
  2026-12-30). It holds for the name of an article, a category and a unit, on the form, in
  the import and in the database.
- Invisible here means: the control characters (U+0000 to U+001F, U+007F to U+009F), the
  no-break space (U+00A0), the soft hyphen (U+00AD), the zero-width and direction marks
  (U+200B to U+200F, U+2028 to U+202E, U+2060) and the byte-order mark (U+FEFF). They come
  in with text pasted from a spreadsheet or a web page and would break the printed line.
- A unit's name is letters and digits only, which already excludes all of them.

## Amendment 2026-12-30: a deleted unit and a deleted article

- **A live article can't point to a deleted unit** (user, 2026-12-30). A unit is deleted
  only when no live article uses it (above), and from then on no live article can be given
  it, and a deleted article that has it can't be brought back until it gets another unit.
  A deleted article may keep the deleted unit it had.
- **A deleted article is in no category** (user, 2026-12-30): its rows in `item_categories`
  are removed in the same transaction that deletes it, so every row there is a live article
  in a live category.
- The database keeps both rules by itself (triggers), so they also hold for rows that come
  by pull (ADR-0006, amendment 2026-12-30).
