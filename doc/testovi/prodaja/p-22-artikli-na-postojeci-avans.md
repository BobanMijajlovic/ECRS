# P-22 Articles added to an existing advance (withdrawn)

> **Withdrawn** (user's decision, 2026-12-07): articles are not added to an open advance.
> More money goes through Nova uplata; other goods are settled at pickup in Isporuka robe
> (ADR-0029). Kept for history; not run.

C. Receipt kind · [all sale tests](README.md)

New articles for an open advance are entered on the advance's sale screen, the same one as
**+ NOVI AVANS**, linked to the chain with **Veži za**. The АП joins that chain; it is never a
new chain (ADR-0029 "Adding articles to an open chain"). Nova uplata stays money only.
Fiscal detail of the same flow: [avansi.md](../avansi.md) A-11,
[case 9](../avansi/slucaj-9/README.md). Design: `S11-Avans-Dodaj`, `M-Avans-Dodaj` (linked to `K1-12`, the cart of the mock: Mleko, Hleb, Banane), `S11-Avans-Prodaja`, `M-Avans-Prodaja` (Veži za), **Dodaj artikle** in `PC-Avans`, `M-Avans`.

Chains of the canvas mock (till K1, today 07.12.2026):

| Chain | Buyer | List | Paid | Tail |
|---|---|---|---|---|
| `K1-12` | Milan Petrović | Brašno T-500 200 kg × 10,00 = 2.000,00 Ђ | 1.000,00 (АП1 card 500, АП2 cash 500) | АП2 `…-34`, 28.11. |
| `K1-15` | Jelena Simić | Sto 600 + 4 stolice 400 | 700,00 | АП `…-18388` |

Article added: `1001` Hleb beli 500 g, 79,99, Е.

## From the chain: Dodaj artikle

| Step | Result |
|---|---|
| Avansi → `K1-12` | chain view: actions **Nova uplata**, **Dodaj artikle**, **Isporuka robe**, **Štampaj karticu** |
| **Dodaj artikle** | the advance's sale screen; header `AVANS · K1-12 · Milan Petrović` (green); **Veži za** with `K1-12` selected; the chain's list `Brašno T-500 200 kg`; `Artikli 2.000,00 · uplaćeno 1.000,00 · preostalo 1.000,00`; the cart empty |
| `10 × 1001` | cart `Hleb beli 500 g 10 × 79,99 = 799,90`; the list gains `Hleb beli 500 g 10 kom · novo`; `Artikli 2.799,90 · uplaćeno 1.000,00 · preostalo 1.799,90` |
| `Iznos avansa` empty, **Naplati** | stays on the screen: `Unesi iznos uplate.` (placeholder `upiši iznos`, not the cart total) |
| `Iznos avansa` 500 → **Naplati** | Naplata, last row `Preostalo 500,00` |
| **Gotovina** → **ŠTAMPAJ AVANS** | issued |
| after | message `Avans izdat · uplata na K1-12`; the screen is an ordinary sale again. `K1-12`: list Brašno + Hleb beli, `uplaćeno 1.500,00`, the new payment hangs under АП2; the list of advances has **no new chain** |

**What the ESIR core sends:** one АП, `invoiceType 4`, `transactionType 0`:

- `referentDocumentNumber` / `referentDocumentDT` = АП2 `…-34` (the tail), never АП1;
- items split by the **whole new list** 2.799,90 (Ђ 2.000,00 / Е 799,90): `10: Аванс (Ђ)`
  357,16 + `11: Аванс (Е)` 142,84 = 500,00;
- `payment` Cash 500,00; no `dateAndTimeOfIssue`.

## From + NOVI AVANS: Veži za

| Step | Result |
|---|---|
| Avansi → **+ NOVI AVANS** | header `AVANS · novi avans`; **Veži za** chips `Novi avans` (on), `K1-14 · Gradnja`, `K1-15 · Jelena`, `K1-12 · Milan`; no chain list |
| chips offered | only open chains, not a closed one |
| `10 × 1001`, then chip `K1-12` | the same screen as **Dodaj artikle** above; the cart is kept, its articles marked `novo` in the list |
| chip `Novi avans` again | the chain's list disappears; the cart is kept; `Iznos avansa` as for a new chain |
| chip `K1-12`, 500, Gotovina, **ŠTAMPAJ AVANS** | the same АП as above |

## Changing the goods: an old article removed here

Chain `K1-15` (Sto 600 + Stolice 400, paid 700), **Dodaj artikle**. Design with the dialog open: `S11-Avans-Dodaj-Ukloni`, `M-Avans-Dodaj-Ukloni` (the mock cart Mleko, Hleb, Banane is in the list, so the dialog reads `Artikli 1.519,96 → 919,96`).

| Step | Result |
|---|---|
| the screen opens, the cart empty | `Sto 1 kom ✕`, `Stolice 4 kom ✕` |
| **✕** on Sto | dialog `Ukloniti artikal sa avansa?`, `Sto 1 kom · 600,00`; `Artikli 1.000,00 → 400,00`, `Uplaćeno 700,00, ne menja se`, `Više uplaćeno 300,00`; **Odustani** (default) / **Ukloni Sto** |
| **Odustani** | nothing removed |
| **✕** → **Ukloni Sto** | Sto crossed out with `uklanja se` and **Vrati**; `Artikli 400,00 · uplaćeno 700,00 · više uplaćeno 300,00`; **✕** on Stolice grey (`Poslednji artikal avansa ne može da se ukloni`) |
| `10 × 1001` | Hleb `novo` in the list; **✕** on Stolice active again; `Artikli 1.199,90 · uplaćeno 700,00 · preostalo 499,90` |
| **Vrati** on Sto | Sto back on the list, no dialog |
| Sto removed again, 499,90, Gotovina, **ŠTAMPAJ AVANS** | `Avans izdat · uplata na K1-15 · uklonjeno: Sto`; the chain's list is Stolice + Hleb |
| Sto removed, then chip `Novi avans` or another chain | the removal is dropped; nothing changed on `K1-15` |
| `K1-14` | Crep and Blok `· isporučeno` without ✕; Armatura (the last one waiting) ✕ grey |
| Naplata | no ✕ anywhere |

**What the ESIR core sends:** one АП for the payment, split by the new list (Stolice + Hleb);
the removal itself sends nothing and is written with the АП (`audit_log`).

## The checks of Nova uplata apply

| Case | Result |
|---|---|
| `K1-12`, the cart with Hleb, amount 2.000 | yellow `Uplata je veća od preostalog za 200,10.`; on **Naplati** the question `Uplati 1.799,90` (default: amount 1.799,90, then Naplata) or `Ipak uplati 2.000,00` (Naplata with 2.000) |
| Prenos na račun in Naplata | the calendar starts at 28.11. (the tail) |
| Naplata | **Veži za** is not shown; the header still reads `AVANS · K1-12 · Milan Petrović` |
| `K1-12`, the cart empty, amount 300 | allowed: money only, as Nova uplata |
| Prenos na račun, `Uplaćeno dana` 27.11. | `Datum uplate ne može biti pre 28.11.2026, dana uplate na АП2 …-34 (prethodni račun ovog avansa).`; nothing issued |
| Hleb removed from the cart before issuing | its `novo` row disappears; `preostalo 1.000,00` again |
| **Odustani** / `Nazad u Avanse` before issuing | nothing issued; the chain's list unchanged |

- The articles join the chain's list only when the АП is signed; a failed or cancelled
  issue leaves the list as it was.
- At pickup the chain is closed by **one** АР for everything paid, 1.500,00 (A-09).
- The screen never shows the codes АП, АР, ПП on buttons; `АП2 …-34` appears only in the
  date message and the chain's rows, as elsewhere.
