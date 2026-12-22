# RF-06 Poništavanje računa: cancelling a wrong receipt

E. Poništavanje · [all refund tests](README.md)

The shop's own mistake on a ПП or an АП (ADR-0025 "Poništavanje računa on Prodaja", ADR-0029
"Cancelling a wrong АП"). To SUF it is a ПР (or an АР for an АП) of the whole document with
**our own PIB** as the buyer. Design: `S9-Prodaja-PonistavanjeNadji`, `S9-Prodaja-Ponistavanje`,
`S9-Prodaja-PonistavanjePoAvansu`, `S9-Prodaja-PonistavanjePoPredracunu`,
`S9-Prodaja-PonistavanjeAvans`, `S9-Racuni-Ponisten`.

Start: Prodaja, empty receipt. Receipts: ПП `…-30` of [slucaj-1](slucaj-1/README.md) before any
refund (Kartica 40.000,00 + Gotovina 17.993,00, no buyer ID); our PIB `100000003`.

## The picker

| Step | Result |
|---|---|
| Vrsta računa → **Poništavanje računa** | `Nađi račun` with the refund red title `Poništavanje računa`; search and QR as in [RF-01](rf-01-nadji-racun.md) |
| the list | ПП of this till; no АП (an АП is cancelled through Poništavanje avansa, below) |
| a ПП already partly or wholly refunded | disabled: it can only be refunded further |
| a ПР | disabled until the test card answers (PURS 22) |

## The screen and PONIŠTI RAČUN

| Step | Result |
|---|---|
| **IZABERI** `…-30` | one screen: number and time, total `57.993,00`, the payment rows locked, buyer `10:100000003` (our firm); no lines, nothing to change |
| **PONIŠTI RAČUN** | the wait screen; ПР `…-31`: `invoiceType 0`, `transactionType 1`, `buyerId 10:100000003`, ref `…-30` and its PFR time, every line of `…-30` in full, Kartica 40.000,00 + Gotovina 17.993,00 |
| after it | the ПР is printed; **no result dialog**; Prodaja is empty, Vrsta računa = Račun; no КР |
| the L-PFR does not answer | PONIŠTI RAČUN off with `L-PFR nije povezan…`; nothing sent (ADR-0026 rule 10) |
| a new receipt | the cashier's choice, from Vrsta računa; nothing links it to `…-30` |
| Dokumenti, `…-30` | `Poništen · ПР …-31` under the total, a link to the ПР; no Povraćaj, no PONIŠTI |

## Company buyer: OBAVEŠTENJE KUPCU

| Step | Result |
|---|---|
| a ПП with `buyerId 10:<PIB>` (or JBKJS, or an entrepreneur) cancelled | no dialog; in Dokumenti the cancelled ПП offers **OBAVEŠTENJE KUPCU**: štampa, e-pošta |
| štampa | the notice with both receipt numbers, printed, kept in the journal as the proof |
| a natural person as buyer | no OBAVEŠTENJE KUPCU |

## A receipt made from an advance or a predračun

| Step | Result |
|---|---|
| pick the final ПП `…-32` of [avansi A-01](../avansi.md) | the screen warns `Poništavanjem se raskida veza sa avansom …-20.`; the ПР copies the ПП, payments incl. the `Iz avansa` part ([avansi H-04](../avansi.md)) |
| pick ПП `…-31` made from predračun `…-20` | the screen warns `Poništavanjem se raskida veza sa predračunom …-20.` ([predracun P-42](../predracun.md)) |
| after PONIŠTI RAČUN | nothing more on the screen: the advance or predračun can be picked again; whether and how is the cashier's choice |

## An АП: Poništavanje avansa

| Step | Result |
|---|---|
| Vrsta računa → **Poništavanje avansa** (Povraćaj group, under the small `Avans` heading) | `Nađi avans`, red title; only АП of this till, newest first; picking one closes the picker and opens the screen, no way back to the picker |
| an АП with a later payment | disabled, `Prvo poništi kasniju uplatu …-34.` |
| an АП of an advance with a delivery | disabled, `Avans ima račun …-41.` |
| pick the clean АП `…-34` | title `Poništavanje avansa`, button **PONIŠTI AVANS**; АР with `10:<own PIB>`, ref `…-34`, its items and payment ([avansi H-02](../avansi.md)) |
| then the previous АП `…-20` | allowed now, it is the tail; the advance becomes `Poništen` |

## In the core

- `receipt.cancel` refuses a partly refunded ПП, a ПР, an АП that is not the clean tail, and
  any ПП or АП without a PFR answer, each with its own code; nothing is sent.
- The ПР/АР is built by the core from the stored original: the UI sends only the original's
  number.
