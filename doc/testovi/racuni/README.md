# Testovi: Dokumenti (finding a receipt, Kopija)

UI scenarios of the Dokumenti screen (ADR-0033) and what it issues: copies (КП, КР). Refunds
moved to Prodaja (2026-12-14): [../refundacija/](../refundacija/README.md). Each one says what the cashier taps, what the screen shows and
what the ESIR core sends. Design: canvas "ECRS · Mali 1024×768 (15″)", page Dokumenti.

The receipt used: the ПП of [P-01](../prodaja/p-01-brza-gotovina.md), `…-50`, 07.12.2026
10:20:01, 1.250,00 cash, cashier Marko.

| Part | Test | What it checks |
|---|---|---|
| A. Kopija | [R-01](r-01-kopija-potvrda.md) | KOPIJA asks first: OTKAŽI, Esc and a tap outside issue nothing; ŠTAMPAJ KOPIJU issues exactly one |
|  | [R-02](r-02-kopija-po-pravilima.md) | The КП is correct under the rules: request, journal, print, QR |
