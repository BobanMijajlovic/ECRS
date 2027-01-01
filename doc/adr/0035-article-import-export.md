# ADR-0035: Importing and exporting the article list (CSV)

- Status: Accepted 2026-12-12. Amended 2026-12-12 (an empty unit means no unit; scale-label prefixes,
  ADR-0036)
- Date: 2026-12-11
- Builds on: ADR-0013 (one PLU and at most one barcode per article, finding a GTIN), ADR-0019
  (the offline data door is the required product import), ADR-0020 (`catalog.import`,
  `catalog.export`), ADR-0026 (plain messages), ADR-0034 (the article screen, categories,
  units, suspended articles)
- Design: canvas "ECRS · Mali 1024×768 (15″)", page **Artikli**: the **Uvoz i izvoz** strip at
  the top of **Podešavanja artikala** (`PREUZMI ŠABLON`, `IZVEZI`, `UVEZI`), the boards
  **Uvoz artikala · greške** (stage 1), **Uvoz artikala · nove kategorije** and **Uvoz
  artikala · suspendovani artikli** (the checks between the stages; units use the same dialog
  and are not drawn) and **Uvoz artikala · provera izmena** (stage 2, with the `Potvrdi uvoz`
  dialog), all playable, 2026-12-11. Stage 2 is the article table with every row of the file;
  a changed field is decided on its own by a tap, nothing is accepted at first, and the import
  is confirmed only when every change is decided.

## Context

The guide makes it mandatory (v1.17 Deo 11, p. 25): "П6: ЕСИР има функцију увоза или извоза
листе производа и услуга — Обавезно". That is the whole rule: no format, no columns, no
procedure, in the guide, the law, the rulebook or the PURS help. The questionnaire asks where in
our documentation PURS finds it, so the user manual must describe the function and the file.

The till runs on Windows and on Android terminals; many shops have only the Android one.

Export is simple. Import is where things go wrong: a file made by hand or by another program can
have wrong numbers, unknown tax labels, a PLU that already exists with other data, or a barcode
that belongs to another article.

## Decision

### The file

- **CSV**, the simplest format: every spreadsheet opens and saves it, and the certified ESIR core
  needs no Excel library. Excel (`.xlsx`) may come later in the back office (ESIR Plus), which
  turns it into the same data.
- **UTF-8.** The export writes a BOM so Excel shows č, ć, ž, đ and Cyrillic correctly; the import
  accepts the file with or without it.
- **Separator `;`**, as Excel saves it on a Serbian Windows (the comma is the decimal sign). The
  import also accepts `,`, read from the header line, because Excel on an English Windows saves
  that.
- **The first line is the header** with all seven columns. The order is free; the names are
  exactly these (small letters):

  | Column | Required | Rule |
  |---|---|---|
  | `plu` | `plu` or `barkod` | a whole number from 1 to 99 999 999 (ADR-0013); `0001` is `1`; unique in the file and per company |
  | `barkod` | `plu` or `barkod` | digits only, at most 15 (ADR-0013); unique in the file |
  | `naziv` | yes | at most 48 characters (40 until 2026-12-27); Latin and Cyrillic |
  | `jedinica` | no | a unit the shop has, or a new one: up to 3 characters, a letter first, then letters or digits, any case (ADR-0034) |
  | `oznaka` | yes | a tax label the PFR returns, as Cyrillic (`Ђ`), Latin (`Đ` or `DJ`, `E`, `G`, `A`) or its number (below) |
  | `cena` | yes | greater than 0, at most 2 decimals, `,` or `.` as the decimal sign, no thousands separator |
  | `kategorija` | no | at most 20 characters; at least one letter or digit |

- **No `status` column** (user's decision, 2026-12-11): every article in the file is active after
  the import. A suspended one is asked about before stage 2 (below). The guide asks for no
  columns at all (П6), so this is ours to choose.

- **Tax label numbers** (user's decision: easier to type than Cyrillic): `1` = Ђ, `2` = Е,
  `3` = Г, `4` = А. A label the PFR adds later gets the next number; a number is never reused or
  changed. The template and the user manual list the table.
- **The template:** `PREUZMI ŠABLON` gives the header and one example row. The user manual says
  how to fill it, column by column, with this table's rules.

### Empty cells and the `-` mark

- **A new article** (neither its PLU nor its barcode is in the shop): an empty cell takes the
  default: no PLU or no barcode, no unit (`kom (bez štampe)`, only the name is printed;
  2026-12-12, ADR-0013; it was `kom`), no category. The same as a new article on the form.
- **An existing article:** an empty cell means **don't change**. A file is often partial (a
  supplier's price list with PLU, name and price only); if empty meant "remove", one such import
  would wipe the shop's barcodes and categories.
- **`-` (one dash) removes the value** (user's decision, 2026-12-11): `kategorija` = `-` takes
  the article out of its category, `barkod` = `-` takes its barcode away, `plu` = `-` takes its
  PLU away (an article may have only a barcode, ADR-0013), `jedinica` = `-` takes its unit away
  (2026-12-12; the unit is optional, ADR-0013). `naziv`, `oznaka` and `cena` are required, so
  `-` there refuses the row (stage 1).
- The export writes every column, so export → edit → import loses nothing.
- **Example** (2026-12-12). The shop has articles 1001, 1002 and 1003; the header always has all
  seven columns:

  ```
  plu;barkod;naziv;jedinica;oznaka;cena;kategorija
  1001;;;;;189,90;
  1002;;;;;95,00;-
  1003;-;;kg;;;
  2001;;Kafa 200 g;;2;420,00;Kafa
  2002;;;;;150,00;
  ```

  | Row | Result |
  |---|---|
  | 1001 | only the price changes, to 189,90 (a price list is just `plu` and `cena`) |
  | 1002 | the price changes to 95,00 and the article leaves its category |
  | 1003 | the barcode is removed and the unit becomes `kg`; the price stays |
  | 2001 | a new article: Kafa 200 g, no unit (`kom (bez štampe)`), label Е, 420,00, category Kafa (asked in `Nove kategorije` first) |
  | 2002 | an error: a new article without a name and a tax label. Stage 1 refuses the whole file until the row is fixed or taken out |

  The changes to 1001–1003 are shown in stage 2 to be accepted, as any change. `;8600000500026;;;;189,90;`
  finds the article by its barcode instead of the PLU.

### Stage 1: the file must be fully correct

- The core checks **every row** and lists **every error**, not only the first: the row number,
  the column, what is wrong and what to do (ADR-0026 §8), e.g.
  `Red 14, cena: „12,345“ ima 3 decimale. Upiši najviše 2, npr. 12,35.`
- **Nothing is saved while there is an error.** The user fixes the file and imports it again.
- Errors:
  - not UTF-8, no header, a column missing, an unknown column name, a row with a different
    number of cells;
  - a row without both `plu` and `barkod` (`-` counts as empty here, so an article is never
    left with neither); a PLU or barcode that is not digits; a PLU of 0 or over 8 digits, or a
    barcode over 15 digits;
  - **a PLU other than the one the article has**, when the row is found by its barcode:
    `Red 14, plu: artikal sa barkodom 8600000500026 ima PLU 5002. Uvoz ne menja PLU: upiši
    5002 ili ga promeni na formi.`;
  - the same PLU (`123` and `00123` too) or the same barcode (or the same GTIN written another
    way, ADR-0013) in two rows;
  - **a barcode that belongs to another article** in the shop (user's decision, 2026-12-11).
    Import never moves a barcode from one article to another, not even when that article is
    also in the file with a new barcode:
    `Red 14, barkod: 8600000500026 već ima artikal 5002 (Keks 300 g). Promeni barkod u fajlu
    ili ga prvo skini sa artikla 5002.`
    So every change in stage 2 stands alone, and the user may accept or reject any of them.
    Swapping barcodes between two articles is done on the form, or in two imports;
  - **a new article** without a name, a tax label or a price (an existing one keeps its own):
    `Red 6, naziv: obavezan za nov artikal. Upiši naziv, ili PLU ili barkod artikla koji
    radnja ima.`;
  - a name over 48 characters;
  - **a name that starts with one or two digits and a colon** (`10: Kafa`, `5:Kafa`, `00 :
    Haljina`), reserved for PURS codes (ADR-0034, user's decision 2026-12-11):
    `Red 14, naziv: „10: Kafa“ počinje brojem i dvotačkom. To je oznaka Poreske uprave za
    avans, poklon i vaučer. Promeni naziv u fajlu.`
  - **`-` in a required column** (`naziv`, `oznaka`, `cena`; 2026-12-12): `Red 14, naziv: „-“ ne
    briše naziv, naziv je obavezan. Upiši naziv ili ostavi prazno.`;
  - a unit over 3 characters, not starting with a letter, or with other signs;
  - **a 13-digit barcode that starts with a scale prefix the shop has on** (ADR-0036):
    `Red 14, barkod: barkodovi koji počinju sa 21 su za etikete sa vage. Isključi 21 u
    Podešavanjima artikala ili promeni barkod u fajlu.`;
  - a tax label the PFR does not return, in any of its three forms;
  - a price that is not a number, is 0 or less, has more than 2 decimals, or has a thousands
    separator (`1.234` reads as 3 decimals, so it is refused rather than guessed);
  - a category over 20 characters, or new categories that would take the shop over 20
    (ADR-0034).

### Between the stages: new units, new categories, suspended articles (user's decision, 2026-12-11)

A shop must not end up with units or categories it did not want, and an import must not quietly
leave articles out. So new ones are a yes-or-no for the whole file, asked before stage 2:

- **Matching by a key, not by the text:** lower case; `č`, `ć` → `c`, `š` → `s`, `ž` → `z`,
  `đ` → `dj`; then everything that is not a letter or digit is dropped. `Kućna hemija`,
  `kucna_hemija`, `KucnaHemija` and `KUĆNA-HEMIJA` are one category, `Voće i povrće` and
  `voce_i_povrce` too. A name whose key is already in the shop goes into that unit or category
  without a question and is not a change in stage 2. A new one is
  **saved as written** in the first row that has it.
- **Dialog 1, `Nove jedinice mere`** (only if the file has any), then **dialog 2, `Nove
  kategorije`** (only if it has any). Each lists every new one with how many articles use it and
  their names.
- **Dialog 3, `Suspendovani artikli`** (only if the file has articles that are suspended in the
  shop): `Ovi artikli su suspendovani. Uvozom postaju aktivni.`, then their count and the list
  (PLU, naziv). Rare, so a short list.
- Every dialog has two buttons:
  - `PRIHVATI SVE`: goes on (the next dialog, or stage 2); nothing is saved yet;
  - `OTKAŽI`: **the whole import is cancelled**, nothing is saved, back to Podešavanja with
    `Uvoz otkazan. Ništa nije sačuvano.`
- There is no rejecting one of them. The dialog says how: cancel, and in the file write a unit
  or category the shop has, or **leave the cell empty** (a new article gets no unit / no category,
  an existing one keeps its own), then import again. A suspended article that should stay
  suspended is taken out of the file. The file stays the truth: the same file gives the same
  result every time.

### Stage 2: a correct file, shown before it is saved

- **Matching:** by PLU; a row without a PLU (empty or `-`), or with a PLU that is not in the
  shop, by barcode (or its GTIN, ADR-0013). Found by neither: a new article. Import never turns
  one PLU into another (that is done on the form); it only adds a PLU to an article that has
  none, or takes it away with `-`.
- **The screen is the article table** (user's decision, 2026-12-11), with every row of the file
  and the list's columns: PLU, barkod, naziv, kategorija, jedinica, oznaka, cena. Above
  it only one line: the file, `24 reda: 5 sa izmenama, 8 novih, 11 bez promene`. No summary
  boxes, so the table gets the room: it runs edge to edge, and the name is 14 px (user's
  decision, 2026-12-11). Rows with changes come first, then new ones, then the rest.
  - **A new article:** a green row with a `Novi` chip. An article without a PLU stays without
    one: a PLU is any number up to 8 digits, so there is no "next free" one to give (user's
    decision, 2026-12-11).
  - **A changed field:** a blue cell with the new value and the old one struck through under it.
    A removal shows as `bez kategorije` over `Pekara`, `bez barkoda` over the old barcode, `bez
    PLU` over `5002`. A tap opens `Izmena: <polje>`: on top the article, `PLU 5001 · Čokolada
    mlečna 100 g`, in 18 px bold so it is clear which one it is; then **Sada na kasi** (grey)
    and **Iz fajla** (green, like everything new); then two groups of buttons: `NAZAD` at the
    far left, `ZADRŽI STARO` and `PRIHVATI NOVO` at the right, with at least 60 px between
    (closes without a decision, user's decision, 2026-12-11). When more articles
    have a change in the same field, a row under them has `PRIHVATI ZA SVE ARTIKLE (2)`: it
    accepts that field on this article and on every article not yet decided; a `ZADRŽI STARO`
    stays. The cell then shows `✓ new` in green or `↺ old` in grey, and can be tapped again.
  - **Every change must be decided before the import is confirmed** (user's decision,
    2026-12-11). The header has the main button, then `OTKAŽI` at the far right. While a
    change is undecided the main button is `PRIHVATI SVE IZMENE`; when all are decided it
    becomes `POTVRDI UVOZ`.
  - **`PRIHVATI SVE IZMENE` opens `Izmene po poljima`** (user's decision, 2026-12-11), so a
    whole field is decided at once and only the rest one by one: names and prices yes, barcodes
    article by article. One row per field that has changes (PLU, barkod, naziv, kategorija,
    jedinica mere, poreska oznaka, cena), with `2 izmene · neodlučeno 1`, and two buttons,
    `ODBIJ SVE` (keeps the old value) and `PRIHVATI SVE`; a second tap on the chosen one undoes
    it. The tax label row says in red how many labels are not allowed. The choices are
    a draft: `NAZAD` at the far left drops it; at the right `PRIHVATI SVE IZMENE` marks every
    row `PRIHVATI SVE`, and `POTVRDI` writes the draft into the table. A row's choice covers
    every change of that field, also ones already decided in the table; a row left alone keeps
    its decisions. Above the table: `Odlučeno 3 od 7 izmena. Uvoz se potvrđuje kad odlučiš o svakoj.`
  - **A problem is red:** a tax label that is not allowed (its flag, ADR-0034). It is a
    warning, not an error (user's decision, 2026-12-12): a change like any other, kept or
    accepted. The label is not set in the dialog; that is done later in the file or on the
    form. The dialog says `Poreska oznaka А nije dozvoljena. Ako prihvatiš, artikal se uvozi,
    ali ne može da se prodaje sa tom oznakom.` On a new article the label cell is red too.
  - **Unchanged:** plain rows. A barcode written another way for the same GTIN is not a change,
    and the stored form stays. Neither is a unit or category written another way for the same key.
- **`POTVRDI UVOZ` asks once more** (user's decision, 2026-12-11), so a slip of the finger
  can't write the file: a dialog `Potvrdi uvoz` says `Ovim se slažeš da se svi artikli iz fajla
  upišu na kasu:` and lists the new articles, the accepted changes (and how many kept the old
  value) and the suspended articles that become active, with `Uvoz se ne može poništiti.` in
  yellow. Buttons `NAZAD` (back to the table) and `POTVRDI UVOZ`.
- Only then are the new units and categories, the new articles and the accepted fields written,
  and the suspended articles of dialog 3 made active, in one transaction. There is no undo:
  old values come back only by hand on the form or by another import. `OTKAŽI` saves nothing,
  the new units and categories included.
- **Import never deletes or suspends an article** that is not in the file.

### Export

- The same seven columns and rules, so an exported file can always be imported back: `;`, BOM,
  the tax label as Cyrillic, the price with a decimal comma, an empty cell where there is no
  value.
- Every active article. Suspended ones are left out, so importing an exported file never asks to
  make them active; they lose nothing, because import never suspends or deletes an article that
  is not in the file.

### Where the file comes from and goes to

- **Android:** import through the system file picker (`ACTION_OPEN_DOCUMENT`: Downloads, a USB
  stick over OTG, an SD card, Drive and other cloud storage, no storage permission); export
  through the system save dialog (`ACTION_CREATE_DOCUMENT`) and a **share** button (email,
  Viber, Drive), which on a terminal is often the only easy way out.
- **Windows:** the usual open and save dialogs, with the filter `CSV fajl (*.csv)`.
- **`IZVEZI` and `PREUZMI ŠABLON` always ask where and under what name** (user's decision,
  2026-12-11): the save dialog offers `artikli-<date>.csv` or `artikli-sablon.csv`, the user may pick another folder and name, and `.csv` is
  added if left out. Then `Sačuvano: <name> (<folder>) · 15 aktivnih artikala`.
- **Only CSV can be chosen (user's decision, 2026-12-11):** we draw no picker of our own; `UVEZI`
  opens the system one. On Android the MIME filter is `text/csv`, `text/comma-separated-values`
  and `application/csv`, because storage providers do not all name CSV the same way; files that
  match none are greyed out and can't be picked. The core still checks the file itself: a file
  that is not a CSV with our header ends in stage 1 with one error, "Ovo nije CSV fajl artikala:
  prvi red mora biti zaglavlje iz šablona."
- The UI only reads and writes the file. The ESIR core gets the bytes in `catalog.import`
  (stage 1, then stage 2 as a result), `catalog.import.confirm` with the accepted fields, and
  gives the bytes from `catalog.export` (ADR-0020). Every check is in the core.

## Consequences

- П6 is met by both import and export, and the user manual has a section on the file, with this
  ADR's column table and the tax label numbers.
- The unit rule is the same everywhere: up to 3 characters, a letter first, any case (ADR-0034,
  changed the same day and on 2026-12-12). Names are at most 48 characters on the form too (40 until 2026-12-27).
- Units and categories are compared by the same key everywhere (ADR-0034 too), so the form
  can't make `Kucna hemija` next to `Kućna hemija`, or `pak` next to `PAK`.
- The core needs a CSV reader and writer with a row-and-column error list, and the stage-2 diff.
  Both are tested in `pos-domain` with files of every error above.
- The PLU is a number up to 8 digits everywhere (ADR-0013, changed the same day), on the form and
  the keypad too; an article may have only a barcode.
- PLANNING 29 (a) is decided and drawn here.

## Alternatives considered

- **Excel (`.xlsx`) in the core:** rejected for now; a library in the certified core for what
  CSV already does. The back office can take Excel later.
- **XML or JSON:** rejected; a shop can't make or fix them in a spreadsheet.
- **Saving the correct rows and skipping the wrong ones:** rejected; a half-imported list is
  hard to see and hard to fix. All or nothing, with every error listed.
- **Empty cell = remove:** rejected; a partial file would wipe data. `-` removes on purpose.
- **A switch per article with an `old → new` list under it (drawn first):** replaced by the
  table. The shop sees its own list, a field is decided alone (a new price yes, a new name no),
  and new, changed and unchanged rows are told apart by colour, not by counts.
- **Rejecting new categories one by one and leaving their articles out:** rejected; part of the
  file would be quietly skipped, an existing article moved into a rejected category has no good
  answer, and the next import of the same file asks again. Cancel and fix the file instead.
- **A `status` column (`1` active, `0` suspended):** rejected (user's decision, 2026-12-11).
  Suspending is rare and done on the form; the column cost a place in the stage-2 table and an
  error case, and a file written by hand would rarely fill it. Dialog 3 covers the one case that
  matters, a suspended article in the file.
- **Giving an article without a PLU the next free PLU:** rejected; a PLU is any number up to 8
  digits that the shop picks for the keypad, so there is no "next" one.
- **Moving a barcode from another article on import:** rejected; changes would depend on each
  other (accepting one forces another), and a chain of moves is hard to show and to undo.
