# ADR-0022: Quick-select tiles: groups, tiles and tile templates

- Status: Accepted 2026-12-24
- Date: 2026-12-03. Amended 2026-12-23 (edited on the till, a tab of Artikli; the web later)
- Builds on: ADR-0003 (separate UIs), ADR-0021 (sale and payment screen)

## Context

- The sale screen has a **Brzi izbor** area: buttons for products that are sold often or
  have no barcode (bread, fruit by kg). Today it shows the whole catalog by category, all
  tiles the same plain white.
- Every shop wants its own set: which products, in which order, grouped how. A bakery
  and a corner shop put very different things on the first screen.
- Cashiers find a tile by its place, colour and picture faster than by reading the name.
- The screen runs on the layouts of ADR-0031: Srednji (15,6″ 1366×768, 10,1″ 1280×800) and
  Mali (15″ 1024×768), so the number of tiles in a row is different on each.
- The design is on the "ECRS · Mali 1024×768 (15″)" canvas: board **Artikli · Brzi izbor**
  (`S9-BrziIzbor`, the editor, page Artikli) and the sale screen `S9-Prodaja` (page Prodaja).

## Decision

- **Quick-select is set up by the shop, in groups of tiles.** The sale screen shows the
  groups as tabs above the tiles; the first group is open by default.
  - The tabs are large touch targets (50–64 px high, depending on the screen), separated from
    the tiles by a line.
  - **The tabs always stay on one row.** When the groups do not fit, the row can be swiped,
    and large **‹ ›** buttons at its ends move it by about one screen of tabs. They are greyed
    out at the start and end of the row, and are hidden when all groups fit. The row never
    wraps to a second line, so the tile area keeps its height.
- **Groups:** the manager adds, renames, hides and deletes groups. The groups are an ordered
  list; the order top to bottom in the editor is the order of the tabs on the till, changed
  with up/down buttons.
  - **Hide** keeps a group with all its tiles but takes it off the till, for groups not needed
    now (winter or summer goods, a promotion). Showing it again brings it back as it was.
- **Deleting needs confirmation in a dialog**, for a group and for a tile:
  - a group: the dialog names the group and says how many articles are in it, and offers
    **Samo sakrij** (hide instead) next to **Obriši grupu**
  - a tile: the dialog names the article and the group
  - the articles always stay in the catalog; only the group or the tile is removed
- **Tiles:** a tile is one product from the catalog, added from a searchable product list.
  A product can be in a group only once, but it can be in several groups. Tiles are removed
  and reordered in the same way as groups: an ordered list, top to bottom.
- **Layout on the till follows the list, not fixed positions.** Tile 1 is top left, the next
  ones fill to the right, then the next row. The number of columns comes from the screen
  width (4 on Srednji and Mali; about 5 on Veliki). Every tile is the same size. The manager does not
  place tiles on a grid; the same list works on every screen size.
- **Each tile has its own look:**
  - **Template**, one of five:
    1. name and price
    2. PLU, name, price and VAT label
    3. image, name and price
    4. large image, with name and price under it
    5. half image: the image fills the right 38% of the tile edge to edge, name and price on
       the left
  - **Images are always shown whole** (scaled to fit, never cropped), on a white background.
  - **Tile colour** from a fixed palette of 12 (6 light, 6 dark).
  - **Font colour:** Auto (white on a dark tile, black on a light one) or one of 6 fixed
    colours. Only palette colours, so text always stays readable.
  - **Image**, shown only by the templates with an image: from our image library (free, large,
    shipped by us) or an image the shop uploads. Uploads are limited per shop
    (for now: 30 images, PNG or JPG, up to 200 KB each).
- **The article list shows the shortcuts:** the "Brzi izbor" column names the groups an article
  has a tile in (hidden groups marked, "—" for none).
- **The price is the largest text on a tile** (18–19 px bold), larger than the name.
- **Number entry still works on tiles:** a number typed on the keypad before tapping a tile
  is the quantity (ADR-0021, keypad rules unchanged). A tile shows the quantity already on
  the receipt in a badge.
- **Where it is edited** (user's decision, 2026-12-23): on the till, in the **Brzi izbor**
  tab of the Artikli screen (ADR-0034), not on a separate screen. Editing in the web app comes
  later.
- **Where it lives:** the groups and tiles are shop settings, kept by the ESIR core and synced
  (ADR-0006). Prices,
  names and VAT labels come from the catalog, never from the tile, so a tile never shows a
  price different from the one on the receipt.
- **Images** are stored once per shop and sent to the tills with the sync, not loaded from
  the internet at sale time, so the sale screen works offline (ADR-0005).

## Consequences

- Each shop gets a first screen that fits it, without us building custom layouts.
- An ordered list is simple to edit on a PC or a phone and needs no drag-and-drop grid
  editor. The cost: the manager cannot leave gaps or put a tile in a chosen cell.
- The same tile looks the same on every screen size; only how many fit in a row changes.
- Templates and a fixed palette keep tiles readable and consistent; shops cannot pick any
  colour or font.
- Uploaded images take storage and sync bandwidth, which is why they are limited.
- The image library has to be made and maintained by us.
- Open: the exact upload limits; whether a tile can be added straight from the article list
  (`PC-Artikli`, column "Brzi izbor"); whether groups get their own colour on the tabs.

## Alternatives considered

- **Show the whole catalog by category** (the first concept): no work for the shop, but the
  products sold most are not first, and a large catalog does not fit.
- **Free placement on a grid** (each tile in a chosen row and column): more control, but a
  layout made for Srednji breaks on Mali, and the editor is harder to use on a phone.
- **Delete only, no hide**: simpler, but a seasonal group would have to be built again every
  year.
- **Any colour and font size per tile**: more freedom, but unreadable combinations and
  inconsistent screens between shops.
