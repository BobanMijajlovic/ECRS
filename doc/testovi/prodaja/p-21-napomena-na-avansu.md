# P-21 A note on the advance, written before it is issued

C. Receipt kind · [all sale tests](README.md)

On Naplata of an advance (`Avans` on), the **Avans** card under the payment buttons shows the
date, the buyer's document and the note (`bez napomene`, then its start). A tap on the card
opens **Podaci avansa**, where **Napomena na avansu** is a text field of two visible lines, at
most 500 characters, with no phrase chips and no `Obriši` (user's decision, 2026-12-07); the
table below is about that field. The text is printed below
`КРАЈ ФИСКАЛНОГ РАЧУНА` and is never sent to the PFR (ADR-0029, "Note on the advance").

| Step | Field | Counter |
|---|---|---|
| Naplata of an advance opens | empty, two lines high, hint `npr. Isporuka do 15.01.2027, boja hrast` | `0/500` |
| `Isporuka do 15.01.2027, montaža uključena` typed | the text, wrapped inside the two lines | `41/500` |
| Enter, then `boja hrast` | a new line; the field scrolls past two lines | `52/500` |
| 520 characters typed or pasted | the first 500 kept | `500/500` |
| all text deleted with the keyboard | empty | `0/500` |

- The block is shown only on Naplata of an advance: not on Prodaja, not on a Promet receipt.
- After `ŠTAMPAJ AVANS` the note is cleared with the rest of the receipt.
- An empty note prints nothing: no `Напомена:` line.

**What the ESIR core sends and prints:** the АП request is the same with or without a note
(no field of the request carries it). Below `КРАЈ`, the note is the last line of the
advance's details (ADR-0029 "What is printed below the end line"):

```
Аванс бр.: K1-1
Укупно артикли:             1.000,00
Уплаћено авансом:             300,00
Остаје за уплату:             700,00
-------------------------------------
Аванс за:
Назив            Цена  Кол.   Укупно
Sto          1.000,00     1 1.000,00
Напомена: Isporuka do 15.01.2027,
          Montaža uključena
```

- The note is stored with the advance; a copy (КП) of the АП prints it again.
- The test compares the print model and the decoded printer bytes with the expected lines
  ([../stampa.md](../stampa.md), step 3 and 4); the fiscal part stays the PFR journal unchanged.

The canvas mock checks the table and the first three bullets on `Main` and `M-Prodaja`
(boards `S16-Prodaja-Avans-Naplata`, `S11-Avans-Naplata`, `M-Avans-Naplata`). Not drawn: keeping the note for the next
payment of the same advance.

**Dokument kupca in Podaci avansa:** the card reads `+ Dodaj dokument` (green) under the
`KUPAC` chip, like the date under `UPLAĆENO` and the note under `NAPOMENA`. A tap on the
card opens the form `Podaci avansa` in the payment column, like the Kupac form (P-07): the
card, the payment buttons, the payments and ŠTAMPAJ AVANS are hidden; the title `PODACI AVANSA` as a chip on the border, `Uplaćeno dana` in the top line
beside **TRAŽI KLIJENTA** (no date message in the form),
the type buttons with `PIB` picked, the number empty and focused, the note at the bottom;
**POTVRDI** on (no document is fine). Keys `1` `2` `3` `4` `5` show `PIB ima 9 cifara.` and
**POTVRDI** is off; `108765434` turns it on and shows `Gradnja Plus d.o.o.`; after
**POTVRDI** the payment is back and the card reads `(10) PIB: 108765434`, below it small
`Gradnja Plus d.o.o. · domaće pravno lice`, and the KUPAC key opens with the same value.
The number cleared with **C**, **POTVRDI**: the card reads `+ Dodaj dokument`, no buyer on the
receipt. **NAZAD** leaves the document and the payments as they were. Board with the form
open: `S11-Prodaja-Avans-Podaci`.
