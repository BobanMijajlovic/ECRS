# ADR-0005: Local-first storage in encrypted SQLite

- Status: Accepted
- Date: 2026-11-29

## Context

A POS must keep selling during internet outages that can last days, and a cashier must
never wait on the network while scanning. Two code paths (an online one against the server
and an offline fallback) would double the bugs and break at the moment of switching.

## Decision

- Every POS device reads and writes **only its local SQLite database**, encrypted with
  SQLCipher (`rusqlite` with `bundled-sqlcipher`).
- The database key is kept in the OS keyring on desktop and in the Android Keystore on Android.
- One writer connection (WAL mode), plus a separate read connection.
- Migrations live in `pos-store` and are identical on all platforms.
- The server is updated through sync (ADR-0006).
- **Clients never connect to PostgreSQL directly**, only through the API.

## Consequences

- One code path. Being offline only delays the upload.
- When online, the server receives a receipt within about a second (an immediate push).
- A lost or stolen device does not expose its data.
- The local copy of master data can be stale only between pulls, which is a few seconds
  when online.
