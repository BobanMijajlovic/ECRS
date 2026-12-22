# Naplata of an advance: one "Avans" card (design)

Approved by the user, 2026-12-07. Small change.

## Intent

On Naplata of an advance the cashier enters what belongs to the advance itself: the day the
money was received, the buyer's document and a note. Today the date and the note are two
cards and the document is hidden behind the KUPAC key. The buyer's document matters more on
an advance than on a receipt: it is locked for the whole chain (ADR-0029, Buyer ID).

## The card (user's decision)

- One card, **Avans**, white with a grey border and dark labels, shown only on Naplata of an
  advance. Ordinary Naplata does not change.
- The card **only shows** the values, in one row, on every size: the date, `Dokument kupca`
  (plain text, like the date and the note) and the start of the note.
- **A tap on the card opens one dialog, `Podaci avansa`,** with all three fields: the date
  (calendar; phone: the system date picker), document type and number, the note; **Gotovo**
  and ✕. One place to change them, and the card saves space (user's follow-up, the same day;
  it replaced a full card on 16″ and three separate windows on the smaller screens).
- Naplata does not show the Račun/Avans switch: the kind is fixed there.

## Rules (unchanged, gathered here)

- The date: default today, the existing checks.
- The document: optional; the same types and checks as the KUPAC dialog (PIB 9 digits, JMBG
  preduzetnika 13, a new type clears the number). It is the **same buyer** as the KUPAC key:
  one value on the receipt. An invalid number keeps **Gotovo** off until it is fixed or set
  back to `bez dokumenta`.
- The note: at most 500 characters, not sent to the PFR.

## Approaches

1. **One card, full on 16″, compact on the rest** (picked): every field visible on the big
   screen; on small screens nothing pushes the payment buttons away.
2. A separate Naplata form for advances (my first proposal): more change than the user asked.
3. Only a document field added next to the date and the note: does not fit on 11″ and 9″.

## Where it lands

- Canvas `Main` (16″, 11″, 9″) and `M-Prodaja` (phone).
- ADR-0029: the card and the document field.
- Test P-21 (the note) and a line on the document.

## Left to the builder

- Wording of the placeholders; the note dialog's layout, following the KUPAC dialog.
