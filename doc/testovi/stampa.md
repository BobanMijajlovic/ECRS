# Testing a receipt without seeing the paper

A test can't look at the paper, but everything the paper shows passes through steps the test
can capture. The test checks each step against the one before it, so a mistake shows up in
the step where it happens. It applies to every receipt; the advance cases
([avansi/](avansi/README.md)) are the first users. Which rules each receipt must meet, and at which step: [propisi.md](propisi.md).

```
1 request ──► PFR ──► 2 response + journal ──► 3 print model ──► 4 bytes to the printer ──► paper
                                                                     │
                                                    5 QR from the bytes ──► SUF verification page
```

| # | What the test captures | Compared with | Catches |
|---|---|---|---|
| 1 | The request to the PFR (JSON) | `*-zahtev.json`, field by field | wrong type, reference, amounts, `dateAndTimeOfIssue` |
| 2 | The PFR response, its `journal` (the fiscal part as text, written by the PFR) and `verificationUrl` | `*-odgovor.json`; the fiscal part of `*-stampa.txt`; the lines the request must produce, e.g. `ЕСИР време: 03.12.2026 10:15:00` | a field the PFR did not take or wrote differently |
| 3 | The print model the ESIR core builds: lines, bold, alignment, the QR payload, the cut | `*-stampa.txt` | anything we add or change |
| 4 | The bytes sent to the printer, through a test transport that writes them to a file instead of a printer (ADR-0008 `PrinterTransport`) | step 3 | the encoding, Serbian letters, the code page, a missing cut |
| 5 | The QR code read back from the bytes | `verificationUrl` from step 2; on the sandbox, the SUF verification page it opens | a QR that does not lead to this receipt |

## The rules each step checks

- **Step 2 to 3:** the fiscal part, from `ФИСКАЛНИ РАЧУН` to `КРАЈ ФИСКАЛНОГ РАЧУНА`, is the PFR's
  `journal` without a single change (guide §7.4.2: never edited). The test compares it
  character by character.
- **Step 3:** the part below `КРАЈ` is ours. The test compares it line by line with
  `*-stampa.txt` (for example `Уплаћено дана`, `Плаћено авансом`, the chain number).
- **Step 4, text mode:** the test decodes the ESC/POS bytes back to text with the printer
  profile's code page and gets step 3 again. The QR command (`GS ( k`) carries
  `verificationUrl` exactly.
- **Step 4, image mode** (the default without a profile, ADR-0008): the test turns the image
  bytes into a PNG, reads the QR from it, and compares the PNG with a stored one. If the PNG
  changed, the test fails and saves both images and their difference, for a person to look at
  once and accept or reject. That person sees the receipt as the printer would print it,
  without paper.
- **Step 5 on the sandbox:** the test opens `verificationUrl` and reads what SUF shows: ПФР
  време, the number, the amount and, for an АП with an earlier payment, ЕСИР време. This is
  the only check made by PURS, not by us.

## Where it runs

| Where | Steps | When |
|---|---|---|
| Every build, with the PFR simulator (ADR-0017) | 1–4, QR read back | every change |
| Sandbox (test card and account) | 1–5 | nightly and before a release |
| Lab, one real printer of each model | the paper itself, the lab test print (ADR-0008) | a new printer model, a font or layout change |

- The paper is looked at only in the lab, once per printer model, not once per receipt: the
  steps above prove that every receipt reaches the printer as the stored one.
- The same PNG from step 4 can be shown on the Dokumenti screen as the receipt preview, so the
  cashier sees what was printed (my proposal).

## Every receipt of every test is printed

- Every receipt a scenario issues goes through steps 1–4, and through 5 on the sandbox. There
  is no receipt the test issues without checking its print.
- **A receipt with `*-stampa.txt`:** the print model and the decoded bytes must equal it. Its
  fiscal part is, character by character, what the stored request and response give, and
  the part below `КРАЈ` is ours.
- **A receipt the buyer does not get** (closing АР, R5 in [propisi.md](propisi.md)): the test
  checks that no print job reached the test transport, and that the receipt is still stored
  electronically.
- Coverage of the advance cases: 40 receipts, 30 with a stored print and 10 closing АР with
  none (the table at the end of [propisi.md](propisi.md)).
- A new scenario is not complete without a `*-stampa.txt` for every receipt the buyer gets.

## Example: the АП with an earlier payment date (case 8, H-01b)

1. The request has `dateAndTimeOfIssue` `2026-12-31T10:15:00`.
2. The `journal` has `ЕСИР време: 31.12.2026 10:15:00` and `ПФР време: 04.01.2027 10:15:03`.
3. The print model has the journal unchanged, then `Уплаћено дана: 31.12.2026` as the first
   advert line.
4. The bytes decode to step 3. The QR decodes to the response's `verificationUrl`.
5. On the sandbox, the SUF page for that URL shows ПФР време 04.01.2027 and, if SUF shows it,
   ЕСИР време 31.12.2026 (to be written down: case 8, "What SUF sees").
