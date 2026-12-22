# R-02 The copy is correct under the rules

A. Kopija · [all Dokumenti tests](README.md)

The КП issued in [R-01](r-01-kopija-potvrda.md) is checked like every document: the general
rules A and the copy rules K of [propisi.md](../propisi.md), at the steps of
[stampa.md](../stampa.md).

| | Original ПП | Copy КП |
|---|---|---|
| Request | [p-01-zahtev.json](../prodaja/p-01-zahtev.json) | [r-02-zahtev.json](r-02-zahtev.json) |
| Response | [p-01-odgovor.json](../prodaja/p-01-odgovor.json) | [r-02-odgovor.json](r-02-odgovor.json) |
| Print | [p-01-stampa.txt](../prodaja/p-01-stampa.txt) | [r-02-stampa.txt](r-02-stampa.txt) |

## What the test checks

| Step | Check | Rule |
|---|---|---|
| 1 request | `invoiceType` 2 (Copy), `transactionType` 0 (Sale) | K1 |
| 1 request | `referentDocumentNumber` = `Y9ANWU3Y-Y9ANWU3Y-50`, `referentDocumentDT` = `2026-12-07T10:20:01.000+01:00`, both from the original's response | K2 |
| 1 request | items, payments and buyer ID equal the original's request; no buyer ID because the original had none | K3 |
| 1 request | `invoiceNumber` `123/1.0`; `cashier` = the cashier logged in now, not the original's | A3, A4 |
| 2 response | a new PFR number `…-51`, not `…-50`; counter `1/51КП` | K5 |
| 2 → 3 | the fiscal part is the response's journal, character by character | A12 |
| 3 print | first and last line `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, and once more below the totals | K4 |
| 3 print | `КОПИЈА - ПРОДАЈА`, `Реф. број: Y9ANWU3Y-Y9ANWU3Y-50`, `Реф. време: 07.12.2026 10:20:01` | K1, K2 |
| 3 print | no `Потпис купца` line (only a КР after a cash refund has it) | C3 |
| 4 bytes | every `ОВО НИЈЕ ФИСКАЛНИ РАЧУН` line switches to double size (`GS ! 0x11`), or in the PNG it is at least twice as tall as the other text | K4 |
| 5 QR | decodes to the КП's `verificationUrl`, not the original's | A10 |
| store | the КП is in the ESIR journal and in Dokumenti → Kopije | A14 |

## Never a reprint

- The test issues the copy with the original's stored journal at hand and checks that the
  print is not that journal: the КП's print carries `…-51` and `КОПИЈА - ПРОДАЈА`, never
  `…-50` as `ПФР број рачуна` or `ПРОМЕТ - ПРОДАЈА` (K6).
