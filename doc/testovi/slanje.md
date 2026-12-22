# Sending a document to the PFR: the request row

A request can reach the PFR and be signed while its response never comes back. These tests
check that the database, not memory, decides what happens next, so no document is ever
signed twice or lost (ADR-0011 "Amendment 2026-12-06"). They hold for every document the
ESIR sends: ПП, ПР, КП, КР, АП, АР, ОП, training and copies. Several receipts in one
command (advance closing): [avansi.md](avansi.md) F-01 to F-06.

**Setup.** The ESIR core talks to the PFR through a **fault proxy** (test only, my call). For
each request it can refuse the connection, swallow the request, forward it and drop the
response, delay the response, or answer 500. Tests run against `suf-sim` and our L-PFR
(ADR-0017), and the V-PFR sandbox through the same proxy. A hook can kill the core at a
named point (before sending, after sending, before the response is stored).

The row states:

| Status | Meaning |
|---|---|
| `pending` | sent, or maybe sent; no answer yet |
| `signed` | the PFR's response is stored with the receipt |
| `not_sent` | the connection failed before the request went out |
| `not_found` | the PFR said it has no such `RequestId` |
| `failed` | the PFR refused it with its error code |

**Every test also checks** (the invariants):

- the PFR received each document's content **at most once signed**: one invoice per cart;
- the row with its `RequestId` was committed **before** the first byte reached the PFR (the
  proxy reads the database when the request arrives);
- a receipt in the journal always has its `signed` row, and the PFR's response unchanged;
- the receipt is printed **once**, and only from a stored response.

## S-01 Normal send

- ПП 1.000, cash. The proxy forwards everything.
- When the request reaches the PFR, `pfr_requests` already has the row `pending` with its
  `RequestId` and body.
- After the response: the row `signed`, the receipt in `receipts` with the PFR's number, in
  one transaction; printed once; the cart is gone.

## S-02 No connection (the request never leaves)

- The proxy refuses the connection.
- The row is `not_sent`; the cart stays `issuing`; the problem `Račun nije završen` with
  **Nastavi**. The PFR received nothing.
- The connection comes back: the core sends it again in a **new row with a new
  `RequestId`**; the old row stays `not_sent`. One receipt.

## S-03 Signed, the response is lost

- The proxy forwards the request and drops the response (or the client times out).
- The row stays `pending`. Nothing is sent again.
- The core checks `GET /invoices/{RequestId}`: found → the row `signed` with the PFR's
  response, the receipt in the journal, printed once. The PFR has exactly one invoice.

## S-04 The PFR never got it

- The proxy swallows the request (the client times out).
- The row stays `pending`; the check answers not found → `not_found`.
- Sent again in a new row with a new `RequestId`, signed once. Two rows, one receipt.

## S-05 The PFR does not answer the checks either

- As S-03, and the PFR stays unreachable for 10 minutes.
- Checks at 5 s, 15 s, 1 min, then every minute; never a new send. The cart is locked and
  the problem is shown.
- The connection comes back: a check at once (not at the next minute), then as S-03 or S-04.

## S-06 HTTP 500 or 503

- The proxy forwards the request to the PFR (signed) and returns 500 to the core.
- The row stays `pending`, not `failed`: a 5xx says nothing about whether it was signed.
  Then as S-03.

## S-07 The PFR refuses the document

- A request the PFR refuses with its error code (e.g. a wrong tax label).
- The row `failed` with the code; no retry, no check. The message from the code (ADR-0026);
  the cart goes back to editing.

## S-08 Crash at each point

| The core is killed | After restart |
|---|---|
| before the row is committed | no row; the cart is `open` as before; nothing at the PFR |
| after the row, before sending | row `pending` → check → `not_found` → sent in a new row |
| after sending, before the response is stored | row `pending` → check → found → `signed`, printed once |
| after the response is stored, before printing | row `signed`, `print_state` `not_printed` → printed once |

- The check runs at start, before the sale screen accepts a new receipt.

## S-09 A `pending` row stays on its PFR

- Both PFRs set up, the L-PFR default. A ПП times out on the L-PFR (`pending`).
- The manager switches the default to the V-PFR: new receipts go to the V-PFR; the `pending`
  ПП is checked **only on the L-PFR**, never sent to the V-PFR.

## S-10 Nothing that depends on a `pending` receipt is sent

- A ПП is `pending`. A refund of it, or the next step of an advance chain, is refused with
  `Račun nije završen, čeka se odgovor ПФР-a` and nothing goes to the PFR.

## S-11 Every document type

S-03, S-04 and S-08 run once for each type, with the same checks:

| Document | From |
|---|---|
| ПП (sale) | [prodaja/](prodaja/README.md) P-01 |
| ПР (refund) and КР | ADR-0025 |
| АП, АР, ПП of an advance | [avansi/slucaj-1/](avansi/slucaj-1/README.md) |
| ОП, ОР (training, ADR-0038) | no scenario yet: the same request, `invoiceType` 3 |
| РП, РР (predračun) | [predracun.md](predracun.md); `invoiceType` 1 |
| КП (copy) | ADR-0011 |

## To check on the sandbox

- What `GET /api/v3/invoices/{RequestId}` returns for an unknown `RequestId` (the exact code
  for `not_found`), on the E-SDC and on the V-PFR.
- How long the V-PFR keeps the result by `RequestId`.
- Whether the PFR recognizes a repeated `RequestId` (if it does, S-02 and S-04 could reuse it).
