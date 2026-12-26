# ADR-0026: Guarded input, plain messages, keypad on the right

- Status: Accepted 2026-12-24
- Date: 2026-12-04
- Builds on: ADR-0003 (numbers only through our keypad), ADR-0013 (search and barcodes),
  ADR-0015 (L-PFR, PIN), ADR-0024 (reports), ADR-0025 (refunds)

## Context

What cashiers and shop owners complain about in the registers they use today:

1. A period report's start date can go back to 1941, instead of starting from the first
   receipt.
2. A copy of a receipt can be turned into a refund before it is printed, and fiscalized that
   way.
3. A barcode field accepts letters.
4. Esc closes everything, including the receipt being made.
5. The PFR card's PIN must be typed every morning.
6. Product search finds only an exact name.
7. The on-screen keypad is on the left, although most cashiers use their right hand.
8. Errors show internal names ("PLU Name error", "No printer found") instead of saying what is
   wrong and what to do.

The common cause: the program accepts anything and complains afterwards, in the programmer's
words.

## Decision

**Prevent wrong input instead of reporting it.** A field accepts only what is valid there, and
an action that can't be done is disabled, not refused after the tap.

1. **Dates are limited to real data.** Every date or period picker:
   - can't start before the first receipt in the journal, or, in a report for one article,
     before the first receipt with that article;
   - can't end after today;
   - defaults to today (ADR-0024).
2. **A receipt's type is never edited.**
   - `receipt.copy { receiptId }` takes only the original's id. The copy's type follows from
     the original (КП for a sale, КР for a refund), and nothing on it can be changed.
   - A refund is issued only through Refundacija računa on Prodaja (ADR-0025), with the original as the reference.
   - These rules are in the ESIR core, not only in the UI.
3. **Each field accepts only its format**, checked while typing:
   - a barcode accepts digits only (EAN-8/13, UPC-A, ADR-0013);
   - a PIB accepts 9 digits and a JMBG 13, with the check digit;
   - quantities, prices and amounts come only from our keypad (ADR-0003);
   - a field that can't be valid yet keeps the confirm button disabled.
4. **Esc never throws work away.**
   - It closes only the topmost dialog, or clears the number being typed.
   - It never cancels the receipt in progress, never leaves the sale screen, and never closes
     the app.
   - Closing the window while a receipt is open asks first, and the receipt is kept as a held
     receipt.
5. **The card PIN is entered once per start, not every morning.**
   - PURS doesn't allow storing the PIN anywhere but RAM (18 П4; ADR-0015), so a "remember the
     PIN" option is not possible.
   - Our L-PFR runs as a background service and keeps the PIN in RAM while it runs. The PIN
     is asked again only after a restart of the PC or the service, or when the card is
     taken out.
   - Closing our UI or logging out a cashier doesn't ask for the PIN again.
   - With the V-PFR and a `.pfx` file, no card PIN is used. With a card as its certificate,
     the same PIN rule holds (ADR-0037, 2026-12-15).
6. **One search field finds a product by anything.**
   - Search by name, any part of the name in any word order, barcode, or PLU / code.
   - Case doesn't matter, and neither do Serbian letters: `cokol` finds "Čokolada", and Latin
     finds Cyrillic and back.
   - Exact barcode and code matches come first (ADR-0013), then name matches. SQLite FTS5 with
     the trigram tokenizer, on a name field normalized to plain Latin.
7. **The keypad is on the right**, on every desktop and tablet screen, where the right hand
   is. The receipt and the lists stay on the left.
8. **Every error says, in Serbian, what is wrong and what to do.**
   - Each error code (`esir-api`) has a message for the cashier, e.g. "Niste uneli naziv
     artikla" instead of `PLU_NAME_ERROR`, and "Štampač nije pronađen. Proverite da li je
     uključen i povezan" with a **Pokušaj ponovo** button instead of "No printer found".
   - The code and the technical details go to the log and a "Detalji" link, never into the
     main text.
   - A message names the field it is about, and the field is highlighted.
9. **The system keyboard fits the field and never hides it** (user's decision, 2026-12-08).
   Text fields such as the buyer's document number, Klijent search and the article name are
   typed on the system on-screen keyboard. Android tills have no physical keyboard, and on
   10,1″ 1280×800 the keyboard covers about 40–45% of the height.
   - The keyboard follows the field's format (rule 3): digits-only fields (PIB, JMBG, MB,
     account number, barcode) open the numeric keyboard, and the others open the full one.
     When the format depends on another choice, the keyboard changes with it.
   - Where our keypad is on the screen and the field is digits only, the keypad types it and
     the system keyboard stays closed (`inputmode="none"`); a button **ABC** beside the field
     opens it when needed. Example: `Kupac na računu` in Naplata (ADR-0021), where only Strani
     pasoš and Lična karta EU open the full keyboard by themselves.
   - A dialog with a field moves above the keyboard while it is open, so the field and the
     confirm button stay visible. On Android this is `adjustResize` / `imePadding()`, and in
     the desktop app the dialog goes to the top of the screen.
   - On Windows tills without a physical keyboard the touch keyboard must open by itself:
     the installer turns on "Show the touch keyboard when there's no keyboard attached"
     (Windows 11), or tablet mode.
   - A barcode scanner (keyboard wedge) types into the focused field. Whether it opens or
     closes the Android system keyboard is checked on each reference device.
10. **No receipt without the PFR** (user, 2026-12-14; guide Part 9 П1: no receipt of any kind
    without PFR data). Applies to every issuing button: NAPLATI, IZDAJ REFUNDACIJU, the advance
    and the proforma.
    - **The PFR is known to be down** (L-PFR not connected, card out, V-PFR unreachable): the
      button is disabled, and a red line under it says `L-PFR nije povezan. Račun ne može da
      se izda.` (the same text as the system-status icon). The receipt stays as it is.
    - **Signing fails after the tap** (PFR error or timeout): the wait screen (PC-Obrada)
      closes and a red dialog says `Račun nije izdat` (for a refund `Refundacija nije izdata`)
      with the reason in plain Serbian, the code only behind `Detalji` (rule 8). Nothing is
      printed and nothing goes to the journal; the receipt stays open with all its data, to
      be issued again with one tap. Buttons `POKUŠAJ PONOVO` and `ZATVORI`.

## Consequences

- Fewer wrong receipts and fewer calls to support, because most mistakes can't be made.
- Every field needs its rule written down once, in the ESIR core, and both UIs use it.
- Each new error code needs a Serbian message before release; a check in CI can find codes
  without one.
- Every text field declares its keyboard type, and every dialog with a field is checked
  with the system keyboard open, on 10,1″ 1280×800 above all.
- A left-handed cashier gets the same layout. A mirrored layout can be added later as a
  setting if shops ask for it.

## Alternatives considered

- **Check only on save:** simpler, but it is what cashiers complain about now. The mistake is
  found late, and the message is often technical.
- **Store the PIN encrypted on disk:** not allowed by PURS (18 П4).
- **Keypad on the left, or chosen per register:** right-hand use is the common case. A setting
  adds a layout to design and test on every screen size, so it waits until a shop asks.
