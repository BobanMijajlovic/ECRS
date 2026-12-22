# P-01 Cash: typed amounts add up in one row, change

A. Naplata · [all sale tests](README.md)

Naplata has no quick cash buttons (500 · 1.000 · 2.000 · 5.000 removed; user's decision,
2026-12-08). The amount handed over is typed on the keypad, then **GOTOVINA**; empty or 0 =
the rest. There is one `Gotovina` row; every cash payment adds up in it. Cash may go past the
total, and the difference is change.

Receipt total 1.250,00: `1001` `PLU`, `2` `×` `3001` `PLU`, `5` `,` `3` `1` `3` `×` `2001` `PLU`
(Hleb 79,99 + Mleko 2 × 159,99 = 319,98 + Banane 5,313 kg = 850,03). Naplata open, no payment
yet:

| Step | Row `Gotovina` | Last row | `ŠTAMPAJ RAČUN` | Message |
|---|---|---|---|---|
| – | none | `Preostalo` 1.250,00 (red) | off | – |
| `1000` **GOTOVINA** | 1.000,00 | `Preostalo` 250,00 | off | none |
| `1000` **GOTOVINA** | 2.000,00 | `Kusur` 750,00 (green) | on | none |
| `500` | 2.000,00 (**GOTOVINA** is disabled) | `Kusur` 750,00 | on | – |

- Naplata shows no 500 / 1.000 / 2.000 / 5.000 buttons; the right group has **KARTICA** on
  top and **GOTOVINA** under it, each across both columns and two rows high.
- **GOTOVINA** with nothing typed pays the rest: 1.250,00, `Kusur` 0.
- The payment card has one `Gotovina` row in every step, never one row per payment.
- Once the receipt is paid in full, **every payment button is disabled** (shown, greyed):
  GOTOVINA and all the non-cash types (user's decision, 2026-12-07). If the customer hands
  over another note, the red **X** removes the `Gotovina` row and the amount is typed again.
- With a card: `Platna kartica` 1.000,00 (typed), then `500` **GOTOVINA** → `Kusur` 250,00.
  The change never exceeds the cash row: only cash gives change (ADR-0021).
- An empty receipt (total 0): **GOTOVINA** adds nothing; the message is
  `Nema iznosa za plaćanje`.
- On an advance (`Avans` on): the same button, the same rule; the button is
  `ŠTAMPAJ AVANS`.

**What the ESIR core sends** after the steps `1000` **GOTOVINA** twice (cash 2.000,00, change 750,00):
the payment `Cash` 1.250,00, what stays in the till, not what the customer handed over
(ADR-0021). The change 750,00 is shown on the screen and is not sent.

| Request | Response | Printed |
|---|---|---|
| [p-01-zahtev.json](p-01-zahtev.json) | [p-01-odgovor.json](p-01-odgovor.json) | [p-01-stampa.txt](p-01-stampa.txt) |

- The printed `Готовина` is 1.250,00, not 2.000,00; the receipt has no change line.
- The same receipt is the one P-05 prints (`Račun izdat · kusur 750,00 RSD`).

The canvas mock checks the table above and the bullets on `Main`.
