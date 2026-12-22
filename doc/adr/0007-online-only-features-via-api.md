# ADR-0007: Central-data features call the API directly

- Status: Accepted
- Date: 2026-11-29

## Context

Some features only make sense against live central data: stock in other stores, loyalty
balances, gift cards, refunds of receipts issued on another device.

## Decision

- These features call the backend API directly through `pos-core` and return
  `PosError::Offline` when there is no connection.
- The UI disables them while offline.
- Selling, receipts, payments, shifts, item search and users always use local data (ADR-0005).

| Feature | Mode | Offline behavior |
|---|---|---|
| Sale, receipt, payment, shift | Local + immediate push | Works |
| Item search, prices, users | Local synced copy | Works |
| Stock in other stores | Direct API | Disabled |
| Customer search (central) | Direct API, local recent customers as fallback | Local only |
| Loyalty, gift card balance | Direct API | Disabled |
| Refund of a receipt from another device (later: one-till scope, user 2026-12-14, PLANNING 36) | Direct API to fetch the original | Manual entry of the original receipt number |

## Consequences

- The split between local and remote operations is explicit in the core API.
- Selling never depends on the network.
