# RF-03 The payout: ISPLATI

C. The payout · [all refund tests](README.md)

The money goes back only the way it came, cash first, never more per type than is left in it,
and never with change (ADR-0025 "The payout", "The payout is filled in already"; ADR-0030).
Design: `S9-Prodaja-RefundacijaIsplata`, `S9-Prodaja-RefundacijaIzuzetak`.

Start: `…-30` picked; on the original Kartica 40.000,00 + Gotovina 17.993,00. Isplata is the
first screen after IZABERI, filled in for everything still refundable; after `◂ STAVKE` and a
change of the lines, ISPLATI fills it in again for what is on the screen.

## Filled in on opening

| Refund on screen | ISPLATI opens with | End card |
|---|---|---|
| 2 chairs, 9.998,00 | `Gotovina 9.998,00` | nothing left to pay out: no `Preostalo za isplatu` |
| the whole receipt, 57.993,00 | `Gotovina 17.993,00` + `Platna kartica 40.000,00` | – |
| 1 chair, after cash 17.993,00 went back earlier | `Platna kartica 4.999,00` | – |

- The header reads `Isplata`, the section `Isplate`, the sum `Ukupno isplaćeno:`; never
  `Kusur`, never `uplaćeno`.
- The note names each type with what may go back now, never more than this refund: for 2
  chairs `Gotovina do 9.998,00`, not `do 17.993,00`.
- With everything filled in, the cashier only taps **IZDAJ REFUNDACIJU** (after the buyer's
  document, RF-04).

## Changing the split

Refund 2 chairs, 9.998,00.

| Step | Result |
|---|---|
| **×** on the cash row | `Preostalo za isplatu: 9.998,00` (no `RSD`); IZDAJ REFUNDACIJU off |
| **KARTICA** | `Platna kartica 9.998,00` |
| **×**, then **5000** **GOTOVINA**, then **KARTICA** | `Gotovina 5.000,00` + `Platna kartica 4.998,00` |
| **×** both, **20000** **GOTOVINA** | `Gotovina 9.998,00`: taken only up to this refund, silently, no change |
| **×**, **9000** **GOTOVINA** on a refund of 41.796,00 after ПР1 (7.995,00 left in cash) | `Gotovina 7.995,00`: up to what is left in cash, silently |
| all paid out, any payment key | `Sve je već isplaćeno` |
| **Ostali načini isplate** | only the types of the original (here Platna kartica); `Isplati sve ostalo` pays the rest in them |

## Another type: the exception

| Step | Result |
|---|---|
| a type the original was not paid with | not offered; only **Drugi način isplate…** (dark yellow) |
| **Drugi način isplate…** | the warning, then the reason: `Kupac nema karticu`, `Kartica ugašena`, `Terminal odbija povraćaj`, `Drugo` (with a note) |
| a reason → the manager's PIN (6 digits) | the exception is on; Gotovina may now take the card's part; the reason goes to the audit log |
| **NAZAD** at any step | nothing changes, no exception |

## Issued

| Step | Result |
|---|---|
| **IZDAJ REFUNDACIJU** with all paid out and a document | the ПР is issued; the wait screen; the drawer opens for a cash part; the result dialog (below), the КР by ŠTAMPAJ ZA POTPIS |
| a card part | the cashier refunds it on the card terminal (we do not drive it); the result dialog names the amount, `vrati na terminalu`; no КР when nothing went back in cash |
| the request | `payment` = the rows, each type ≤ what is left in it; the core refuses more (`REFUND_PAYMENT_TYPE_NOT_PAID`) |
| tapped twice quickly | one ПР only (as [slanje.md](../slanje.md)) |
| PFR down | nothing printed, no record as issued; the screen stays as it was (propisi A13) |

## After issuing: the result dialog

ADR-0025 "After IZDAJ REFUNDACIJU: the result dialog". Design: `S9-Prodaja-RefundacijaIzdata`,
`S9-Prodaja-RefundacijaIzdataGreska`.

| Step | Result |
|---|---|
| ПР3 of slucaj-1 issued | dialog `Refundacija izdata`, the ПР chip, `Y9ANWU3Y-Y9ANWU3Y-66`, `−41.796,00 RSD`; `Gotovina 7.995,00 · iz fioke`; `Platna kartica 33.801,00 · vrati na terminalu`; **no КР yet**; ŠTAMPAJ ZA POTPIS and IZAĐI, both on |
| **ŠTAMPAJ ZA POTPIS** (first) | the wait screen, КР3 `…-67` referencing ПР3; printed → the dialog closes, empty Prodaja |
| Prenos na račun in the payout | the row reads `uplati na račun kupca`; no bank account is asked anywhere |
| ПР2 (card only) issued | only the card row; no КР, no print button; IZAĐI alone |
| **IZAĐI** right away, no КР printed | allowed: empty Prodaja (the shop may use its own form for the signature) |
| **ŠTAMPAJ ZA POTPIS**, the printer fails | the dialog stays, `KR nije odštampana: proveri štampač`; IZAĐI on |
| a tap outside, **Esc** | nothing; the dialog stays |
| **IZAĐI** | empty Prodaja, Vrsta računa `Račun` |
| power lost after the ПР, before the КР | on the next start the dialog opens again for ПР3 with ŠTAMPAJ ZA POTPIS; the ПР is not issued twice ([slanje.md](../slanje.md)) |
| Dokumenti → ПР3 → **ŠTAMPAJ ZA POTPIS** → confirm | one more КР `…-68` (K5, K6: a new document, never a reprint); OTKAŽI issues nothing (as [R-01](../racuni/r-01-kopija-potvrda.md)) |
