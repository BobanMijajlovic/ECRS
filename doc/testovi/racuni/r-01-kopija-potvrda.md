# R-01 KOPIJA asks first

A. Kopija · [all Dokumenti tests](README.md)

Every copy is a new document signed by the PFR (КП, a new PFR number), so a mis-tap would
cost a real document. KOPIJA therefore opens a dialog, and only **ŠTAMPAJ KOPIJU** issues
the copy (ADR-0033 "Kopija asks first").

- Rules of the copy itself: [R-02](r-02-kopija-po-pravilima.md).
- Design: `S9-Racuni-Promet` and the Kopija dialog board, page Dokumenti.

Start: Dokumenti → tab **Promet** → ПП `…-50` selected.

## The dialog

| Step | Result |
|---|---|
| **KOPIJA** | dialog `Štampati kopiju?`; the receipt: `ПП` · `Promet prodaja` · `Y9ANWU3Y-Y9ANWU3Y-50` · `07.12.2026 10:20` · `1.250,00`; text `Kopija nije fiskalni račun. Izdaje se nova kopija (КП) i štampa.`; buttons `OTKAŽI` and `ŠTAMPAJ KOPIJU` |
| what the core sent so far | nothing: no request row, no print job |

## Cancel issues nothing

| Step | Result |
|---|---|
| **OTKAŽI** | the dialog closes; Promet with `…-50` still selected |
| **KOPIJA**, then **Esc** | the same: closed, nothing else changes (Esc closes only the dialog, rule 9) |
| **KOPIJA**, then a tap outside the dialog | the same |
| after all three | no request to the PFR, no print job, the tab Kopije has no new row, `Veze` of `…-50` unchanged |

## Confirm issues exactly one

| Step | Result |
|---|---|
| **KOPIJA** → **ŠTAMPAJ KOPIJU** | the dialog closes; the panel shows `Kopija КП Y9ANWU3Y-Y9ANWU3Y-51 odštampana`; `…-50` stays selected |
| **What the ESIR core sends** | one request, `invoiceType` Copy, `transactionType` Sale, referencing `…-50` ([r-02-zahtev.json](r-02-zahtev.json)) |
| the print | one print job, equal to [r-02-stampa.txt](r-02-stampa.txt) |
| `Veze` of `…-50` | a link `КП …-51`; it selects the КП and puts its number in the search |
| tab **Kopije** | a new first row `КП`, `…-51`, amount in grey (a copy moves no money) |
| reports | unchanged: a copy is not counted in Izveštaji or the presek (ADR-0024) |

## Double tap and a second copy

| Step | Result |
|---|---|
| **ŠTAMPAJ KOPIJU** tapped twice quickly | still one request and one print job: the button is disabled from the first tap until the dialog closes |
| **KOPIJA** → **ŠTAMPAJ KOPIJU** again | asks again, then a second КП `…-52`, also referencing `…-50`. There is no limit on the number of copies; each is confirmed |

## PFR does not answer

| Step | Result |
|---|---|
| PFR down, **KOPIJA** → **ŠTAMPAJ KOPIJU** | message `Kopija nije izdata: PFR ne odgovara. Pokušajte ponovo.`; no print job; no row in Kopije (propisi A13) |
| the request row | handled as any document by [slanje.md](../slanje.md): checked by `RequestId` before a retry, never signed twice |
| the stored journal of `…-50` | never printed as a copy instead (R-02, K6) |
