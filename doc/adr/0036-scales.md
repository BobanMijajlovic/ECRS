# ADR-0036: Scales: weighed articles and scale labels (barcodes 20–29)

- Status: Accepted 2026-12-12
- Date: 2026-12-12
- Builds on: ADR-0008 (scanners, codes we understand), ADR-0012 (quantities), ADR-0013 (PLU,
  barcode, finding an item), ADR-0026 (guarded input, plain messages), ADR-0027 (one line per
  article), ADR-0031 (screen rules), ADR-0034 (Podešavanja artikala, the article form), ADR-0035
  (import)
- Amends: ADR-0008 (the scale-label setting), ADR-0013 (search order for scale labels)
- Design: canvas "ECRS · Mali 1024×768 (15″)", page **Artikli**, board **Etikete sa vage**
  (the `Vaga` card on Podešavanja artikala and the dialog, playable), 2026-12-12

## Context

Shops sell goods by weight in two ways: the cashier weighs and types the weight, or a scale in
the shop prints a label that the cashier scans. A connected scale that sends the weight to the
till is a third way.

- **Scale labels are EAN-13 codes starting with 20–29.** GS1 calls them Restricted Circulation
  Numbers "within a geographic region (MO defined)": each national GS1 organisation decides
  what each prefix means (weight, price, internal article, coupon). There is no universal rule
  for 21 vs 29. We could not read what GS1 Srbija prescribes (open question below). In
  practice the shop, or whoever installs its scale, sets the label format in the scale.
- A shop may also use 20–29 codes as its own barcodes for packed goods. A code that is a scale
  label on one shop's till is an ordinary barcode on another's.
- The PLU (`code`) and the barcode of an article are independent (ADR-0013): one article may
  have PLU `206` while another has barcode `206`.
- The guide says only that the ESIR must work with other devices "без ометања рада ПФР-а"
  (v1.17 Deo 10 П9: „Уколико се ЕСИР повезује са другим уређајима (нпр. читач бар кода,
  вага...)“).

## Decision (user's decisions, 2026-12-12)

### What v1 does

- **Manual entry:** `qty × PLU` on the keypad (`1,25 × 2001 PLU`), for any article. An article
  entered without a quantity (PLU, barcode, tile or search) gets quantity 1, also one sold by
  `kg` or `g`, unless the shop turns on the switch below. There is no dialog for typing a mass
  (user's decision, 2026-12-12).
- **Scanning scale labels**, by the shop's setting below.
- **Not in v1:** a scale connected to the till. It needs the legal-metrology rules checked first
  (PLANNING 32).
- **Never: price labels** (a price instead of the weight in the code; user's decision,
  2026-12-12). A label carries only the mass in grams, the usual format of weighed goods. The
  till takes the price from the article, so quantity × price is exact on the receipt
  (ADR-0012); from a price the till would have to work the weight back, which rarely comes out
  to 3 decimals.

### The setting: Podešavanja artikala → Vaga

- A low row across the full width under the cards **Kategorije** and **Jedinice mere**, with the
  green chip `Vaga` on its edge (renamed by the user, 2026-12-12; it was `Etikete sa vage`):
  `Barkod 20–29 sa vage koriste: 21, 29` and `PODESI` (secondary), then on the same row the
  mass switch below. The screen still has no scroll; only the card lists get shorter.
- `PODESI` opens **`Barkodovi koji počinju sa 20–29`**: one dialog, no scroll (10 rows of
  52 px, a title and the buttons fit in 768 px). One row per prefix:
  - the prefix, its meaning and a switch (ADR-0031);
  - on: `Vaga · 21 CCCCC MMMMM K · masa u gramima`;
  - off: `Ne koristi · običan barkod artikla`;
  - `OTKAŽI` and `SAČUVAJ`.
- **One label format in v1**, the same for every prefix that is on:

  ```
  2X  CCCCC  MMMMM  K
  │   │      │      └ EAN-13 check digit
  │   │      └ mass in grams (01250 = 1,250 kg)
  │   └ article code, 5 digits
  └ the prefix, 20–29
  ```

  The scale is set to this format. If a shop's scale can't be, the row later gets a choice of
  code length (4/5/6); not before a shop needs it. The last five digits are always grams.
- **Default: all ten prefixes on** (the user's rule: everything starting with 2X is a scale
  label). A shop that uses 20–29 codes as its own barcodes turns those prefixes off.
- **`Artikal na kg ili g samo sa otkucanom masom`**, a switch right on the `Vaga` card, not in
  the dialog, so it is seen at once (user's decision, 2026-12-12); it is saved when pressed, like
  the rest of Podešavanja artikala. **Off by default** (a mistake is the cashier's, as with any
  quantity):
  - on: an article whose unit is `kg` or `g`, entered without a quantity, is not added. The
    display says `„Jabuke“ se prodaje na kg. Unesi masu, pa ×.` and the cashier types it again
    as `1,25 × 2002 PLU` (or the mass, ×, then the scan). A scale label always carries the mass,
    so it is never refused for this;
  - off: such an article gets quantity 1 (1 kg), like any other.
- The setting is per shop: every till gets it by sync (ADR-0006), and the web uses the same.

### Turning a prefix on

A prefix that is off may be in use by article barcodes. So the switch does not move at once:
the core first looks for articles whose barcode has **13 digits and starts with that prefix**
(shorter barcodes never collide, a label always has 13 digits).

- None: the switch turns on.
- Some: the switch stays off, the row turns yellow, and a warning under the prefixes says
  `⚠ 2 artikla imaju barkod koji počinje sa 23. Promeni im barkod, pa uključi 23.` with
  `PRIKAŽI ARTIKLE`. The prefixes are in two columns (20–24, 25–29), so the dialog fits
  without scrolling. That button opens the Artikli list filtered to `barkod počinje sa 23`
  (ADR-0034); the shop changes those barcodes there.
- Turning a prefix off is not checked: labels with that prefix just stop being read as scale
  labels.

### No barcode may start with a prefix that is on

While a prefix is on, no article gets a 13-digit barcode that starts with it:

- **the form** refuses it on `SAČUVAJ ARTIKAL` with a warning dialog and `OK` (user's decision,
  2026-12-12): `Barkodovi koji počinju sa 21 su za etikete sa vage. Artikal nije sačuvan. Unesi
  drugi barkod ili isključi 21 u Podešavanjima artikala → Vaga.` (ADR-0034);
- **the import** refuses the row in stage 1: `Barkodovi koji počinju sa 21 su za etikete sa vage.
  Isključi 21 u Podešavanjima artikala ili promeni barkod u fajlu.` (ADR-0035);
- **the core**, last, on every write to `items` (form, import, sync, web).

So a scanned code with a prefix that is on can only be a label, and the label is read before the
usual barcode search.

### Reading a scanned code

1. **13 digits, starting with a prefix that is on: a scale label.**
   - A wrong check digit: `Barkod nije ispravan. Skeniraj ponovo.`
   - The core takes the code `CCCCC` and the mass `MMMMM`. Mass 0: the same message.
2. **Finding the article by the label's code: first by barcode, then by PLU** (user's decision,
   2026-12-12; the PLU and the barcode are not linked, ADR-0013). Leading zeros mean nothing
   (`00206` is `206`).
   - an article whose barcode is exactly `206`;
   - otherwise, an article whose PLU is `206`;
   - otherwise `ITEM_NOT_FOUND` (ADR-0008).

   So when an article has barcode `206`, an article with PLU `206` is never found from a label.
   That is intended: the barcode wins. A shop that gives an article a short barcode decides with
   it which article the scale's code `206` means.
3. **The article must be on `kg`.** Otherwise: `„Hleb“ se ne meri: etiketa sa vage ne važi za
   njega.` The quantity is the mass ÷ 1000 (3 decimals, ADR-0012). The price comes from the
   article, never from the label. Suspended and deleted articles are refused as on any scan
   (ADR-0034).
4. **A prefix that is off, or any other length:** the usual search of ADR-0013 (steps 1–3).
5. The line adds up with the article's other lines (ADR-0027: `1,250 kg + 0,480 kg =
   1,730 kg`).

### To the PFR

- A 13-digit code starting with 20–29 is **never sent as `gtin`**, neither a scale label nor an
  article barcode with a prefix that is off: such codes are not globally unique (our
  assumption, PURS-QUESTIONS 18).

## Consequences

- A label's code has 5 digits, so an article with a PLU over 99 999 can't be sold from a label.
  Fine for the small shops we serve.
- `shop_settings` gets the ten prefix switches (all on by default) and the mass switch (off by
  default); the core owns the checks on turning one on, on every barcode write and on adding a
  line without a quantity.
- The Artikli list gets a `barkod počinje sa` filter, opened from the dialog.
- `pos-domain` tests: a label for a PLU; a label whose code matches only a barcode; PLU and
  barcode both `206` (the barcode wins); a wrong check digit; mass 0; a non-`kg` article; a prefix
  that is off (found as an ordinary barcode); turning on a prefix with colliding barcodes; a
  form and an import row refused for a prefix that is on; with the mass switch on, a `kg` and a
  `g` article by PLU and by barcode without a quantity refused, with a quantity added, and a
  scale label added; with it off, quantity 1.
- Drawn on the Mali canvas: the card and the dialog on the Artikli page (`Etikete sa vage`), the message on
  the Prodaja page (`Prodaja · artikal na kg bez mase`).

## Open questions

- **GS1 Srbija and our partners (Teron, Sparkom):** does Serbia have a prescribed meaning for
  20–29, and which label formats do shops' scales print by default? If there is a prescribed
  meaning, the defaults follow it (PLANNING 32).
- **A scale connected to the till:** legal metrology (which scales may send the weight, and
  whether the till must show it as the scale does) is not checked (PLANNING 32).

## Alternatives considered

- **Price labels (the code carries the price):** rejected (user's decision, 2026-12-12); the
  weight can't be worked back exactly, and the price would come from the scale, not the till.
- **Exact barcode search before the label (ADR-0013 step 1 first):** rejected; the rule that no
  barcode may start with a prefix that is on makes it unnecessary, and the setting says plainly
  which codes are labels.
- **A separate scale code on the article:** rejected; the label's code is looked up as the
  barcode, then the PLU, so the shop keeps one numbering.
- **A `Unesi masu` dialog for a `kg` article without a quantity:** rejected (user's decision,
  2026-12-12); the mass would be typed in a second place, and the keypad already does it as
  `masa × PLU`. A message, and only when the shop wants it.
- **A full per-prefix format setting in v1:** rejected for now; one format, and the scale set to
  it, until a shop's scale can't be.
