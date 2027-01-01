# feat(pfr-sim): a fake PFR for ESIR development

- Status: approved by the user, 2026-12-29; not yet on GitHub (no repository yet)
- Area: Temelj
- Depends on: 1

## Goal

A small Rust program that speaks the same `/api/v3` as a real L-PFR, so the ESIR can be built
and tested before our L-PFR exists and without a card or the tax server.

## Acceptance criteria

- Listens on `127.0.0.1:7711`; the types come from `pfr-protocol`.
- `GET /api/v3/status`: tax rates and labels, the "card" data, no errors.
- `POST /api/v3/invoices`: a confirmed receipt with counters, tax calculated per label, the
  journal text, a fake signature and a verification URL.
- `GET /api/v3/attention`, `GET /api/v3/environment-parameters`.
- `POST /api/v3/pin`: `0100` for the right PIN, `2100` with HTTP 423 for a wrong one.
- State in SQLite: counters grow and survive a restart; the same `RequestId` returns the same
  response.
- `/sim/*` sets a situation on demand: unreachable, PIN required, card removed.
- Every journal says the receipt is not fiscal (`ОВО НИЈЕ ФИСКАЛНИ РАЧУН`).
- The tax calculation and the journal text live in a crate the L-PFR takes over later.
- Never part of a release build.

## Out of scope

- The card, audit packages, the tax server (`se-sim`, `suf-sim`, ADR-0017).
- `/mgmt/v1`.

## ADR

0011, 0012, 0015, 0017, 0041
