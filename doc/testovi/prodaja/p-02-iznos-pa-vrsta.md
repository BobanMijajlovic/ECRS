# P-02 Amount first, then the payment type; empty means the whole rest

A. Naplata · [all sale tests](README.md)

Receipt 519,95 (4 × Hleb, 1,25 kg Banane), Naplata open:

| Step | Payment card | Last row |
|---|---|---|
| typed `100`, `Platna kartica` | Platna kartica 100,00 | `Preostalo` 419,95 |
| nothing typed, `Gotovina` | + Gotovina 419,95 | `Kusur` 0,00, `ŠTAMPAJ RAČUN` on |

- The display hint shows `Preostalo 519,95 · 0 = ceo iznos` before the first payment.
- No payment type is ever "selected"; each tap adds one payment (ADR-0021).
