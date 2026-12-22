# P-05 ŠTAMPAJ RAČUN only when paid

A. Naplata · [all sale tests](README.md)

- `ŠTAMPAJ RAČUN` is grey and does nothing while `Preostalo` is above 0, and while there is no
  payment.
- It turns dark green when `Preostalo` reaches 0 (`Kusur` 0,00 or more).
- After printing: the receipt is empty, the screen is back on Prodaja, and the message is
  `Račun izdat` (with `· kusur 750,00 RSD` when there is change).
