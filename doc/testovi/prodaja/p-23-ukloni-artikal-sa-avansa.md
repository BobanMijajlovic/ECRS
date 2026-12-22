# P-23 An article removed from an advance: no receipt, the money stays (withdrawn)

> **Withdrawn** (user's decision, 2026-12-15): articles are not removed from an open advance
> (ADR-0029). Kept for history; not run.

C. Receipt kind · [all sale tests](README.md)

The buyer no longer wants one of the articles on an open advance. The cashier removes it
from the chain's list in the Avansi menu. Only the list in the database changes: no receipt,
the money stays on the chain, and at least one article always stays (ADR-0029 "Removing an
article from the list"). Fiscal side: [avansi.md](../avansi.md) A-12. Design:
`S11-Avans-Ukloni`, `M-Avans-Ukloni` (chain `K1-15`, the dialog open for Sto), **Ukloni** in
the chain view of `PC-Avans`, `M-Avans`.

Chains of the canvas mock (till K1):

| Chain | List | Paid | Delivered |
|---|---|---|---|
| `K1-15` Jelena Simić | Sto 1 × 600 Ђ, Stolice 4 × 100 Е = 1.000 | 700 | nothing |
| `K1-14` Gradnja Plus | Crep, Blok (delivered), Armatura Ø10 (waits) | 1.000.000 | Crep, Blok |
| `K1-12` Milan Petrović | Brašno T-500 200 kg | 1.000 | nothing |

## Removing an article

| Step | Result |
|---|---|
| Avansi → `K1-15` | `Artikli u avansu`: Sto and Stolice, each `Čeka isporuku` with **Ukloni** (a text button, not the trash icon) |
| **Ukloni** on Sto | dialog `Ukloniti artikal sa avansa?`, `Jelena Simić · Avans K1-15`, `Sto · 1 kom · 600,00`; rows `Artikli 1.000,00 → 400,00`, `Uplaćeno 700,00, ne menja se`, `Više uplaćeno 300,00`; yellow `Višak 300,00 ostaje na avansu i vraća se kupcu pri preuzimanju robe (Vrati višak).`; `Račun se ne izdaje i novac ostaje na avansu …` |
| focus | on **Odustani** (grey); **Ukloni Sto** green |
| **Odustani** | nothing changes; Sto still on the list |
| **Ukloni** → **Ukloni Sto** | Sto crossed out, `Uklonjeno · danas`, without a button; `1 artikal`; `Ukupno 400,00`; `Više uplaćeno 300,00 · vraća se pri preuzimanju`; green `Uklonjen Sto · novac ostaje na avansu, račun se ne izdaje. Kupcu po želji: Štampaj karticu.` |
| the header | the trash still reads `Otkaži ceo avans · 700,00`: the money did not move |
| **Nova uplata** | `Artikli 400,00 · uplaćeno 700,00 · preostalo 0,00`; any amount gets the warning for a payment over what is left |

**What the ESIR core sends:** nothing. No row in `pfr_requests`, no print job. The change goes to
`audit_log` (who, when, which article) and to the backend with the chain.

## At least one article stays

| Case | Result |
|---|---|
| `K1-15` after Sto is removed | **Ukloni** on Stolice is grey; under the list `Poslednji artikal koji čeka isporuku ne može da se ukloni. Ako kupac odustaje od svega, koristi Otkaži ceo avans (kanta gore).` |
| a tap on the grey button | nothing opens |
| `K1-12` (one article) | the same grey button and note |
| `K1-14` | Crep and Blok (delivered) have no button; Armatura is the last one waiting: grey, with `… Ako kupac odustaje od ostatka, novac se vraća kroz Račun.` (Otkaži ceo avans is not offered after a delivery) |

## Example from the decision

Sto 400 + Stolica 600 = 1.000, paid 500. **Ukloni** on Sto: `Artikli 1.000,00 → 600,00`,
`Uplaćeno 500,00, ne menja se`, `Preostalo za uplatu 100,00`; no yellow box (nothing paid
over).

- The codes АП, АР, ПП are not shown on any button of this flow.
- Not drawn yet: taking the excess back now instead of at pickup (PLANNING 17).
