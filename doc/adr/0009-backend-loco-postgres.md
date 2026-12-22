# ADR-0009: Backend in Rust Loco with PostgreSQL

- Status: Accepted
- Date: 2026-11-29

## Context

The team already runs a Rust Loco backend in the repair-shop project, with reusable crates
(`platform-crypto`, `platform-messaging`). A Rust backend can share `pos-domain` and
`sync-protocol` with the clients (ADR-0002).

## Decision

- **Backend:** Rust + Loco, PostgreSQL as the source of truth.
- **Endpoints:**
  - `/api/v1/admin` for the back office
  - `/api/v1/sync` for POS devices
  - `/r/{token}` for public e-receipt links
- **Workers:** PDFs (typst), notifications, backups.
- **Storage and messaging:**
  - object storage (S3-compatible) for PDFs, backups and update files
  - Redis optional at the start
  - Infobip / Akton / SMTP for SMS, Viber and email
- **Back office:** a React web app, online only.
- **Reuse from the repair project:** the shared crates are a git dependency pinned to a tag, not copied.

## Consequences

- One language on the server and in the client core.
- A known stack, already in production in the repair project.
- The shared crates need their own release discipline (tags, changelog).
