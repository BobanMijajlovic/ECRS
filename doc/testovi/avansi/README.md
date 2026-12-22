# Advances: cases with exact PFR requests

One folder per case: requests (`*-zahtev.json`), PFR responses (`*-odgovor.json`), printed
receipts (`*-stampa.txt`) and a README that starts with the case in short. All scenarios, with
and without a folder: [../avansi.md](../avansi.md). Every receipt is also checked against the rules in
[../propisi.md](../propisi.md).

| Case | In short | Scenario |
|---|---|---|
| [slucaj-1](slucaj-1/README.md) | Sto 1.000 · АП 300 → АР 300 → ПП 1.000, pays 700 | A-01 |
| [slucaj-2](slucaj-2/README.md) | Sto 1.000 · АП 300 + АП 400 → one АР 700 → ПП 1.000, pays 300 | A-09 |
| [slucaj-3](slucaj-3/README.md) | Sto 600 Ђ + Stolice 400 Е · АП 700 → chairs (АР1 + ПП1, pays 0) → table (АР2 + ПП2, pays 300) | C-01, C-02 |
| [slucaj-4](slucaj-4/README.md) | Sto 1.000 · АП 700 · no table after two months → АР povraćaj 700 (buyer ID) → КР signed | E-01 |
| [slucaj-5](slucaj-5/README.md) | Brašno 100 kg · АП 1.000 · 80 kg delivered → АР povraćaj 200 + КР → АР zatvaranje 800 → ПП 800, pays 0 | E-05 |
| [slucaj-6](slucaj-6/README.md) | Brašno 100 kg · АП1 500 card + АП2 500 cash · 60 kg → АР povraćaj 400 (cashier picks cash or card, only what was paid) → АР zatvaranje 600 (what is left per type) → ПП 600 | E-05 |
| [slucaj-7](slucaj-7/README.md) | Brašno 100 kg · АП1 500 card + АП2 500 cash · 40 kg → АР povraćaj 600: one type in full + rest of the other (no free split) → АР zatvaranje 400 → ПП 400 | E-05 |
| [slucaj-8](slucaj-8/README.md) | Pločice 20.000 · wire 31.12.2026, АП 12.000 on 04.01.2027 with ЕСИР време 31.12. → АР → ПП 20.000, card 8.000; SUF and till checks | H-01, H-01a |
| [slucaj-9](slucaj-9/README.md) | Sto 600 Ђ + Stolice 400 Е · АП1 700 → Ormar 1.500 added, АП2 1.000 split by the new list (Ђ 840 + Е 160) → АР 1.700 → ПП 2.500, card 800; payment over what is left: warning, cashier decides | A-11, A-05 |
| [slucaj-10](slucaj-10/README.md) | **Withdrawn** (trash on one payment gone, 2026-12-15) · Sto 600 Ђ + Stolice 400 Е · АП1 500 card + АП2 300 cash + АП3 200 wire · trash on one АП: a first, b middle (+ КР, then АР zatvaranje 700 ref АП3 → ПП, cash 300), c last (wire, account); each АР povraćaj refs the АП it refunds; buyer document prefilled from the advance, required | E-04 |
