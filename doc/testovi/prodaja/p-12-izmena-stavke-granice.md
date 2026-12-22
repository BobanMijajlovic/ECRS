# P-12 Line edit: limits

B. Articles on the receipt · [all sale tests](README.md)

Tap a line, the edit dialog opens (ADR-0012):

| Entered | Message | `Potvrdi` |
|---|---|---|
| quantity 0 | `Količina mora biti veća od 0` | off |
| quantity 0,5 or 0,25 on Hleb (kom) | none; half or a quarter of a loaf is allowed (ADR-0012, ADR-0036) | on |
| **+** / **−** on Hleb at 0,5 | 1,5 / the − key off (the step is 1, it stops before 0) | – |
| price 0 | `Cena mora biti veća od 0` | off |
| discount 101% | `Popust ne može biti veći od 100%` | off |
| discount 100% | none; the line is free (0,00) | on |
| discount 80,00 RSD on 79,99 | `Popust ne može biti veći od cene` | off |

- The fields are filled only from the keypad (ADR-0003).
- The PFR gets only the discounted unit price; the discount is never a fiscal line
  (ADR-0012).
