# ADR-0002: All business logic in a shared Rust core

- Status: Accepted. Partly superseded by ADR-0020: the UI reaches the core over a local
  channel (`esir-api` messages), not in-process.
- Date: 2026-11-29

## Context

The POS runs on Windows, Linux and Android and must behave identically on all of them:
the same cart totals, the same fiscal flow, the same sync. Duplicating this logic per
platform would let the platforms drift apart, and fiscal or money bugs are costly.

## Decision

All logic lives in one Rust workspace that every client links:

| Crate | Responsibility |
|---|---|
| `pos-domain` | Pure rules: cart, totals, receipt types, validation (no IO) |
| `pos-store` | SQLite + SQLCipher, migrations, repositories, transactions |
| `pfr-protocol` | Only the `/api/v3` request and response types: the contract with any PFR (ADR-0015) |
| `lpfr-mgmt-protocol` | Our `/mgmt/v1` types: version, update, pairing with our L-PFR (ADR-0015) |
| `pfr-client` | L-PFR / V-PFR API, RequestId recovery |
| `sync-protocol` | Push/pull types, shared with the backend |
| `sync-client` | Outbox push, delta pull, scheduling, backoff |
| `escpos` | Receipt bytes, QR code |
| `pos-core` | The public API: commands, queries, events |
| `pos-ffi` | UniFFI bindings for Kotlin |

The UIs only render view models returned by `pos-core` and send commands. They contain
no SQL and no business rules. The same crates are compiled per target (Windows, Linux,
Android `arm64-v8a` / `armeabi-v7a`).

## Consequences

- A fix in the core fixes every platform at once.
- All important logic is tested with `cargo test`, without a device.
- `pos-domain` and `sync-protocol` are shared with the backend, so the protocol cannot drift.
- Low memory use and no GC pauses on weak devices.
- Costs: slower compiles, a Rust learning curve, and a one-time cross-compilation setup
  (`cargo-ndk`, UniFFI in Gradle).

## Alternatives considered

- **Kotlin Multiplatform**: one language for core and UI, but no reuse of the Rust backend crates.
- **TypeScript everywhere**: fastest to develop, but a WebView on mobile and the highest memory use.
- **.NET + Avalonia**: mature and easy to hire for, but a new stack for the team.
