# Artikli: what the section contains

- Status: decided and drawn, 2026-12-12 (ADR-0034, ADR-0035, ADR-0036 Accepted)
- For: anyone reviewing the section, and the coding agent that implements it
- Canvas: "ECRS · Mali 1024×768 (15″)", page **Artikli** (the small info icon before the page title opens this text, in Play mode)

This is the point-by-point summary of the Artikli section. Each point says what the user can do,
the rules, where it is decided, where it is drawn, and which issue builds it. The ADRs are the
source of truth: if this text and an ADR disagree, the ADR wins and this text is fixed.

To review: read point by point and write what is missing or wrong next to the point's number
(a comment on the canvas board, or in the chat). A change is decided first, then written into
the ADR, the canvas and this text together.

## 1. The article list

- **What the user can do:** see every article of the shop; open one to change it; start a new one.
- Header: the counts, the warning button `⚠ N` (only while some articles can't be sold, point 4),
  the gear (opens Podešavanja artikala, point 7) and `NOVI ARTIKAL`.
- A row is the edit button: a tap anywhere on it opens the article. No pencil column.
- The barcode is shown small and grey under the PLU; no barcode column.
- The category is plain text: no colour per category.
- A suspended article has a yellow `Suspendovan` chip after its name.
- Decided: ADR-0034 "The list". Drawn: board **Artikli**. Built by: issue 4.

## 2. Search and filters

- **Search** by name, PLU or barcode.
- **Filters**, each a dropdown: **Kategorija**, **Oznaka** (with `· ne prodaje se` after a label
  that can't be sold) and **Status** (`Svi`, `Aktivni`, `Suspendovani`).
- One more filter only when it is opened from the Vaga dialog: the chip `barkod počinje sa 23`,
  removable with ×.
- Decided: ADR-0034 "The list". Drawn: board **Artikli**. Built by: issue 4.

## 3. A new article and changing one

- **Required:** name, price, tax label, and a PLU or a barcode (at least one).
  `SAČUVAJ ARTIKAL` stays disabled until they are entered. Category and unit are optional.
- **Naziv:** at most 40 characters. It may not start with one or two digits and a colon (`10:`,
  `00 :`): those are PURS codes (avans, poklon, vaučer) that only the ESIR adds to receipt lines.
  The form, the import, the core and the database all refuse it.
- **PLU:** a number from 1 to 99 999 999, unique; `0001` is `1`.
- **Barcode:** one per article, digits only, at most 15, unique. A 13-digit barcode that starts
  with a scale prefix that is on (point 8) is refused on `SAČUVAJ`: the warning
  `Ovaj barkod je za vagu` with only `OK`; the barcode field turns dark yellow and nothing is saved.
- **Kategorija:** picked in a dialog with an add row. A new article starts with `Bez kategorije`.
- **Jedinica mere:** a dropdown with an add row. First and default `kom (bez štampe)`: no unit is
  stored, the receipt shows only the name. Then `kom` (printed `Naziv /kom`), `kg`, `l`, `m` and
  the shop's own. The hint under the field says the difference and that goods sold by measure
  need `kg`, `l` or `m`.
- **Poreska oznaka:** every label the PFR returns (`/status`). A label that is not allowed for the
  company (point 10) is shown disabled and can't be picked. **Default on a new article:** the
  label of the last article entered on this till if it is still allowed, else the first allowed.
- **Cena:** gross, digits and one comma, at most 2 decimals; the base and VAT are shown under it.
- **Previews:** the tile exactly as on Prodaja (two rows, name and price, no shadow) and the
  receipt line (the unit only when there is one).
- **On Izmena:** the category and unit can be changed or taken away (`Bez kategorije`,
  `kom (bez štampe)`).
- Not on the form: a per-article price-change setting (the price of every article may be changed
  at sale; that belongs to the Račun section, PLANNING 29 b), "show on the sale screen" (tiles are
  made in Brzi izbor, ADR-0022), stock (kept on the web, PLANNING 29 c).
- Decided: ADR-0034 "The article form", ADR-0013, ADR-0036. Drawn: boards **Novi artikal**,
  **Izmena artikla**, **Novi artikal · barkod počinje sa 21**. Built by: issues 1 and 5.

## 4. Articles that can't be sold

- An article can't go on a receipt when its tax label is not allowed (point 10) or the PFR no
  longer returns it (after a rate change).
- The yellow `⚠ N` button on the list opens `Artikli koji ne mogu da se prodaju`: each article,
  its PLU and the reason (`Oznaka Ж: PFR je više ne vraća`, `Oznaka А: nije dozvoljena`), and
  `ZATVORI`. In the list their label chip is red.
- The shop fixes them by changing the label on the form or in an import.
- Decided: ADR-0034 "The list". Drawn: board **Artikli**. Built by: issues 1 and 4.

## 5. Suspending and deleting

- **Aktivan | Suspendovan** on the form. A suspended article keeps all its data and can't go on a
  receipt (seasonal goods, out of stock for a while). On Prodaja its tile stays, grey.
- **`OBRIŠI ARTIKAL`** (Izmena only) asks first, with what goes away and what stays, a hint to
  suspend instead, and `OTKAŽI` / `SUSPENDUJ` / `OBRIŠI`.
- Delete only marks the article deleted: reports keep its name, its PLU and barcode are freed.
  Issued receipts keep their own copy of the line, so nothing on them changes.
- Decided: ADR-0034 "Suspending and deleting". Drawn: board **Izmena artikla**. Built by:
  issues 1 and 5.

## 6. Import and export (CSV)

- Mandatory for approval (guide v1.17 Deo 11 П6). In Podešavanja artikala: `PREUZMI ŠABLON`,
  `IZVEZI`, `UVEZI`.
- **The file:** `plu;barkod;naziv;jedinica;oznaka;cena;kategorija`, `;`, decimal comma. An article
  is found by PLU, else by barcode; found by neither, it is new.
- **Override or keep:** an empty cell keeps the old value; `-` clears it (kategorija, barkod,
  jedinica). `-` in a required column (naziv, oznaka, cena) is an error. A new article needs a
  name, a label and a price.
- **Stage 1, the whole file must be correct:** every error is listed with its row, column and what
  to do; nothing is saved while one is left.
- **New categories and units** in the file: one yes-or-no for the whole file. **Suspended articles**
  in the file: asked before stage 2.
- **Stage 2, control over every change:** the article table, new rows green, changed cells blue
  with the old value struck through. Every change is accepted or kept, one by one or for a whole
  field (`PRIHVATI SVE IZMENE` → `Izmene po poljima`). `POTVRDI UVOZ` only when all are decided,
  and it asks once more.
- A tax label that is not allowed is a warning, not an error: the article is imported but can't
  be sold (point 4).
- Import never deletes or suspends an article that is not in the file. Export writes every active
  article, so an exported file can always be imported back.
- Only `.csv` can be picked (the system file picker).
- Decided: ADR-0035 (with an example file and its result). Drawn: boards **Uvoz artikala**
  (greške, nove kategorije, suspendovani, izmene). Built by: issues 3 and 7.

## 7. Podešavanja artikala: categories and units

- The gear on the list. One screen with no scroll: **Uvoz i izvoz**, **Kategorije**,
  **Jedinice mere**, **Vaga** (point 8).
- **The cards only show:** the count (`12 od 20 kategorija`), `+ DODAJ` in the top right corner,
  the first 5 names with their article counts, then `… i još N · prikaži sve`.
- `+ DODAJ` opens a small dialog: one field, its message, `OTKAŽI` / `DODAJ`.
- A tap on the list opens all of them in a dialog, two columns, no scroll: a name is changed by
  typing, an unused one is deleted with ×, `ZATVORI`. No `+ DODAJ` there.
- **Categories:** at most 20 per shop, each name at most 20 characters, optional on an article.
  **Unique by meaning:** case, `č`/`c`, spaces, `_` and `-` are ignored, so `Piće` = `PIĆE` = `pice`
  and `Kućna hemija` = `kucna_hemija`. Deleted only when no article uses it.
- **Units:** `kom`, `kg`, `l`, `m` are built in and never deleted. The shop adds its own: at most 3
  characters, the first a letter, the rest letters or digits (`pak`, `m2`), unique the same way,
  deleted only when unused. Any unit may be sold with up to 3 decimals.
- Changes are saved at once and sent to all tills.
- Decided: ADR-0034 "Podešavanja artikala". Drawn: boards **Podešavanja artikala**,
  **Kategorije**, **Nova kategorija**, **Jedinice mere**. Built by: issues 1 and 6.

## 8. Vaga: scale labels and goods sold by weight

- **Prefixes 20–29:** the card **Vaga** shows which prefixes are scale labels; `PODESI` opens a
  switch per prefix (`Vaga · masa u gramima` or `Ne koristi · običan barkod artikla`).
- One label format: `2X CCCCC MMMMM K` (item code 5 digits, mass in grams, check digit). The code
  is looked up first as a barcode, then as a PLU. Never price labels.
- Turning a prefix on is refused while articles have barcodes with it: the warning names how many
  and `PRIKAŽI ARTIKLE` opens the list filtered.
- **The switch `Artikal na kg ili g samo sa otkucanom masom`** (on the card, off by default): when
  on, an article sold by kg or g entered without a typed mass is not added, and Prodaja says
  `„Jabuke“ se prodaje na kg. Unesi masu, pa ×.`; when off, it gets 1 kg. No dialog for typing a
  mass.
- A 13-digit code starting with 20–29 is never sent to the PFR as `gtin`.
- Decided: ADR-0036. Drawn: boards **Etikete sa vage**, **Prodaja · artikal na kg bez mase**.
  Built by: issues 2 and 6.

## 9. The receipt line

- The name with ` /unit` appended when the article has a unit (`Mleko /l`), only the name when it
  has none (`kom (bez štampe)`). The unit can't be sent separately: TaxCore's `unit` field is a
  question to PURS (PURS-QUESTIONS 33).
- Decided: ADR-0013, ADR-0034. Built by: issue 1.

## 10. Tax labels: allowed or not

- Every label the PFR returns has a flag, allowed or not for the company. That flag is all
  Artikli knows: allowed can be picked, not allowed is disabled on the form, a warning in the
  import, and an article with it can't be sold.
- How the flag is set (from the company's PIB, automatically) is decided later, outside Artikli
  (PLANNING 24; PURS-QUESTIONS 34 asks whether the PFR can give it).
- Decided: ADR-0034, PLANNING 24. Built by: issue 1.

## 11. Data

- `items`: PLU, barcode, name, unit (empty = `kom (bez štampe)`), category (optional), tax label,
  price, active, deleted, which till made it and when.
- `categories` (at most 20), `units` (four built in plus the shop's own), the tax labels with the
  allowed flag, `shop_settings` (the ten scale prefixes, the mass switch).
- The core in `pos-domain` holds every rule; the screens only send commands (ADR-0020). The till
  syncs everything with the server (ADR-0006).
- Decided: ADR-0013, ADR-0034, ADR-0036. Built by: issues 1 and 2.

## 12. Not in this section, or later

| What | Where |
|---|---|
| Messages on Prodaja: scale label, unknown code (`Dodaj novi artikal`), suspended article, label not allowed | PLANNING 34, when Prodaja is worked on |
| Changing a price at sale, and who may | the Račun section, PLANNING 29 b |
| How a tax label is set as allowed | PLANNING 24, PURS-QUESTIONS 34 |
| Stock, articles on the web and their sync with the tills | PLANNING 29 c, 33 |
| What Serbia prescribes for 20–29, a scale connected to the till | PLANNING 32 |
| Whether the PLU must be on the receipt; the `unit` field | PURS-QUESTIONS 32, 33 |

## 13. Where everything is

| What | File |
|---|---|
| The list, the form, settings, suspending and deleting | `doc/adr/0034-articles-screen.md` |
| Import and export | `doc/adr/0035-article-import-export.md` |
| Scales | `doc/adr/0036-scales.md` |
| The `items` table, PLU and barcode, the unit on the receipt | `doc/adr/0013-catalog-multiple-barcodes.md` |
| Quantities and money | `doc/adr/0012-money-and-tax.md` |
| Screen rules (48 px, capitals, colours) | `doc/adr/0031-screen-sizes-and-scaling.md`, the `ecrs-screens` skill |
| The issues that build it | `doc/issues/artikli/01–07` |
| Open items | `doc/PLANNING.md` (24, 29, 32, 33, 34), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (32–34) |
