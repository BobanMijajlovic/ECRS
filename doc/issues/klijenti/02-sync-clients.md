# feat(sync): client list sync, last write wins

- Status: approved by the user, 2026-12-12; not yet on GitHub (no repository yet)
- Area: Klijenti
- Depends on: 1

## Goal

The client list syncs between the tills and our server (ADR-0006); a client changed on the till and on the web keeps the later change (ADR-0021 "Klijenti").

## Acceptance criteria

- `customers`, `customer_accounts` and `corporate_cards` go up through the outbox and come down through the pull, like the catalog.
- A record changed in two places: the later change wins, by the record's `updated_at`.
- `banks` only comes down from the server (PLANNING 31).
- Offline the till works on its last copy and sends its changes later; nothing is lost.
- Tests: the same client changed on the till and on the server in either order; a change made offline.

## Out of scope

The web screens; the server's `banks` admin.
