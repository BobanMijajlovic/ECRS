# P-04 One payment per type

A. Naplata · [all sale tests](README.md)

Receipt 519,95:

- Typed `100` `Gotovina`, typed `50` `Gotovina`: one row `Gotovina` 150,00 (ADR-0027).
- Typed `100` `Platna kartica`, typed `200` `Platna kartica`: one row `Platna kartica` 300,00.
- The **X** of a row removes that type's whole amount.
- The PFR gets one `payment` entry per type.
