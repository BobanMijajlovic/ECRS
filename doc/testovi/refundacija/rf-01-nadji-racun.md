# RF-01 Nađi račun: finding the receipt

A. The receipt · [all refund tests](README.md)

Picking **Refundacija računa** in Vrsta računa opens **Nađi račun**, the same kind of dialog
as the avans and predračun pickers (ADR-0025 "Finding the receipt: one picker on Prodaja").
Design: `S9-Prodaja-NadjiRacun`, `S9-Prodaja-NadjiRacunPregled`.

Start: Prodaja, empty receipt, the refund permission on (ADR-0020).

## Opening and the list

| Step | Result |
|---|---|
| Vrsta računa → **Refundacija računa** | the dialog `Nađi račun`, title chip in Račun azure `#075985`; one search field; below it the latest ПП of this till, newest first |
| a row | number in azure, the date bigger, `Kupac` on its own line when there is one, the first two payments top right (amounts bold; more than two end in `…`), `Ukupno` bottom right; no `Izdat` |
| a row with an earlier refund | `Vraćeno 9.998,00`; a row never refunded shows no `Vraćeno` (never `Vraćeno 0,00`) |
| footer | **NAZAD** (red), on the left; per row **PREGLED** and **IZABERI** (azure) |
| **NAZAD** or **Esc** | the dialog closes; Vrsta računa stays `Račun` (Promet prodaja); nothing else changes |

## Search

| Typed | Found |
|---|---|
| `30` | `…-30` (the counter of the PFR number) |
| `Y9ANWU3Y-Y9ANWU3Y-30` | `…-30` |
| a buyer's name or PIB | every ПП with that buyer, all dates |
| a number that does not exist | `Nema računa`; nothing to pick |

The search covers all dates in this till's journal, not only the latest shown.

## QR

| Step | Result |
|---|---|
| scan the QR of `…-30` while the dialog is open | `…-30` is picked at once, as IZABERI |
| scan the QR of a ПР of `…-30` (e.g. `…-41`) | the original `…-30` is picked (ADR-0025 "Several refunds") |
| scan a receipt of another till | not found, nothing picked (PLANNING 36); the message is not designed yet |

## PREGLED

| Step | Result |
|---|---|
| **PREGLED** on `…-30` | the receipt in a dialog (ADR-0031 "Detail panels"), azure; `Ukupno` 18 px as the other rows; **IZABERI** and **NAZAD** |
| **NAZAD** in PREGLED | back to the list, the search kept |
| **IZABERI** in PREGLED | as IZABERI in the list |

## IZABERI

| Step | Result |
|---|---|
| **IZABERI** on `…-30` | Prodaja in refund opens on **Isplata**, filled in for everything still refundable (RF-03); `◂ STAVKE` goes to the items: the source line `Račun Y9ANWU3Y-Y9ANWU3Y-30` in azure, the three lines loaded (RF-02); Vrsta računa trigger and the total card red; NAPLATI reads **ISPLATI**, red |
| `…-30` refunded in full (after ПР3 of slucaj-1) | the row stays in the list, disabled, with `Ceo račun je vraćen`; IZABERI off |

## From Dokumenti

| Step | Result |
|---|---|
| Dokumenti → `…-30` → refund | Prodaja opens the same way as after IZABERI, on Isplata, with **no NAZAD** to Dokumenti (as → RAČUN, ADR-0032) |
| `…-30` refunded in full | the refund action in Dokumenti is off, the reason `Ceo račun je vraćen` |

Nothing is sent to the PFR in this test.
