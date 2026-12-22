# P-11 The same article is one line

B. Articles on the receipt · [all sale tests](README.md)

- `1001` `PLU` three times: one line, 3 kom (ADR-0027), not three lines.
- Weighed: `1,25 × 2001`, then `0,48 × 2001`: one line Banane 1,73 kg.
- A line with a changed price or a discount is not merged: `1001` `PLU` after a 10% discount
  on the Hleb line adds a second Hleb line at the list price (ADR-0027). **The design does not
  do this yet**: it adds the piece to the discounted line.
