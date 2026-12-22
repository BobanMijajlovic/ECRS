# P-03 Only cash can be more than the rest

A. Naplata · [all sale tests](README.md)

- Receipt 519,95, typed `5000`, `Platna kartica`: nothing is added;
  `Kusur je moguć samo za gotovinu` (red).
- The same for every non-cash type (IPS, Prenos na račun, Ček, Vaučer, Drugo).
- Receipt paid, typed `50`, `Platna kartica`: nothing is added; `Račun je već plaćen`.
- Cash after the receipt is paid is allowed ([P-01](p-01-brza-gotovina.md)).
