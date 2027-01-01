# ADR-0039: Podešavanja → Račun and Prvi start

- Status: Accepted 2026-12-27 (the decisions are the user's, of 2026-12-21 to 2026-12-26; they
  stood only in the audits until now)
- Date: 2026-12-27
- Builds on: ADR-0018 (licence, the first steps), ADR-0020 (five parts, the screens),
  ADR-0021 (payment screen, electronic receipt), ADR-0030 (money goes back the way it came),
  ADR-0038 (training mode)
- Sources: audits `2026-12-22-napredni-lpfr-audit.md` (A1, A2, A4), `2026-12-24-napredni-provera.md`
  §8; `fiscalization-serbia/answers/payment-restriction-cash-only-regime.md`

## Context

- Three decisions had no ADR: the mode with restricted payment types, the firm's text below
  the receipt, and Prvi start as one flow. Their screens are on the canvas
  (`S9-Podesavanja-RacunTab`, `S9-Podesavanja-Racun-NacinPlacanja-Potvrda`,
  `S9-Naplata-Ogranicenje`, `S9-PFR-Prvi`, `S9-Podesavanja-PrviStart`).
- The rules ask for the restricted mode as a function of the ESIR (questionnaire 10 П7,
  Pravilnik čl. 6 st. 2) and for the advert field below the end line on class Napredni
  (16 П14). They do not say who may change the mode or when.

## Decision

### Podešavanja → Račun

There is **no tab Kasa**. Everything below is on the tab Račun, manager only.

- **`Ograničeni načini plaćanja`**, a switch, with the line `Obavezno za ugostiteljstvo i
  pekare. Kartica, ček i instant se unose kao gotovina.`
  - It can be changed only with an empty receipt, after a confirmation, and the change goes
    into the change log (who, when). It is not a step of Prvi start.
  - With it on, every place that takes or returns money (Naplata, an advance payment, a
    refund, a cancellation) looks the same as before. The key reads `KARTICA · kao gotovina`
    and enters cash; `OSTALO` offers Prenos, Vaučer, Drugo and Bez naknade. `GOTOVINA` is
    always next to `C`, `KARTICA` above it, next to `OSTALO`.
  - `Povraćaj drugim načinom` is disabled while it is on.
  - A document paid by card, cheque or instant before the mode was switched on: the till asks
    `Povraćaj samo kao gotovina` (`ODUSTANI` / `NASTAVI`), the amount goes back as cash, and
    the consent goes into the change log.
  - Open: PURS question 39 (changing the mode later).
- **`Povraćaj drugim načinom`**, with the PIN for exceptions, typed twice (ADR-0030; that ADR
  still names the place "Podešavanja → Povraćaj").
- **`Tekst ispod računa`**: up to 5 lines, empty at the start. It is a setting of the ESIR
  core, not of ESIR Plus.
  It prints on sale and advance receipts only, not on refunds. A copy repeats everything the
  original had below the end line, the mandatory notes included (user, 2026-12-27). The law
  only allows the text (Zakon čl. 5 st. 3, Pravilnik čl. 12) and names no receipt kind
  (`fiscalization-serbia/answers/advert-field.md`).
- **`Podrazumevana adresa`** and **`Uz elektronski račun štampaj i papir`** for the electronic
  receipt (ADR-0021).

### What the core prints below `КРАЈ ФИСКАЛНОГ РАЧУНА`

Only these, in a smaller and different font (Pravilnik čl. 12), only when they apply, and
in this order from the top (user, 2026-12-27): what belongs to the receipt first, the
firm's text last.

| # | What | Source |
|---|---|---|
| 1 | The discount rows and `Ukupan popust` | ADR-0012 |
| 2 | The advance block (`Последњи аванс`) | ADR-0029 |
| 3 | `Важи до` and the payment data of a predračun | ADR-0032 |
| 4 | `Napomena` of the receipt | ADR-0021 |
| 5 | The firm's text (`Tekst ispod računa`) | this ADR |


### Prvi start

- One flow, in this order: **Firma** (PIB, name, address, till name) → **PFR veza** →
  **Licenca** (the partner's key, or the till asks for one, ADR-0018) → **training starts by
  itself** (ADR-0038) → **a test print** → `ZAVRŠI`.
- **Training starts after Licenca**, not when the first PFR is switched on: only the server,
  asked at activation, knows whether the firm already had its training (user, 2026-12-27;
  amends ADR-0038).
- **The fourth step, `Proba`:** a card `Obuka` (only when training started) and a card
  `Štampač` with `PROBNA ŠTAMPA`. **The test print is not a condition** for finishing: a
  printer is not a fiscal condition (user, 2026-12-27).
- No step for a PIN: the first user is the manager with the starting PIN (ADR-0023). No step
  for the payment mode.
- No pairing, no code for pairing and no pinned certificate between the ESIR and the L-PFR:
  the ESIR is given the L-PFR's local address (ADR-0015, amended 2026-12-17). This replaces
  steps 3 and 5 of "One installation" in ADR-0020.

## Consequences

- A hospitality or bakery shop must switch the restricted mode on itself; the till does not
  know the kind of shop. The line under the switch and the manual say so.
- A refund of an older card payment in the restricted mode goes out as cash, with the
  manager's consent on record.
- Open: the error states of Prvi start are not drawn (no network, a wrong key, the card's PIB
  differs from the firm's, the PFR does not answer); the installation manual, which follows Prvi start.

## Alternatives considered

- **A separate tab Kasa** for the payment mode and the exception PIN: dropped on 2026-12-25;
  two settings do not need a tab.
- **The switch named `Ugostiteljstvo i pekara`:** dropped; the name says who must use it, not
  what it does.
- **The payment mode as a step of Prvi start:** dropped; most shops never need it.
- **The firm's text as a function of ESIR Plus:** dropped; the advert field is mandatory for
  class Napredni, so it belongs to the core.
