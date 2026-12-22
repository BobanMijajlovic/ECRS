# Testovi: Refundacija računa (refunds on Prodaja)

Scenarios of the refund on Prodaja (ADR-0025 "Refundacija računa on Prodaja", ADR-0030,
ADR-0036). Each one says what the cashier taps, what the screen shows and what the ESIR core
sends. Design: canvas "ECRS · Mali 1024×768 (15″)", page Prodaja: `S9-Prodaja-NadjiRacun`,
`S9-Prodaja-NadjiRacunPregled`, `S9-Prodaja-Refundacija`, `S9-Prodaja-RefundacijaIsplata`,
`S9-Prodaja-RefundacijaIsplataKupac`, `S9-Prodaja-RefundacijaIzuzetak`.

The receipt used: the ПП `…-30` of [slucaj-1](slucaj-1/README.md), 01.12.2026 11:00:05,
cashier Marko, no buyer ID, paid Kartica 40.000,00 + Gotovina 17.993,00:

| Line | Article | Price | Qty | Unit | Label | Total |
|---|---|---|---|---|---|---|
| 1 | Stolica Oslo | 4.999,00 | 6 | kom | Ђ | 29.994,00 |
| 2 | Sto Oslo | 24.999,00 | 1 | kom | Ђ | 24.999,00 |
| 3 | Štof Lana /m | 1.200,00 | 2,5 | m | Ђ | 3.000,00 |

Every ПР and КР a test issues is checked by [propisi.md](../propisi.md): rules A, F (ПР) and
K, C (КР).

**Each case runs twice, automatically** (README "Testovi"; user, 2026-12-14):

- **Core and database:** the ESIR core against `suf-sim` and our L-PFR. The test sends the
  commands of each step and checks every request field by field against the stored
  `*-zahtev.json`, the print against `*-stampa.txt`, and after every step the core's state
  in the database against the case's "The core's state" table: per original line sold /
  back / left, per payment type what may still go back, the links ПП ↔ ПР ↔ КР, and the
  advance chain's rows (equal before and after a refund).
- **UI:** the till app driven through the same steps (taps, typed keys, scanned QR), with the
  core behind it; the test checks what the screen shows at each step (the RF tests' tables)
  and that the core received exactly the commands of the core run.

| Part | Test | What it checks |
|---|---|---|
| A. The receipt | [RF-01](rf-01-nadji-racun.md) | Nađi račun: search, QR, the list, PREGLED, a receipt refunded in full, the way in from Dokumenti |
| B. The lines | [RF-02](rf-02-stavke-i-kolicina.md) | Only what is refunded: × removes a line, the last line stays, the quantity down to a part (decimals too), never above what is left, no adding, OČISTI |
| C. The payout | [RF-03](rf-03-isplata.md) | ISPLATI in red; the payout filled in, cash first; any split of the original's types up to what is left in each; no change; another type only with the manager's PIN |
|  | [RF-04](rf-04-kupac.md) | The buyer's document on every refund: prefilled from the original, changed by a tap, asked before IZDAJ REFUNDACIJU |
| D. Again later | [RF-05](rf-05-vise-refundacija.md) | Several refunds of one receipt: what is left per line and per type, the links, `Ceo račun je vraćen`, the core's checks |
| E. Poništavanje | [RF-06](rf-06-ponistavanje.md) | A wrong ПП or a clean АП cancelled with our own PIB: the picker and what is disabled, one screen, no result dialog, OBAVEŠTENJE KUPCU in Dokumenti, the warning for a receipt from an advance or predračun, backwards on АП |
| Case | [slucaj-1](slucaj-1/README.md) | ПП + ПР1 (2 chairs, cash, КР) + ПР2 (1 chair + 1 m, card) + ПР3 (the rest, cash + card, КР): exact requests, responses, prints |
|  | [slucaj-2](slucaj-2/README.md) | A ПП after an advance refunded whole: full price back, the ПП's rest in its types, the advance's part in any type (variant: wire); the chain untouched |
|  | [slucaj-3](slucaj-3/README.md) | Partial delivery: 1 chair back from ПП1 while the advance still waits for the table, the table delivered unchanged, then the table refunded (cash + wire) |

Not covered yet: exchange (refund then a normal sale), a receipt not in this till's journal (not in
this version, PLANNING 36), refunds of an advance itself before delivery (АР, [../avansi/](../avansi/README.md)).
