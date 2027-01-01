# ADR-0030: Money goes back the way it came

- Status: Accepted 2026-12-24
- Date: 2026-12-05
- Builds on: ADR-0021 (payment types, change only in cash), ADR-0025 (refunds), ADR-0029
  (advances)

## Context

- Money leaves the till in several places: change, a refund (ПР), an exchange, the
  cancellation of a wrong receipt, an advance refund (АР povraćaj). Each ADR decided its own
  payment rule, and ADR-0025 first allowed any of the seven payment types, Gotovina by default.
- That lets a card payment turn into cash from the drawer.
- **PURS documents don't decide it.** The Law, the guide v1.17 (§9.6) and *Обавезе обвезника
  фискализације* (Jan 2025, p. 31) only tell cash on the spot (buyer ID, signed КР) from card
  and other non-cash refunds (no КР, the buyer's account number is enough). They neither require
  nor forbid the original payment type.
- **Card schemes do.** Visa's merchant rules say a refund for a card purchase goes back to the
  card account; they allow another form only when the card refund fails. We are stricter
  (below).

## Decision

- **A general rule of the system** (user's decision, 2026-12-05): money goes out only in the
  payment types it came in on the original, the receipt or the advance chain, and never more
  per type than is left in it (paid, less what earlier refunds already returned in it).
  - Paid by card → back only to the card. Paid in cash → only in cash. Split → only those
    types (how the cashier picks the order: ADR-0025, ADR-0029).
  - When the original way is impossible (the customer has no card, the card is closed, the
    terminal refuses the refund), the screen says so, e.g.
    `Povraćaj je moguć samo na karticu kojom je plaćeno.`, and what happens next depends on
    one setting (below).
- **The exception: "Povraćaj drugim načinom"** (user's decision, 2026-12-05: option B with a
  separate manager PIN, as a setting because in many shops the owner works the till).
  - **Setting** (Podešavanja → Povraćaj), changed only by a manager, the change goes to the
    audit log:

    | Value | What the cashier gets |
    |---|---|
    | **Uz PIN za izuzetke** (default) | the button, the warning, the reason, the exception PIN |
    | **Bez PIN-a** | the button, the warning, the reason, no PIN; for a shop where the owner works the till and wants fewer steps |
    | **Zabranjeno** | no button: no card, no refund |

  - **The exception PIN** (my call on the details): a separate PIN of each manager, used only
    for this, never the 4-digit login PIN of ADR-0023. 6 digits, so it can't be mistaken for
    a login PIN; set by the manager in Podešavanja. Typed on the refund screen by the
    manager who comes to the till; the cashier stays logged in. Three wrong tries close the
    dialog; every try goes to the audit log.
  - **Always a warning first** (user's decision), in every setting, also `Bez PIN-a`: the
    dialog opens with how it was paid and must be confirmed before anything else:

    ```
    ⚠ Povraćaj drugim načinom je izuzetak i beleži se.
      [ODUSTANI]                    [VRATI DRUGIM NAČINOM]
    ```

    (2026-12-13: the line `Novac se vraća kako je naplaćen: …` is dropped; the confirm button
    is `VRATI DRUGIM NAČINOM`, green-white.)

    `Odustani` is the default (Enter, Esc), so a quick key press never confirms it.
  - **Only for Kartica and Instant plaćanje** (user's decision, 2026-12-13): the button is
    offered only when the original was paid, at least in part, with one of them, because only
    there the way back can fail at the till. Never for Gotovina, Prenos na račun, Ček,
    Vaučer, Drugo bezgotovinsko or Korporativna kartica.
  - **On the screen:** below the normal rows a small button `Drugi način plaćanja…`, not a
    row like the others, so it is never picked by mistake. After the warning it asks for the reason
    (`Kupac nema karticu`, `Kartica ugašena`, `Terminal odbija povraćaj`, `Drugo` + text),
    then the PIN if the setting asks for it, then shows the payment types the original was
    not paid with, Gotovina first (the paid ones are already the normal rows).
  - Design: `S11-Povracaj-Podeljeno`, `S11-Povracaj-Izuzetak`, `S11-Povracaj-PIN`,
    `M-Povracaj-Podeljeno`, `M-Povracaj-Izuzetak` on the "ECRS Sale Screen Concepts" canvas.
  - Everything else stays: a cash part needs the buyer ID and a КР, the amount is still at
    most what is left on the original in total.
  - **Traces:** the audit log keeps the original and the new payment type, the amount, the
    reason, the cashier and the manager who approved (or "bez PIN-a"). The presek shows a
    separate line `Povraćaj drugim načinom: 1 · 700,00` (ADR-0024).
- **Where it applies:**

  | Money out | Rule |
  |---|---|
  | Change | only cash can be overpaid, so change is only cash (ADR-0021) |
  | ПР, return | the original receipt's payment types (ADR-0025) |
  | ПР of an exchange | as a return (ADR-0025) |
  | ПР of a wrong receipt (own PIB) | mirrors the original's payments |
  | Refund of a receipt not in the journal | the payments the manager types from the paper receipt (ADR-0025) |
  | АР povraćaj | the types the advance chain received (ADR-0029) |
  | Anything added later | the same rule, through the same check |

- **One check in the ESIR core.** Every path that pays money out calls the same function with
  the original's payments and what was already returned per type. It refuses another type or
  a larger amount with `REFUND_PAYMENT_TYPE_NOT_PAID`, unless the request carries the
  exception (`exception { reason, managerPin? }`) and the setting allows it; then it checks the
  PIN (`MANAGER_PIN_INVALID`) and takes the payments as given. No client (desktop, mobile,
  ESIR Plus, `esir-api`) can get around it.
- **The UI never offers an impossible choice.** One payment type: a read-only line
  `Vraća se: Kartica 700,00`. Several: one row per first type, each with the whole result.
  No dropdown of payment types, no amount typed per type (ADR-0026: prevent wrong input
  instead of reporting it).

## Consequences

- A card payment never becomes cash from the drawer; the presek per payment type always
  matches what really went out.
- A customer without the card gets the money another way only through the exception, which
  always leaves a trace with a reason; with `Zabranjeno`, not at all.
- The ESIR core keeps, per original receipt and per advance chain, the money paid and
  returned per payment type.
- Test scenarios: E-06 in [doc/testovi/avansi.md](../testovi/avansi.md), cases 6 and 7.

## Amendment 2026-12-27: where the setting lives

- `Povraćaj drugim načinom` and its PIN for exceptions are in Podešavanja → Račun, not in a
  tab Povraćaj (ADR-0039). The switch is disabled while `Ograničeni načini plaćanja` is on.
