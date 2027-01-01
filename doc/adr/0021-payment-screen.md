# ADR-0021: Payment screen: amount on the keypad, then the payment method

- Status: Accepted 2026-12-24
- Date: 2026-12-02
- Changed: 2026-12-15 (user): the Kupac form gets the buyer's optional field
  (`buyerCostCenterId`), see "Opciono polje kupca" under Buyer; audit N-03, PLANNING 26a.
  2026-12-22 (user): every client gets `E-mail` and the choice `Račun kupcu` (paper, electronic, both), see
  "Client form by type"; audit decision A3. 2026-12-22 (user): the `Elektronski račun` row
  and dialog on Naplata, see "Electronic receipt" under Issuing the receipt.
  2026-12-24 (user): electronic delivery for every document kind, see "Amendment 2026-12-24".
  2026-12-24 (user): the Kupac form picks the document kind in one row, like the optional
  field, and the optional field stays on every document kind, see "Amendment 2026-12-24: the
  Kupac form"; audit D-16.
  2026-12-26 (user): the total moves to the bottom of the items, the receipt discount opens
  from it, the buyer has a card, the forms are windows, and every document kind looks the
  same, see "Amendment 2026-12-26".
  2026-12-27 (user): the optional row `Napomena`, see "Amendment 2026-12-27: Napomena"; audit D-26.
  2026-12-27 (user): the screen `Račun izdat` only in three cases, see "Amendment 2026-12-27:
  after issuing"; audit D-27.
  2026-12-27 (user): payments of the same type are no longer merged, one row per payment
  (ADR-0027); the change rule under "Payment rules" stands
- Builds on: ADR-0003 (numbers only through our keypad), ADR-0012 (money as decimals)

## Context

- Cashiers in Serbian shops are used to classic fiscal registers: type the amount, press the
  payment key. The sale screen already works this way for items (`qty × PLU`, ADR-0003).
- A receipt can be paid with several payments of different types (split payment). The PFR
  accepts these types: `0 Other, 1 Cash, 2 Card, 3 Check, 4 WireTransfer, 5 Voucher,
  6 MobileMoney` (fiscalization-serbia/FLOW.md).
- Card and cash are used for almost every receipt. The other five types are rare.
- The screen runs on the layouts worked on now (ADR-0031), Srednji (1366×768, also 1280×800)
  and Mali (1024×768), so the payment view must fit 768 px of height without
  scrolling the page (it was 600 px until the Mali layout moved to 1024×768, 2026-12-07).
- The design is on the "ECRS Sale Screen Concepts" canvas: artboards `S16-Naplata`,
  `S11-Naplata`, `S9-Naplata`.

## Decision

- **Payment is a mode of the sale screen (Naplata), not a new screen.** The green **Naplati**
  button under the keypad opens it. In Naplata the same green button reads
  **Vrati se u prodaju** (two lines, text only) and goes back to the sale. Going back drops the
  payments entered so far. Receipt lines are locked while in Naplata.
  - **For now (2026-12-08) the keypad Naplati is hidden.** Naplata opens from a text-only
    green **NAPLATI** button, before Parkiraj; it is disabled while the receipt has no items.
    (2026-12-14: Parkiraj removed for now and Obriši račun is RESET, ADR-0029. 2026-12-15: the
    **Račun / Avans** switch below is replaced by the `Vrsta računa` list button, ADR-0032;
    written here 2026-12-21, audit K-10.)
    On the active sizes NAPLATI, Parkiraj and Obriši račun sit in a small card above the
    keypad, in Prodaja and in Naplata; UKUPNO RSD is its own white card above the
    receipt list (small gap to the list) and stays in Naplata. On Mali Naplata hides the list, so
    the card sits on top of the payment column (the same top-left place); the keypad never moves. The **Račun / Avans** switch sits at the right of the UKUPNO RSD card
    (moved there from the header); in Naplata a white **KUPAC** button, a green person icon
    with no text, sits before it with a 16 px space; not on an advance, where the Avans card
    holds the buyer (hidden while the Kupac form is open) and opens the Kupac
    form. KUPAC is not shown in Prodaja (user's decisions, 2026-12-08). KUPAC and each half of the switch
    are never narrower than a digit key of the keypad (Srednji 84 px, Mali 92 px); the switch
    uses 16 px text so it fits the card, and the card has almost no padding so they are taller and easier to hit
    (Srednji 62 px, Mali 54 px); where they don't fit beside the total (Naplata on Srednji), they wrap to
    a second row of the card, aligned right. The keypad's **PLU** key has the colour of Račun in the switch (#075985). In Naplata
    NAPLATI becomes **◂ Stavke** (same green) that does what Vrati se u prodaju did; that keypad button is hidden.
- **Amount first, then the method.** No method is "selected". The cashier types the amount on
  the keypad and taps a payment method; that tap adds one payment of that amount.
  - **Empty or 0 means "the whole remaining amount".** In Naplata the display shows `0`, and
    its hint shows what is left to pay (`Preostalo 1.219,96 · 0 = ceo iznos`).
  - **C clears the input back to 0**, the same as on the sale screen.
  - **No message by the keypad for a payment or the buyer** (user's decisions, 2026-12-08): a
    payment shows only as its row in the payment card, the buyer only in its bar (also when it
    is set or removed). Errors (`Kusur je moguć samo za gotovinu`) still show there.
- **The payment keys are on the keypad, not on the left** (user's decisions, 2026-12-08; they
  replace the two groups Gotovina and Bezgotovinsko of 2026-12-07). In Naplata the keypad's top
  key (**PLU** on the sale screen) becomes **GOTOVINA**, with **KARTICA** above it, the two used
  most, each two cells wide; **OSTALO** sits beside KARTICA and **C** beside GOTOVINA. The
  digit keys are lower in Naplata so the keypad keeps its height (Srednji: digits 56 px
  instead of 72, payment keys 64 px; Mali: 60 px). Keys filled with the type's colour, text and
  icon white (user's decision, 2026-12-09; before: white keys with a double border). The quick cash buttons 500 · 1.000 · 2.000 · 5.000 stay removed
  (user's decision, 2026-12-08): the amount handed over is typed, then **GOTOVINA**; empty or
  0 = the rest. Every cash payment goes into the one **Gotovina** row, and what is over the
  total is change (test P-01 in [doc/testovi/prodaja/](../testovi/prodaja/p-01-brza-gotovina.md)).
  - **OSTALO** opens the modal `Ostala plaćanja` over the whole screen (user's decision,
    2026-12-08; it brings back the OSTALO of before 2026-12-07, without its own keypad): the
    title as a green chip, on its right **PREOSTALO RSD** in large red figures; when an amount
    is typed, a row under it `Uneto: 500,00 RSD` with **NAPLATI SVE OSTALO**, which drops the
    typed amount so the next tap pays the whole rest (user's decision, 2026-12-09); then two
    columns of buttons: **INSTANT**, **ČEK**, **PRENOS**, **VAUČER**, **DRUGO**,
    **KORPORATIVNA** and **BEZ NAKNADE**, each filled with its colour, white text and icon,
    and a second, smaller line, 10 px lower than before, with a larger icon;
    **ODUSTANI** (red), only as wide as its text, centred, a little apart from the buttons. One tap adds the payment and closes the modal; KORPORATIVNA and BEZ
    NAKNADE close it and open their dialogs; on an advance both are hidden.
  - **The left side of Naplata has no payment buttons** (user's decision, 2026-12-08): the
    buyer bar or the Avans card on top, the payment card in the middle.
- **One payment card**, centred vertically in the left side (user's decision, 2026-12-08; it
  was anchored at the bottom) (no header: the teal **UKUPNO ZA NAPLATU** bar is dropped, the
  amount owed is in the card's last row); it has room for one row and grows both ways:
  - one row per payment type: method icon, name, amount, and a red **X** to remove it.
    ~~A second payment of the same type is added to its row (ADR-0027)~~ Since 2026-12-27
    every payment is its own row, also a second one of the same type (ADR-0027, amended)
  - row `Uplaćeno:` (shortened from `Ukupno uplaćeno:`, user, 2026-12-22) with the sum at the right; the switch
    `Elektronski račun` at its far left (user, 2026-12-22)
  - last row **Preostalo** (red) while something is owed, then **Kusur** (green) once the
    receipt is paid in full, with the **ŠTAMPAJ RAČUN** button in that row, where it was.
    2026-12-22 (user): the word stands in small type above the amount, and `RSD` is dropped
- **Each payment type has one icon and one colour**, used everywhere it appears: the method
  buttons and the payment rows.
- **Paid in full:** once nothing is left to pay, the payment keys (KARTICA, GOTOVINA,
  OSTALO) stay in place but are disabled, greyed out (user's decision, 2026-12-07). To change
  a payment, its row's red **X** removes it and the keys are back.
- **Issuing the receipt:** **ŠTAMPAJ RAČUN** sits in the middle of the payment card's last row
  (Preostalo / Kusur). It is always visible but disabled (grey) until the receipt is paid in
  full, then enabled (dark green). On an advance, **ŠTAMPAJ AVANS** is enabled as soon as one payment is
  entered, also for less than the amount entered (ADR-0029; user's decision, 2026-12-08).
  - **One switch, the choice of paper in the dialog** (user, 2026-12-22; replaces two versions
    of the same day, the PAPIR / E-MAIL / OBA buttons and the two switches side by side, and
    wins over the next point where they differ). The `Uplaćeno:` row has only the switch
    `Elektronski račun` with the e-mail under it. A tap anywhere on it, on or off, always opens
    the dialog **Elektronski račun**: `E-mail`, the row `Podrazumevana adresa`, under it the
    switch **`Štampaj i papir`**, then the footer lower, with more space above it. The
    sentence on top is 18 px, `Račun se šalje na e-mail i`, and ends in 20 px extra bold with a
    green `štampa se` or a red `ne štampa se`, following the paper switch (user, 2026-12-22; the
    red is the user's exception to ADR-0031 "Four colours"). `POTVRDI`
    turns the electronic receipt on with that address and that choice; `ODUSTANI` leaves this
    receipt on paper only (switch off). `Štampaj i papir` starts from the setting in
    **Podešavanja → Račun, `Pošalji elektronski i štampaj`** (a switch, off by default, which
    keeps "electronic means electronic only" below); the dialog changes it for one receipt. For
    a saved client the choice on the client (`Račun kupcu`, "Client form by type") decides, not
    the setting: `Samo elektronski` and `Elektronski i štampan` turn the switch on by itself,
    the second with paper; `Samo štampan` leaves it off. The buyer bar shows which one it is
    with the chip `Samo elektronski` or `Elektronski i štampan` and the e-mail, so the cashier
    sees before issuing what will happen; the dialog opens with the same values and changes them
    for one receipt only. The setting is the start only for buyers without an electronic choice. The issuing button: off `ŠTAMPAJ RAČUN`, on `POŠALJI RAČUN`, on with paper
    `POŠALJI I ŠTAMPAJ`. Offline the switch is off and disabled with `Nema interneta`, and the
    receipt is printed.
  - **Electronic receipt** (2026-12-22, audit A3). **Electronic means electronic only:** the
    till mails the receipt and prints nothing (user, 2026-12-22), unless `Štampaj i papir` is on. The user decided this knowing
    the risk: Pravilnik 31/21 čl. 13 asks for a printed receipt in a shop and allows the
    electronic one only beside it, with the buyer's consent (`answers/receipt-by-email.md`);
    PURS question 40 stays open. The other decisions: one
    issuing button, and the choice is **`Elektronski račun`** with a switch (ADR-0031
    "On/off is a switch") in the payment card, at the far left of the `Uplaćeno:` row; it shows
    as soon as the card shows. With the switch on the button reads **POŠALJI RAČUN** instead of
    ŠTAMPAJ RAČUN. When the buyer on the receipt is a client with an electronic
    `Račun kupcu`, the switch is on by itself and the row's second text is only the e-mail,
    `ime@firma.rs` (user, 2026-12-22), so the cashier sees before issuing that this buyer gets an electronic
    receipt and where; turning it off skips the mail for this receipt only. The buyer bar on Naplata
    shows such a client with a small chip (see above) and the e-mail in full beside it, so the
    cashier can read it out to the buyer; the dialog opens with that e-mail filled in (user,
    2026-12-22). Otherwise it is
    off; turning it on opens the dialog **Elektronski račun**: field `E-mail` (system
    keyboard, the client form's check), under it a pressable row `Podrazumevana adresa ·
    info@firma.rs` that fills the field (the address from Podešavanja → Račun,
    `Podrazumevana adresa za elektronski račun`, prefilled with the firm's e-mail; the row is
    hidden while that setting is empty; the firm then forwards the mail itself, which is the
    common practice, user 2026-12-22), footer `ODUSTANI` / `POTVRDI` (POTVRDI disabled until
    the address is valid). After POTVRDI the row shows that e-mail; a tap on the row's text
    opens the dialog again. When a client without an e-mail is on the receipt, the confirmed
    address is saved on that client; `Račun kupcu` stays `Samo štampan` (one receipt is a request,
    the choice on the client is standing consent). Issuing signs the receipt, prints
    nothing and queues the mail (ADR-0006 outbox; PDF of the journal text plus the verification
    link, subject `Fiskalni račun <PFR number>`); the screen after issuing (Račun izdat,
    ADR-0020) shows the QR and says `Elektronski račun poslat na …` or `Poslaće se kad kasa
    bude na mreži`. Offline: see the point above. v1 sends by e-mail only; `Mobilni` on the client and SMS / Viber / WhatsApp wait
    for PLANNING 51. Boards `S9-Naplata` (row), `S9-Naplata-Elektronski` (dialog).
- **Obriši račun** asks first, in a dialog with a red border and its title as a red chip on
  it, and a warning sign with one item per line: `Sve se briše:`, `Stavke: N`, `Iznos: … RSD`
  (number and total bold), `Kupac, uplate i avans`, `Počinje novi račun.`; then
  **OTKAŽI** / **OBRIŠI RAČUN**, 20 px apart (user's decisions, 2026-12-08 and 2026-12-09). It then clears everything,
  as issuing does: the lines, the buyer, the payments, the advance and its link, the note,
  and the switch goes back to Račun.
- **Buyer:** the white **KUPAC** button on the UKUPNO card (Naplata only) opens the form `Kupac na računu`
  in the left column, not a dialog (user's decision, 2026-12-08; the keypad's KUPAC key gave
  its place to GOTOVINA the same day). While it is open,
  nothing of the payment shows in that column: no buyer bar, Avans card, payments, Preostalo /
  Kusur or ŠTAMPAJ RAČUN, only the form (user's decision, 2026-12-08); the keypad and
  the card with `◂ Stavke` stay. The form is white with a 2 px #0F766E border and its
  title as a green chip on the top border, like the Avans card. The form has the document type,
  then the number (the document entry rule of ADR-0025, user's decision, 2026-12-06).
  - **Types: the whole codebook** of the guide v1.17, 9.8 (19 codes, listed in ADR-0025; user's
    decision, 2026-12-08), each shown with its code. **The six buttons and OSTALO described
    here are replaced by one row, see "Amendment 2026-12-24: the Kupac form".** Six are buttons, 4 in a row: `10` PIB,
    `14` PIB gazdinstva, `11` JMBG preduzetnika, `20` Lična karta, `23` Pasoš, `30` Strani
    pasoš; the seventh button, **OSTALO**, two cells wide, opens the modal `Vrsta dokumenta`,
    the same one as in Novi klijent: all 19 types (the six main ones too) in four columns on
    one screen, **◂ NAZAD** in the last row (user's decision, 2026-12-09); a type picked there
    that is not one of the six takes the OSTALO button's place. One tap picks (no dropdown, never Android's native
    picker); the type starts on **PIB**, or on the buyer already set.
  - **The number is typed on the same keypad** as the amounts: the digits go into the field,
    **C** clears it, **Potvrdi** confirms, and the payment keys are greyed; the keypad display does not change,
    as the field has the focus. The field has the focus, its text selected, when the form
    opens and after each type change. The system keyboard opens only on request, with **ABC**
    beside the field, and by itself for the types that may have letters (ADR-0026 rule 9).
  - **Formats:** PIB 9 digits (`10`, `14`) with its check digit (ISO 7064 MOD 11,10; `PIB nije
    ispravan: proveri cifre.`), JMBG 13 (`11`, `15`), `12` PIB and JBKJS as 9 + 5
    digits, shown and sent as `12:PIB:JBKJS`; `16` BPG exactly 12 digits; `13`, `20`, `21`, `23` digits only with no
    fixed length (the guide fixes none; its own example is `20:0023456`); `22`, `30`–`36`, `40`
    letters and digits, up to 20, letters upper case.
  - **The buyer bar on Naplata is a button** (user, 2026-12-22): a tap on it opens `Traži
    klijenta` at once and the picked client replaces the buyer; closing it changes nothing.
    The trash or X on the bar still removes the buyer. The KUPAC button stays, because only its
    form takes a typed document and the optional field.
  - **TRAŽI KLIJENTA** in the form's header opens the modal `Traži klijenta` (user's
    decisions, 2026-12-08). It is one modal for every place that needs a client: over the
    whole screen, the search field on top and focused when it opens (the system keyboard, as
    the search is by name), a search by anything a client has (name, document number, PIB,
    matični broj, account, corporate card), at most 50 rows of 64 px (name; code, type and
    number) with `Svi klijenti: N` (empty search) or `Pronađeno: N`, and `… i još N`; a tap fills the caller's fields (here the
    type and the number) and closes it, **ODUSTANI** only closes it. Klijenti keep companies
    with a PIB and every other buyer with its document (a farm with BPG, a school with PIB and
    JBKJS, a foreigner with a passport).
  - **Novi klijent from the search** (user's decision, 2026-12-09): at the end of the search
    row an icon button (person with +, `Dodaj novog klijenta`) opens the modal **Novi klijent**,
    the one modal for every place a client is added (this search, the corporate card, Klijenti).
    Title as a green chip. **The document type comes
    first**, as one field (`Izaberi vrstu dokumenta ▾`); a tap opens its own modal
    `Vrsta dokumenta` with all nineteen types in four columns, on one screen without scrolling,
    **◂ NAZAD** (closes without a pick) in the last row beside 40; a tap picks one. **No JMBG
    is saved** (user's decision, 2026-12-12): `11` JMBG preduzetnika and `15` JMBG fizičkog
    lica stay in that modal, disabled, the reason in the second line (`JMBG se ne čuva — upiši
    ga na računu.`); the Kupac form still takes them for one receipt. The default
    is **10 · PIB**; from the Kupac form its type is preselected, unless it is 11 or 15, then
    10 · PIB (user's decisions, 2026-12-09). The type decides the rest: the form's fields by the type's group, as on Klijenti (table
    "Client form by type" below). **Required: type, number, name**; the same type and number cannot be saved
    twice. What was typed in the search comes along (digits as the number, text as the name).
    Saved from a receipt, the client is picked at once (the form gets its type and number) and
    the search closes. From the corporate card the type is fixed to PIB. **OTKAŽI** /
    **SAČUVAJ KLIJENTA**, 20 px apart.
  - A number typed by hand is looked up in Klijenti too: when the type and the number are
    there, the form shows the client's full name under the number, and the bar shows the name
    with the document.
  - **Opciono polje kupca** (`buyerCostCenterId`, guide v1.17 9.8; checklist 16 П4, required
    for class Napredni; user's decision, 2026-12-15). It is not required. Below the number there
    is one row **OPCIONO POLJE** with `nema ▸`. A tap opens the modal `Opciono polje kupca`, built
    like `Vrsta dokumenta`. It has six buttons, each with its code: `20` SNPDV (broj obrasca),
    `21` LNPDV (broj obrasca), `30` PPO-PDV, `31` ZPPO-PDV, `32` MPPO-PDV and `33` IPPO-PDV
    (the last four are the Poreska uprava's broj overe). **BEZ OPCIONOG POLJA** clears the field,
    and **◂ NAZAD** closes the modal without a pick. One tap picks.
    - After a pick, the row shows the code and the name, and a second field `Broj` opens under
      it. The number is typed on the keypad, as for the document number, with **ABC** for
      letters. The guide fixes no format; the core checks only that the field is not empty and
      that code plus number is at most 15 characters (`20:` + 12). The API says 50, but the
      SUF error table says 15.
    - The core sends `ŠIFRA:broj`, e.g. `20:123/2026`, and accepts only these six codes, plus
      `50` and `60`. The PFR's journal prints it as `Опционо поље купца:`.
    - With a code picked and its number empty, **Potvrdi** is off. **Ukloni kupca** clears the
      optional field too, so it never goes on a receipt without a buyer ID.
    - The bar's line 2 starts with it, before the client's name: `(20) SNPDV: 123/2026 · …`.
  - **Not in the modal:**
    - `50` (corporate card number) is set only by KORP. KARTICA (below). That payment replaces
      an optional field typed before.
    - `60` (period) belongs only to the monthly summary refund (PLANNING 20).
    - `10` ZPPPDV, `11` operater za refakciju and `40` jednonamenski vaučer are not offered.
      Another vendor's ESIR has them, but no official source does
      (`fiscalization-serbia/answers/buyer-cost-center-codes-10-11-40.md`). They are added only
      once PURS confirms them (PLANNING 23b, 26a).
  - **The same field wherever the buyer is entered:**
    - the KUPAC part of the Avans card (ADR-0029);
    - KUPAC on Predračun (ADR-0032);
    - Refundacija računa (ADR-0025). There it starts with the original receipt's optional
      field, and the cashier may change or remove it.
  - A fixed optional field per client (an embassy always `20:`) waits for Klijenti
    (`sekcije/klijenti.md` §10).
  Both fields are required for **Potvrdi**; **NAZAD** (red) goes back to the payments as they
  were; **Ukloni kupca** clears a buyer set earlier. After it Naplata shows the buyer in a
  compact white bar on top (a #5EC2B4 border, no green fill) with a trash icon, 56×48 px with room around it (red, it takes the buyer
  off the receipt; user's decision, 2026-12-07). A small `KUPAC` tag sits in the bar's top
  left corner; line 1 is the code, the short document name and the number,
  `(10) PIB: 109876541`; line 2, in small type, the client's name if found in Klijenti and
  who the document is for, `Prevoz Jović d.o.o. · domaće pravno lice` or
  `Poljoprivredno gazdinstvo Marković · pravno lice, poljoprivredno gazdinstvo` (user's
  decision, 2026-12-08). On an advance the Avans card shows
  the buyer instead, in the same form, in its `KUPAC` part (ADR-0029). The keypad no longer guesses the type from the length (9 digits = PIB, 13 =
  JMBG): a 9-digit ID card number was read as a PIB. Design `S11-Naplata-Kupac`,
  `M-Naplata-Kupac`; test P-07.
- **Promet bez naknade** (goods given without payment that VAT law treats as a sale; technical
  guide §9.7; user's decisions, 2026-12-07): **BEZ NAKNADE** opens a warning `Promet bez naknade`: the **whole receipt** goes without payment, the VAT is
  charged and paid, and after **NASTAVI** the receipt is printed and closed at once; the amount
  and the VAT; **OTKAŽI** (red) and **NASTAVI**. No reason is asked (the earlier required
  Razlog is dropped).
  - Always the whole receipt: payments entered before are dropped, not refused; the warning
    then adds `Unete uplate se poništavaju.`
  - The ESIR core sends a Promet Prodaja at full price, every item name prefixed `00:` (added by
    the ESIR, not typed), one payment Drugo bezgotovinsko for the total, and prints
    `Промет без накнаде` in the advert area below the end line.
  - Not on an advance or on a receipt from an advance (the key is not shown). The buyer ID is
    optional (KUPAC). A refund follows ADR-0030: Drugo bezgotovinsko, items again with `00:`.
  - Reports and the presek show it on its own line **Bez naknade** (amount, VAT,
    cashier), apart from real Drugo bezgotovinsko.
  - Samples, promotional material and small gifts are not recorded at all (guide §9.7).
  Design `S11-Naplata-BezNaknade`; test P-08.
- **Vaučer** (user's decision, 2026-12-07): a gift card, money voucher or internal card that
  pays for goods (Pravilnik čl. 6 t. 6). The till records only **Vaučer and the amount**, like
  a card: no tax rate (the VAT comes from the items, so one voucher can pay items of all
  rates), no voucher number, balance or expiry (the shop keeps those). The only limit is the
  one for every non-cash type: not more than what is left to pay. A single-purpose voucher is not paid
  with this button (no receipt is issued for it).
  - **Selling a multi-purpose voucher** has no fiscal receipt: VAT arises when it pays for
    goods (Ministry of Finance opinion, 22.03.2024, seen only as a summary; to be confirmed).
    The till does not sell them in v1.
  - **Single-purpose voucher** (guide §9.5): one for known goods or services, so its rate is
    known. It is sold as a catalog article `Jednonamenski vaučer` per rate (20 Ђ, 21 Е, 22 Г,
    23 А; the price typed at each sale), on a receipt of vouchers only, all of one rate
    (`Na jednom računu vaučer može biti samo po jednoj stopi`, `Vaučer se prodaje na posebnom
    računu`), paid by any type but Vaučer (`Vaučer se ne plaća vaučerom`). When it is used,
    **no fiscal receipt** is issued (the VAT was paid at the sale); the non-fiscal document
    for it is PLANNING.md 19. Money back for a voucher not used is a refund (ADR-0025) with
    the voucher article.
  - **Korporativna kartica** (guide §9.4; user's decision, 2026-12-07): **KORP. KARTICA** opens the dialog `Korporativna kartica` (green, the shop's colour; it says only
    `Ceo račun … ide na račun firme i odmah se štampa.`): a search **Firma ili kartica** (name,
    PIB or card number) always shows `Pronađeno: N` and **at most 5 companies**, one row each,
    then `… i još N — kucaj dalje da suziš.` (no long list; user's decision, 2026-12-07). A
    picked company shows its name and PIB with **Ukloni** (it drops the pick) and its active cards as chips under **Izaberi karticu**, each with the
    card number and under it the card's note, the vehicle registration or the employee's name
    (`6666666` / `Kamion NS-123-AB`; user's decision, 2026-12-07; one card is picked already).
    A company with more than 6 active cards (a taxi fleet with 20) gets a filter above the chips
    (number, registration or name), `Aktivnih kartica: 18` or `Pronađeno: 2 od 18`, at most 6
    chips in their saved order (a pick only colours the chip, it never moves it), and `… i još N`. The company search also finds a card by its
    registration or name, and **a card's full number, scanned or typed, picks the company and
    the card at once** (a barcode or QR on the card is read by the scanner like a keyboard; a
    magnetic or chip-only card is typed) and **+ Nova kartica**; a company with none says `Firma nema sačuvanu
    karticu. Unesi novu.`; `+ Upiši PIB i karticu` opens **PIB firme**
    (9 digits): **PIB and the card number are enough to pay**, nothing has to be saved (user's
    decision, 2026-12-07). **Broj kartice** is typed, or tapped from the company's saved active
    cards; a blocked card is refused (`Kartica … je blokirana.`). A company is saved only
    through **+ Dodaj klijenta**, which opens the same **Novi klijent** modal, its type fixed to
    PIB (naziv, corporate cards; **OTKAŽI**, **SAČUVAJ KLIJENTA**); saved, the company is
    picked in the dialog with its first card. A new card of a saved company can be kept with
    the box **Sačuvaj karticu uz firmu u Klijentima** (off by default). Then
    **PLATI KARTICOM FIRME** charges the whole receipt and at once prints and closes it, like
    BEZ NAKNADE; **OTKAŽI** red (user's decisions, 2026-12-07).
  - **Client form by type** (user's decisions, 2026-12-12): one form, its fields by the
    type's group; the group's name is the label of the form's card. JMBG (11, 15) is not saved.
    Corporate cards only where the buyer has a PIB, because the monthly Promet Refundacija
    gathers the receipts with the company's PIB (guide §9.4).

    | Card label | Types | Number | Name field | Matični broj / Dodatno | Računi | Korp. kartice |
    |---|---|---|---|---|---|---|
    | `Firma` | 10 | PIB, 9 digits | `Naziv firme` | `Matični broj` | yes | yes |
    | `Budžetski korisnik` | 12 | PIB 9 and JBKJS 5, two fields | `Naziv ustanove` | `Matični broj` | yes | yes |
    | `Poljoprivredno gazdinstvo` | 14, 16 | PIB 9 / BPG 12 | `Naziv gazdinstva` (14), `Nosilac gazdinstva` (16) | `Matični broj` | yes | 14 only |
    | `Fizičko lice` | 13, 20, 21, 22, 23 | the document's number | `Ime i prezime` | `Dodatno` | no | no |
    | `Strano lice` | 30–36, 40 | the document's number | `Ime i prezime` (40: `Naziv`) | `Dodatno` | no | no |

    One slot in the form, two meanings (user's decision, 2026-12-12): `Matični broj` (8 digits,
    optional) for 10, 12, 14, 16; `Dodatno` (free text, up to 50, optional) for the others: a
    note for the shop, never printed or sent to the PFR. They are two columns in `esir.db`
    (`maticni_broj`, `dodatno`). Changing the type, of a new or a saved client, to one whose slot is the other
    one (`Matični broj` ↔ `Dodatno`) simply clears it (user's decision, 2026-12-12: the
    matični broj is optional, nothing to keep); between types with the same slot it stays.

    **E-mail and `Račun kupcu`** (user's decisions, 2026-12-22, audit A3; `Račun kupcu` replaces
    the switch `Šalji račune mejlom` of the same day): every type has, after the `Matični broj`
    / `Dodatno` row, an optional `E-mail` field (native text field, system keyboard, checked
    while typing: `E-mail nije ispravan (npr. ime@firma.rs).`) and under it a choice of three,
    one always picked: **`Samo štampan`** (default), **`Samo elektronski`**, **`Elektronski i
    štampan`**. It is one joined toggle of three parts
    across the form's full width, and the e-mail field is longer than the other fields with
    15 px text, so long addresses fit; neither lines up with the other inputs (user,
    2026-12-22). The two electronic ones are disabled until the e-mail is valid (`Upiši
    e-mail.`); when the e-mail is cleared or becomes wrong, the choice goes back to `Samo
    štampan` by itself. When the client is the buyer, Naplata starts from this choice and shows
    it ("Electronic receipt" above). The mail goes through the backend, and a failed send is
    retried (ADR-0006 outbox). The e-mail is personal data: on the till only,
    synced like the rest of the client (ADR-0006), never printed or sent to the PFR. Two
    columns in `esir.db` `customers`: `email`, `receipt_delivery` (`paper` by default,
    `electronic`, `both`; the core refuses the last two without an e-mail).

  - **A saved client keeps its identity** (user's decisions, 2026-12-12 and 2026-12-13):
    once saved, its **number** (PIB, BPG or the document's number) never changes, with
    or without receipts. A client of the types with `Matični broj` (10, 12, 14, 16) may still
    change its **name** (receipts already issued keep their own copy) and its **matični broj**,
    which is optional and often entered later (user's decision, 2026-12-13; same check as on a
    new client); a `12` may also change its **JBKJS**, still required and checked as on a new
    client: the PIB is the client's key, unique in the shop, the JBKJS only a fact about it
    (user's decision, 2026-12-13; guide v1.17 §9.8 knows `12` only as `PIB:JBKJS`, and no rule
    says a JBKJS never changes). A PIB typed wrong stays with its client, which can then be
    renamed (name, matični broj, JBKJS) to the real holder of that PIB, while the right PIB is
    added as a new client;
    its **type** can move only between the PIB types **10, 12 and 14** (a saved 16 keeps its type, shown read-only), because the PIB stays the
    same (12 then asks for the JBKJS; leaving 12 drops it); the other types are disabled in the
    picker. A client of the other types (no PIB, no matični broj: 13, 20–23, 30–36, 40) keeps its
    type and number but may change its **name** (`Ime i prezime`, 40: `Naziv`; user's decision,
    2026-12-13): the fiscal receipt carries only the buyer ID (`ИД купца: 20:…`), never the
    name (guide v1.17 П4 pp. 26-27), and receipts already issued keep their own copy. On a saved
    client the read-only number is drawn like the name field: label above, a full-width field
    under it. A field label too long for its column (`Diplomatska legitimacija *`) wraps to a
    second line, still left of the field, never cut with `…`; a form with neither `Računi` nor
    `Brisanje klijenta` has no right column, and its first card spans the full width (user's
    decisions, 2026-12-13). A mistake is fixed by deleting the client
    while it can be deleted (below) and adding it again; otherwise it is turned off and a
    new client is added. No explanatory line on the form (hints come back later behind an info
    icon, PLANNING 37). **One PIB is one client** across 10, 12 and 14, an inactive one
    included: a PIB already saved under any of them can't be saved again (`Klijent sa ovim
    PIB-om već postoji. Nađi ga u listi klijenata.`). Always editable: `Matični broj` (10, 12, 14, 16), `Dodatno`, bank
    accounts, corporate cards (add, edit, block) and **Aktivan**.

  - **A client is deleted only if it was added on this till and no receipt carries it**
    (user's decisions, 2026-12-13; they replace "a saved client is never deleted" of
    2026-12-12). It is there only to fix a mistake made while entering a client, right after
    it; a client with even one receipt stays, and a new client is added instead. Every client
    has a flag **`dodat_na_kasi`** (true: added on a till; false: came down from the server,
    ADR-0006). When it is true and the till's database has no receipt with the client, a card
    under the Računi card holds only **OBRIŠI KLIJENTA** (dark red), with the help text
    `Klijenta je moguće obrisati samo dok mu nije izdat nijedan račun.` to its right; in every other case the
    card is not shown at all (not disabled), and the client can only be turned off. The button
    asks first (`Obrisati klijenta?`, the name, type and number, `Ovaj klijent će biti
    izbrisan.`, **OTKAŽI** / **OBRIŠI**) and then returns to the list with `Obrisano: <naziv>`.
    Every saved client has the switch **Aktivan** in the page header, with no hint line under
    it; an inactive client stays in the Klijenti list (greyed, `neaktivan`) and is not offered
    in `Traži klijenta`, the Korporativna kartica dialog or the lookup of a typed number.
    Receipts keep their own buyer ID and name. A bank account can always be removed, also one
    used before, since no receipt carries it (user, 2026-12-13).

  - **Klijenti** (a main-menu item after Artikli; board `PC-Klijenti`, all three layouts) is the shop's base of
    clients: **every buyer with its document**, the same clients as `Traži klijenta` and
    **Novi klijent** (user's decision, 2026-12-12; it replaces "companies with a PIB only" of
    2026-12-07). The list shows each client's **document type and number** (`10 · PIB
    101234569`, `30 · Strani pasoš X1234567`) and its search finds any document number. The
    list with a search, **+ Novi klijent**, which opens the client form as its own page (the same fields, rules and messages as the modal **Novi klijent** in Naplata; two layouts, one set of rules, 2026-12-12);
    a picked client is edited in its form: the **document type** (once saved, only between the PIB types 10, 12 and 14, see "A saved client keeps its
    identity" below; user's decision 2026-12-13; the slot is cleared when it changes meaning (below); a client with
    corporate cards can't move to a type without cards: those types are disabled with the reason
    `Klijent ima korporativne kartice.`), the **number** (typed on a new client only, never changed once saved; its format by the type, ADR-0025; the same
    type and number not twice), and the fields of the type's group (table below): the name,
    **matični broj** (8 digits with its check digit, mod 11, `Matični broj nije ispravan:
    proveri cifre.`; optional), **any number of bank
    accounts** (`Računi`, only for 10, 12, 14 and 16: no bank account is kept for a natural or
    foreign person, 13, 20–23, 30–36, 40, since no fiscal document needs the buyer's account and
    it is personal data; user's decision, 2026-12-13; 3-13-2 digits, the short form padded with zeros, the mod-97
    control checked, not twice; the bank is filled from the first 3 digits and is optional, typed
    by hand only when the code is not in the list, the same on the page and in the Naplata modal,
    user's decision 2026-12-12; **+ Dodaj račun**), and then **any number of corporate
    cards**, only for the types with a PIB (user's decision, 2026-12-07; types 2026-12-12) (number, a note such as the vehicle
    or the employee, **Aktivna / Blokirana**; the card number is **digits only, up to 13** (an EAN-13 barcode fits), unique across all
    cards of the shop, because the shop itself issues the cards (Pravilnik 49/22 čl. 2a; user's
    decision, 2026-12-12); a card is edited in **Izmena kartice** (tap the row): its note can always be
    changed, its number never (a wrong number: delete the card and add it again); `OBRIŠI` in the dialog asks nothing more, and like every card change it is written only when the client is saved (`NAZAD` drops it), **Aktivna** is a
    switch there and the list shows `Aktivna` / `Blokirana` as text; **a card is deleted only
    while no payment was made with it**, a used card can only be blocked, so the receipts, the
    monthly refund and the history keep it (user's decisions, 2026-12-12 and 2026-12-13), **+ DODAJ KARTICU**, no
    number twice); **SAČUVAJ**, **NAZAD** (the page; the Naplata modal has **SAČUVAJ KLIJENTA**,
    **OTKAŽI**). Podaci avansa and Podaci predračuna pick a client with **TRAŽI KLIJENTA**
    (ADR-0029), as the Kupac form does. The Naplata dialog reads and fills the same list. The list is edited **on the till and on the web** (user's decision, 2026-12-12; a client changed on both: the later change wins, by the record's `updated_at`, wherever it was made; **replaced 2026-12-30** by ADR-0006: the till pulls first, and the server's row wins) and syncs **only
    through our server** (user's decision, 2026-12-07): no link from till to till; a change
    goes up through the outbox and down to the shop's other tills like the catalog
    (ADR-0006); offline a till uses its last copy and sends its changes later. It pays the whole
    receipt: one payment Vaučer for the rest, the buyer set to the client's own ID (`10:PIB`,
    `12:PIB:JBKJS` or `14:PIB`; a company typed new: `10:PIB`) and
    `50:` card number in the buyer's optional field (`buyerCostCenterId`); the message after it
    reads `Račun izdat · kartica firme 6666666 · …`. Payments entered before are dropped (the dialog says
    `Unete uplate se poništavaju.`); not on an advance or a receipt from one.
    The legal basis is Pravilnik 49/22 čl. 2a (the card is issued by the seller, a written
    contract, the debt set per calendar month or shorter); the company gets a VAT e-invoice
    through SEF, outside the till. After the month the ESIR **may** issue (optional, čl. 2a
    st. 3) one summary Promet Refundacija per company (Vaučer, the company's PIB,
    `60:DDMMYYYY_DDMMYYYY`, reference = the company's last receipt of the period); that screen
    and the contract list are PLANNING.md 20.
  Test P-09.
- **Payment rules (checked in the ESIR core, not the UI):**
  - every type can pay part of the receipt and be combined with others (Pravilnik čl. 6
    st. 2), except two that are always **the whole receipt** (user's decision, 2026-12-07):
    **Korporativna kartica** and **BEZ NAKNADE**; both drop the payments entered before and
    say so (`Unete uplate se poništavaju.`)
  - the order of payments does not matter (user, 2026-12-14): change is given from the cash
    of the receipt, whenever it was entered. A payment is accepted if, with all entered ones,
    the non-cash payments together are at most the receipt total and the change (all
    payments − total) is at most the cash entered. Example, total 239,97: cash 200 then card
    200 is accepted as card 200 then cash 200 is, change 160,03
  - otherwise it is refused (`Kusur je moguć samo za gotovinu`), e.g. card 300 on 239,97;
    money goes back the way it came (ADR-0030)
  - for cash with change, the amount sent to the PFR is what stays in the till, not what the
    customer handed over (FLOW.md)
- **Sizes scale per layout** (Srednji, Mali); the layout and the order stay the same.

## Amendment 2026-12-24: every document can be delivered electronically

- **The rule** (user's decision, audit D-19): every document kind the till issues can be sent
  to the buyer by e-mail, at issuing, the same way as a Račun. A kind added later gets it too;
  a document without electronic delivery is a gap, not a choice. Why: PURS's manual testing
  asks for electronic delivery "за све врсте фискалних рачуна које подржава"
  (`fiscalization-serbia/answers/receipt-by-email.md`).
- **One procedure.** Avans, Predračun and Refundacija use the row and the dialog of the Račun
  ("Electronic receipt"), with the document's word: `Elektronski avans` / `Papirni avans`,
  `Elektronski predračun`, `Elektronska refundacija`, `Elektronska kopija`; the main button
  `ŠTAMPAJ …` / `POŠALJI …` / `POŠALJI I ŠTAMPAJ`. The default comes from `Račun kupcu` on the
  client and the setting `Pošalji elektronski i štampaj`, for every kind; the cashier can
  change it for that one document.
- **A later delivery is a copy.** A ПП, ПР, АП or АР already issued is not mailed again as the
  original (the rules don't say whether that is a second copy of the receipt, Pravilnik čl. 13
  st. 5). The copy modal (ADR-0033 "Kopija asks first") gets the same row: the copy (КП, КР)
  is printed, mailed or both. A predračun has no copy; ŠTAMPAJ PONOVO gets the same row and
  sends the stored predračun, no new PFR document (ADR-0032).
- **Paper that stays:** the КР with the buyer's signature after a cash refund is always
  printed (guide §9.6, ADR-0025).
- **How the mail goes:** through our backend, from one address of ours; the user sets up no
  mail account (ADR-0009, PLANNING 27). Without our server there is no electronic delivery.
- Training (ОП, ОР) and РР have the same row since 2026-12-25. An РР is mailed only when it is
  issued (cancelling a predračun); a training ОП has no copy.

## Amendment 2026-12-24: the Kupac form

- **The document kind is one row, not buttons** (user's decision, audit D-16). The six kind
  buttons and **OSTALO** (2026-12-08) are gone. The form now has four rows, in this order:
  1. **DOKUMENT KUPCA**, showing `Izaberi ▸` until a kind is picked, then the code and the
     name. A tap opens the modal `Vrsta dokumenta`, the same one as in Novi klijent: all 19
     kinds, one tap picks.
  2. the document number;
  3. **OPCIONO POLJE**, the same kind of row (unchanged, see "Opciono polje kupca");
  4. the number of the optional field.
- **On an advance** the modal `Vrsta dokumenta` also has **BEZ DOKUMENTA**.
- **The same form everywhere** the buyer is entered: Naplata, the Avans card (ADR-0029),
  Predračun (ADR-0032), Refundacija (ADR-0025).
- **The optional field stays on every document kind**: Račun, Avans, Predračun; a Refundacija
  starts with the original's. The proposal to keep it only on a ПП (audit K-23) is dropped.
  Why: the PURS help for manual testing ties the field to a ПП, but the guide v1.17 item 17
  asks for it on every sample receipt with a buyer ID, Предрачун and Аванс included, and the
  API has no limit by receipt kind (`fiscalization-serbia/answers/optional-buyer-field.md`).
- **Still open:** the two sources disagree, so PURS question 41 is to cite both (it is not yet
  in `PURS-QUESTIONS.md`). K-23 stays open until PURS answers.
- Everything else under "Buyer" stands: the formats, the keypad entry, TRAŽI KLIJENTA, the
  codes of the optional field.

## Amendment 2026-12-26: the total, the receipt discount, the buyer card and the windows

Accepted by the user on the boards (reference board `S9-Prodaja-Proba-UkupnoDole-Popust`;
log in `doc/sekcije/README.md`). It replaces the UKUPNO RSD card on top, the KUPAC button and
the buyer bar, and the Kupac form in the left column described above.

- **No card with the total on top.** The top row is one card with `NAPLATI` (in Naplata
  `◂ STAVKE`) and the bin. The `Vrsta računa` selector is in the header.
- **The totals block:**
  - Prodaja: at the bottom of the items card, under a 2 px line; the items scroll above it.
  - Naplata: at the top of the payment card, in place of the hint about typing the amount.
  - With no discount it is one row: `UKUPNO RSD (n)`, where `n` is the number of lines, a
    pencil and `0%`.
  - With any discount, on a line or on the receipt, it has three rows: `Ukupno (n)` at the
    prices before any discount; `Popust` with the pencil, the receipt percentage (no minus)
    and the amount (with a minus); `UKUPNO RSD`.
  - The label `UKUPNO RSD` is 14 px, the amount 20 px bold.
- **The receipt discount opens from the block:** the whole block is one button that opens
  the window `Popust na račun` (percentage only, ADR-0012). Where the document takes no
  discount the pencil is grey or absent and the block opens nothing.
- **The buyer card.** On Naplata a card under the display carries the document's name
  (`Račun`, `Avans`, `Predračun`) with the date and the buyer, and the chip `DODAJ KUPCA`
  when there is no buyer or `IZMENI` when there is one. A tap opens the buyer window.
- **The buyer form is a window** over the dimmed screen, in the frame of `Popust na račun`.
  - The screen behind stays exactly as it was; the window may cover part of it, the total
    included. The form has no total of its own.
  - The window has its own keypad (0–9 and `C`) for the document number, because the dimmed
    screen covers the keypad on the right.
  - `Podaci avansa`, `Podaci predračuna` and the optional field are the same form, so they
    are windows too. `Podaci za uplatu` of a predračun is also a window, without a keypad:
    the account number is typed on the system keyboard, as before.
  - The fields, the lists and the buttons of the forms are unchanged.
- **Avans and Predračun work the same as Račun** (user): the same totals block, buyer card,
  windows, bin and keypad. A new advance and a new predračun take line and receipt discounts
  as a receipt does. What stays different is in ADR-0029 and ADR-0032: the locks of a
  document made from another document, the Doplata, and each document's own fields.
- **Refunds and cancellations** show the one-row block, with no discount.
- **A list scrolls to what was just added** (user, 2026-12-27). When a line is added on
  Prodaja or a payment on Naplata and the list is longer than its area, the list scrolls by
  itself so the new row is fully visible. An entry merged into an existing line scrolls to
  that line and highlights it (ADR-0027). Only the list's own area scrolls, never the screen.

## Consequences

- One key press fewer than "select method, type amount, press UPLATI", and no hidden
  "selected method" state to forget.
- Paying the exact amount by card or cash is one tap: `0` (or nothing) plus the method.
- The keypad's top key changes meaning between sale and payment (PLU / GOTOVINA, with KARTICA
  and OSTALO above it in Naplata). The label changes with it, so the cashier always sees what
  it does. Both use the same "number first, then the key" pattern, and the amount is paid on
  the same keypad it was typed on, like a classic register.
- The print button is next to the amount it depends on, and its colour shows at a glance
  whether the receipt can be issued yet.
- Card and cash are one tap on the keypad; the five rare types and the two whole-receipt ones
  are two taps, behind OSTALO.
- The phone layout (Telefon · Prodaja) still uses the older flow (select a method, then
  UPLATI). It must be brought in line before it is built.
- Open: whether "Vrati se u prodaju" should keep card payments already approved by the POS
  terminal instead of dropping them.

## Alternatives considered

- **Select the method, type the amount, press UPLATI** (the first concept): one more tap, and
  a selected-method state that cashiers forget to change.
- **All seven methods as equal buttons**: the two common ones get smaller and further away, and
  Mali (1024×768) does not fit.
- **A separate payment screen**: loses the receipt lines and the keypad context; the mode
  switch on the same screen keeps both.
- **Every payment type as a button on the left** (2026-12-07 to 2026-12-08): one tap for each
  type, but the buttons were far from the keypad the amount is typed on, and they filled the
  left side; replaced by the payment keys on the keypad and OSTALO.

## Amendment 2026-12-27: Napomena

- **One optional row `NAPOMENA`** in the buyer window, below the optional field (user, audit
  D-26). Free text, one line, up to 50 characters. It does not need a buyer.
- **What it is for:** the number of another document the buyer gets with the receipt (a
  delivery note, an invoice), Pravilnik čl. 11 st. 2-3. The till does not say so on the screen
  or on the paper: the row is a plain note.
- **Printing:** below `КРАЈ ФИСКАЛНОГ РАЧУНА`, in the smaller font, the text as typed with no
  label. It is not sent to the PFR. It is kept with the receipt, so a copy prints it too.
- **Where:** Račun and Refundacija. Avans and Predračun do not get the row: `Podaci avansa`
  and `Podaci predračuna` already have their own note (up to 500 characters, ADR-0029,
  ADR-0032), and it serves for this too (user, 2026-12-27).
- **Why a note and not `Broj dokumenta`:** no source gives the other document a place or a
  label on the receipt, `Реф. број` takes only a PFR number and the optional field has no code
  for it (`fiscalization-serbia/answers/other-document-reference.md`,
  `receipt-print-layout.md`, `buyer-cost-center-codes-10-11-40.md`). Extra text is allowed
  (Pravilnik čl. 12; guide v1.17 7.4.2 part 16).
- **Still open:** text below the end line is not part of the fiscal receipt, so whether it
  meets čl. 11 st. 3 is PURS question 50.

## Amendment 2026-12-27: after issuing

- **A plain sale ends with the short message** `Račun izdat`, as today, and the new sale
  starts at once (user, audit D-27). The message also shows the change when there is any.
- **The screen `Račun izdat` comes only when the cashier has something to read or do:**
  1. the receipt goes to the buyer electronically (the QR for the buyer, `Elektronski račun
     poslat na …` or `Poslaće se kad kasa bude na mreži`);
  2. the PFR returned `messages` with something to read (shown here, not printed, audit
     N-C). Empty, `Success` and `Успешно` are a plain success and open nothing: the official
     sample of a signed receipt carries `"messages": "Success"`
     (`fiscalization-serbia/answers/pfr-response-messages-field.md`). What real PFRs return in
     Serbian is not documented; to be read on the test card;
  3. the printer did not print (ADR-0020).
- **On the screen:** the PFR number, the amount, the change, the QR exactly as the PFR gave
  it, and what applies of the three cases. One button closes it and starts the new sale.
- **Why not after every receipt:** it would add a tap to every plain sale.
- **Every document kind** gets the same window in the same three cases: Avans, Doplata,
  Račun po avansu and Refundacija too (user, 2026-12-27).
- **The electronic receipt can be switched on with no connection** (user, 2026-12-27): the
  mail waits in the outbox, and the window says `Poslaće se kad kasa bude na mreži`.
