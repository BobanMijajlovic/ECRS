# RF-04 The buyer's document on every refund

C. The payout · [all refund tests](README.md)

Guide v1.17 §9.6 names `buyerId` as mandatory on a refund; whether the PFR accepts a ПР
without it is open (PURS question 21), so every refund carries it, whatever the payout type
(ADR-0025 "The buyer's document is always asked for"). Design:
`S9-Prodaja-RefundacijaIsplata`, `S9-Prodaja-RefundacijaIsplataKupac`.

## The Kupac card

| Original | The payout shows | Kupac button on the total card |
|---|---|---|
| `…-30`, no buyer | the card `Kupac` (16 px pill, rule 22) with `Potreban je dokument kupca` | not shown, on Prodaja nor on the payout |
| a ПП with `10:100000099` (a company) | the card prefilled: PIB `100000099` and the company name | not shown |

## Entering and changing

| Step | Result |
|---|---|
| tap the card | the dialog: `Vrsta dokumenta` (all 19 types, ADR-0025), the number, **TRAŽI KLIJENTA**; POTVRDI off until valid |
| `Lična karta`, `012345678` → **POTVRDI** | the card shows `Lična karta 012345678` |
| tap the card again, pick `Pasoš` | the number is cleared; POTVRDI off |
| `PIB`, `1012` | `PIB ima 9 cifara.`; POTVRDI off |
| **TRAŽI KLIJENTA** → a client | type and number from the client |
| **NAZAD** | the card as before |

## IZDAJ REFUNDACIJU

| State | Button | Tap |
|---|---|---|
| something left to pay out | off | – |
| all paid out, no document | on | opens the document dialog; after **POTVRDI** the ПР is issued at once |
| all paid out, document set | on | issues the ПР |

## Sent

- Every ПР has `buyerId` in codebook form (`20:012345678`), cash or card alike (propisi F3);
  printed as `ИД купца: 20:012345678`.
- The КР has the same `buyerId` as its ПР (C3).
- A document typed on an earlier ПР of the same receipt is not carried over when the original
  had none (slucaj-1 ПР2).
