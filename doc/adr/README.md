# Architecture Decision Records

Each file records one decision: why we made it, what we chose, and what it costs us.
An accepted ADR is never edited to change its decision. A new ADR supersedes it, and
the old one's status is set to `Superseded by ADR-NNNN`.

One-page picture of all layers: [central-adr.md](central-adr.md).
Open items left for later planning: [../PLANNING.md](../PLANNING.md).

| ADR | Title | Status |
|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-shared-rust-core.md) | All business logic in a shared Rust core | Accepted, partly superseded by 0020 |
| [0003](0003-separate-desktop-and-android-ui.md) | Separate UIs: Tauri + React on desktop, Kotlin + Compose Multiplatform on mobile | Proposed |
| [0004](0004-android-only-mobile.md) | Android first on mobile, iOS possible later | Proposed |
| [0005](0005-local-first-sqlite.md) | Local-first storage in encrypted SQLite | Accepted |
| [0006](0006-sync-outbox-and-delta-pull.md) | Sync with transactional outbox and versioned delta pull | Accepted, amended 2026-12-04 |
| [0007](0007-online-only-features-via-api.md) | Central-data features call the API directly | Accepted |
| [0008](0008-device-protocols-in-rust.md) | Device protocols in Rust, Kotlin only as transport | Accepted, amended 2026-12-01 |
| [0009](0009-backend-loco-postgres.md) | Backend in Rust Loco with PostgreSQL | Accepted |
| [0010](0010-distribution-outside-google-play.md) | Distribution outside Google Play | Proposed |
| [0011](0011-pfr-integration.md) | PFR integration: the L-PFR and the V-PFR, both supported | Accepted, amended 2026-11-30, 2026-12-06, 2026-12-16, 2026-12-17 |
| [0012](0012-money-and-tax.md) | Money as decimals, taxes only from the PFR | Accepted, amended 2026-12-02 |
| [0013](0013-catalog-multiple-barcodes.md) | Catalog items can have many barcodes (one since 2026-12-11) | Accepted, amended 2026-12-04, 2026-12-11 |
| [0014](0014-monorepo-and-workflow.md) | Monorepo, trunk-based development, GitHub Issues | Accepted |
| [0015](0015-esir-and-lpfr-as-separate-products.md) | ESIR and L-PFR as separate products, connected only through the PFR protocol | Proposed, amended 2026-12-17 |
| [0016](0016-update-server-and-release-storage.md) | Our own update service for the L-PFR | Proposed |
| [0017](0017-lpfr-independent-testing.md) | The L-PFR is fully testable on its own | Proposed |
| [0018](0018-licenses-and-payments.md) | Licenses and payments (L-PFR and ESIR) | Proposed |
| [0019](0019-esir-plus.md) | ESIR Plus: one part for every extra function | Proposed |
| [0020](0020-five-parts.md) | Five parts: L-PFR, L-PFR Monitor, ESIR core, UI, ESIR Plus | Proposed |
| [0021](0021-payment-screen.md) | Payment screen: amount on the keypad, then the payment method | Proposed |
| [0022](0022-quick-select-tiles.md) | Quick-select tiles: groups, tiles and tile templates | Proposed |
| [0023](0023-cashier-pin-login.md) | Cashiers: PIN login on the sale screen, to know who sold what | Proposed |
| [0024](0024-sales-reports-and-day-closing.md) | Sales reports and closing the day | Proposed |
| [0025](0025-refunds-returns-and-exchanges.md) | Refunds, returns and exchanges (Povraćaj) | Proposed |
| [0026](0026-guarded-input-and-plain-messages.md) | Guarded input, plain messages, keypad on the right | Proposed |
| [0027](0027-one-line-per-article-one-payment-per-type.md) | One line per article, one payment per type | Proposed |
| [0028](0028-changing-the-card.md) | Changing the card: the Kartica page, what is sent, steps before the change | Proposed |
| [0029](0029-advances.md) | Advances (Avans): the chain, issuing, closing and partial delivery | Proposed |
| [0030](0030-money-goes-back-the-way-it-came.md) | Money goes back the way it came: only the original's payment types; another only by exception (reason, manager's exception PIN, a setting) | Proposed |
| [0031](0031-screen-sizes-and-scaling.md) | Screen sizes: three layouts chosen by the CSS viewport, not by inches | Proposed, amended 2026-12-21 (only Mali worked on) |
| [0032](0032-proforma.md) | Proforma (Predračun): issuing, the Predračuni list, turning it into a receipt or an advance | Proposed |
| [0033](0033-racuni-finding-a-receipt.md) | Računi: a screen for finding a receipt | Proposed |
| [0034](0034-articles-screen.md) | Artikli: the article list, the article form, categories and units | Accepted |
| [0035](0035-article-import-export.md) | Importing and exporting the article list (CSV) | Accepted |
| [0036](0036-scales.md) | Scales: weighed articles and scale labels (barcodes 20–29) | Accepted |
| [0037](0037-card-pin.md) | The card PIN: when it is asked, where it lives, the PIN screen | Accepted, amended 2026-12-16, 2026-12-17 |
| [0038](0038-training-mode.md) | Training mode (Obuka): the first days of a till, once per firm | Accepted |

## Template

```md
# ADR-NNNN: Title

- Status: Proposed | Accepted | Superseded by ADR-NNNN
- Date: YYYY-MM-DD

## Context
## Decision
## Consequences
## Alternatives considered
```
OK