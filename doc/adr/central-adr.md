# ECRS layers: one-page overview

Draft. Details are in the linked ADRs.

```
 ┌─────────────────────────────┐   ┌─────────────────────────────┐
 │ DESKTOP UI  (Windows, Linux)│   │ MOBILE UI  (tablets, phones)│
 │ Tauri 2 + React + TS        │   │ Kotlin + Compose MP         │
 │ + ESIR Plus                 │   │ + ESIR Plus                 │
 └──────────────┬──────────────┘   └──────────────┬──────────────┘
                │                                 │
                │ local channel, esir-api         │
                │ pipe · socket · Binder          │
 ┌──────────────▼─────────────────────────────────▼───────────────┐
 │ ESIR CORE  (Rust, background service, no UI)    CERTIFIED      │
 │ pos-domain · pos-store · sync-client · escpos · devices        │
 │ pfr-client · licenses · esir-api                               │
 └──────┬──────────────────┬──────────────────────────────┬───────┘
        │ bytes            │ HTTP /api/v3                 │ HTTPS
        ▼                  │ (pfr-protocol)               ▼
 ┌─────────────┐           │                   ┌──────────────────────┐
 │ printers,   │           │                   │ BACKEND              │
 │ drawer,     │           │                   │ Rust Loco + Postgres │
 │ displays    │           │                   │ back office,         │
 └─────────────┘           │                   │ ESIR Plus, licenses  │
                           │                   └──────────────────────┘
        ┌──────────────────┴──────────────────┐
        ▼                                     ▼
 ┌─────────────────────────────┐   ┌──────────────────────┐
 │ L-PFR  (Rust, background)   │   │ V-PFR (TaxCore cloud)│
 │ CERTIFIED · own license     │   │ optional             │
 │ ours, or third-party        │   └──────────┬───────────┘
 │ + L-PFR Monitor (free app)  │              │
 └──────────────┬──────────────┘              │
                │ HTTPS                       │
                ▼                             ▼
         ┌──────────────────────────────────────────┐
         │ SUF / TaxCore  (Tax Administration)      │
         └──────────────────────────────────────────┘
```

| Layer | Rule | ADR |
|---|---|---|
| UI | Separate apps, always. For PURS part of the approved ESIR, re-approved only for a release that changes a fiscal function or the receipt (§7.9). Updated without touching the ESIR core. No logic, no SQL. Desktop and mobile UIs with the same functions | [0003](0003-separate-desktop-and-android-ui.md), [0004](0004-android-only-mobile.md), [0020](0020-five-parts.md) |
| Payment screen | Naplata is a mode of the sale screen. Amount on the keypad, then the method (empty or 0 = remaining). The payment keys are on the keypad (2026-12-08): the PLU key becomes GOTOVINA, KARTICA above it, OSTALO beside KARTICA opens a modal with INSTANT, ČEK, PRENOS, VAUČER, DRUGO, KORPORATIVNA, BEZ NAKNADE; no quick cash. The left side keeps the buyer card (`Račun`, `Avans`, `Predračun`; `DODAJ KUPCA` / `IZMENI`) and one card: the totals block, payments, Preostalo/Kusur, ŠTAMPAJ RAČUN in its footer, grey until fully paid, then dark green. Since 2026-12-26: no total card on top; the totals block (`UKUPNO RSD`, with a discount also `Ukupno` and `Popust`) is at the bottom of the items and on top of the payment card and opens `Popust na račun`; the buyer form and the document data forms are windows over the dimmed screen; Avans and Predračun work the same as Račun | [0021](0021-payment-screen.md) |
| Quick-select tiles | The shop sets up groups of tiles on the till (Artikli, tab Brzi izbor), on the web later; groups can be hidden (seasonal) instead of deleted; deleting asks in a dialog; ordered lists, tile 1 top left, columns follow the screen; every tile the same size. Per tile: product, one of 5 templates, palette colour, font colour, image (our library or limited uploads). Price the largest text. Synced to tills, works offline | [0022](0022-quick-select-tiles.md) |
| Cashiers and login | Shop setting on/off, one toggle in the Kasiri list header, off by default; turning it on or off asks for the PIN of any active Menadžer (2027-01-02), so at least one must exist (off = no cashiers at all: everyone opens every screen, Kasiri stays in the menu but shows only the switch, no cashiers (2027-01-02), no cashier on receipts, nothing logged). The cashier "Menadžer", level Menadžer, PIN 1111 always exists (warning until the PIN is changed); a forgotten PIN is reset by a Menadžer on the web. Only the sale screen asks for login: 4-digit PIN (a number 0 to 9999 in the table, always 4 digits on the screen), unique in the shop, seen only by its cashier and a Menadžer (2027-01-02), the 4th digit logs in; another PIN takes over the till. Levels Menadžer and Kasir (more later): a Menadžer sees and changes all cashiers on Kasiri and gives the level to others, but not their own level or status; a Kasir sees only themselves in the same cashier form (menu Kasiri), read only except their own PIN; Kasiri is two screens, the list and the form; an inactive cashier's PIN stays taken, and a PIN clash after offline sync goes to the change that synced first; for now levels differ only in cashiers. No cashier ID on the till (internal key only); the name on the receipt is required, at most 16 characters. Every receipt stores the cashier; every login and logout (time, till, how it ended), and every change of the setting, is stored and synced. A cashier deactivated while logged in works until logout (no automatic logout; the status button turns red and says why), and an open receipt is kept as a held one at logout (2027-01-01). No cashier reports on the till: "Rad kasira" is on the web, with a period, one or more cashiers, and receipts made while login was off as "Bez kasira" | [0023](0023-cashier-pin-login.md), [0020](0020-five-parts.md) |
| Reports | Izveštaji tabs: Finansijski (per tax rate, per payment type, per day), Presek stanja. Rad kasira and Artikli are on the web (ADR-0023). No report is required by law. Period today (default) to from–to; only this till's receipts. Since 2026-12-27: Dnevni izveštaj closes the state (from the previous one until now, saved, printable again, no number, never forced) and Presek stanja shows the same without closing; both list every tax label (unused ones as 0,00), tax per label and the seven payment types as Promet · Avans · Ukupno. Not fiscal documents | [0024](0024-sales-reports-and-day-closing.md) |
| Refunds (Povraćaj) | Always from the original receipt (journal, QR scan, PFR number). Reason first: Vraćanje robe (ПР), Zamena robe (ПР + new ПП), Greška na računu (ПР with own PIB, whole receipt). Lines, prices and tax labels only from the original; partial returns up to the quantity left; buyer ID required; money back only to the original's payment types (cashier picks which goes first when there are several); cash → КР for the buyer's signature. Cashier only with the manager's permission | [0025](0025-refunds-returns-and-exchanges.md) |
| Guarded input and messages | Prevent wrong input instead of reporting it: dates from the first receipt to today; a receipt's type never edited (copy = original's type, refund only through Povraćaj); each field accepts only its format (barcode digits only); Esc closes only the top dialog, never the receipt; card PIN only in RAM, asked once per start; search by any part of the name, barcode or code, ignoring case and č/c, Latin/Cyrillic; keypad on the right; every error in Serbian with what to do; the system keyboard follows the field (numeric for digits only), and a dialog moves above it | [0026](0026-guarded-input-and-plain-messages.md) |
| Receipt lines and payments | The same article entered again is added to its existing line (same article, unit price, discount and tax label; otherwise a separate line); the line keeps its place and is highlighted. Payments are not merged (2026-12-27): every payment is its own row, on the receipt and to the PFR, also a second one of the same type; change comes from all the cash together. Lines are merged in the ESIR core | [0027](0027-one-line-per-article-one-payment-per-type.md) |
| Changing the card | A Kartica page: the card's data and expiry, what was sent to PURS and to our server, earlier cards. Warnings from 45 days before expiry. Before a change: send everything to PURS, finish the audit on the old card, empty the outbox, then the new card online until its tax rates arrive. The old card's packages keep going to SUF (10 П22). `receipts.signed_by` and a `secure_elements` table | [0028](0028-changing-the-card.md) |
| Money back | A general rule: money goes out (change, ПР, exchange, wrong receipt, АР povraćaj) only in the payment types it came in on the original, never more per type than is left. Another type only through the exception `Drugi način plaćanja…`: a reason, and per a setting the manager's separate 6-digit exception PIN (default), no PIN (owner at the till) or not allowed; audit log and its own presek line. One check in the ESIR core (`REFUND_PAYMENT_TYPE_NOT_PAID`); the UI offers only possible choices | [0030](0030-money-goes-back-the-way-it-came.md) |
| Other laws | A general rule (user, 2026-12-26): the till enforces only what the fiscalization rules ask of a till (law, Pravilnik, guide, TaxCore). Laws that bind the seller in trade (for example Zakon o duvanu on tobacco prices, the VAT treatment of a 100% discount) are not enforced: the till never blocks; at most it warns, and the user manual describes them. Like a car that reads the signs and warns about speeding but does not slow down. Discounts get no warning at all (ADR-0012) | [0012](0012-money-and-tax.md) |
| Screen sizes | Three desktop layouts by the CSS viewport: Veliki ≥ 1920×1080, Srednji ≥ 1280×768 (designed at 1366×768), Mali ≥ 1024×768; extra height to the receipt list and payments. Worked on since 2026-12-09: only 15″ 1024×768 (Mali); the Srednji and Veliki boards stay on the canvas, not kept up to date (ADR-0031 amendment 2026-12-21); the phone set aside; nothing below 1024×768 or in portrait. Follows the system scaling, full screen; touch, mouse, keyboard, scanners; 48×48 px minimum | [0031](0031-screen-sizes-and-scaling.md) |
| ESIR core | All logic in Rust, the same on every platform. Certified, runs as a background service with no UI | [0002](0002-shared-rust-core.md), [0012](0012-money-and-tax.md), [0013](0013-catalog-multiple-barcodes.md) |
| Local data & sync | Works offline for days; syncs with the backend | [0005](0005-local-first-sqlite.md), [0006](0006-sync-outbox-and-delta-pull.md), [0007](0007-online-only-features-via-api.md) |
| Devices | Rust drives devices; the platform only passes bytes. ESC/POS for thermal printers; Serbian letters through code pages 1251/1250, or drawn as images; QR drawn as an image; printer profiles as data; a test print the manager confirms | [0008](0008-device-protocols-in-rust.md) |
| PFR boundary | The official `/api/v3` protocol, plus our `/mgmt/v1` (version, update, pairing) for our L-PFR only | [0011](0011-pfr-integration.md), [0015](0015-esir-and-lpfr-as-separate-products.md) |
| Sending a document | One `pfr_requests` row per attempt, committed before sending; only a PFR response decides; checks by `RequestId` are retried, sends are not | [0011](0011-pfr-integration.md) |
| L-PFR | Separate product with its own approval; rarely changes | [0015](0015-esir-and-lpfr-as-separate-products.md) |
| L-PFR testing | Fully testable on its own: SE simulator, `suf-sim` (simulated tax server), `lpfr-tester`, sandbox, SDC-Analyzer | [0017](0017-lpfr-independent-testing.md) |
| Installation | One installer puts on the L-PFR, L-PFR Monitor, the ESIR core and our UI together, pairs them, and opens First start, where the PIB and one code activate both. Choices: register with L-PFR, register only, L-PFR only | [0020](0020-five-parts.md) |
| L-PFR updates | The L-PFR checks `<OUR_WEB>/<path>/lpfr/version` itself, downloads and verifies in the background, installs after the manager accepts, and always keeps the previous version for rollback. It works only with a license bound to the company's tax ID plus the device | [0015](0015-esir-and-lpfr-as-separate-products.md) |
| Backend | Central data, back office | [0009](0009-backend-loco-postgres.md) |
| Shipping | No Google Play; self-updates | [0010](0010-distribution-outside-google-play.md), [0014](0014-monorepo-and-workflow.md) |
| L-PFR update service | Our own URLs, only for the L-PFR and only for activated devices; approved versions only; temporary download links; updates signed in CI, licenses in a KMS | [0016](0016-update-server-and-release-storage.md) |
| Licenses (L-PFR and ESIR) | One license system for both products, three products (L-PFR, ESIR, ESIR + L-PFR as one package license). The license lives on our server, bound to the PIB; the service partner gets a one-time key per device on the portal and types it once; the device renews a 14-day signed file every 12 hours with a rotating token; trial without payment, 1/3/6/12 months from the activation day, 10 days to pay, suspension; nothing read from the device, no TPM (amended 2026-12-20/21) | [0018](0018-licenses-and-payments.md) |
| ESIR Plus | One Rust library for every extra function, inside the ESIR app next to the UI. Its tables are in `plus.db`, owned by the ESIR core and reached through a restricted SQL gateway. Its own license with one plan (ESIR Plus - Start, Pro, Biznis). The certified ESIR core knows nothing about its functions | [0019](0019-esir-plus.md) |
| Five parts | L-PFR (certified), L-PFR Monitor (free), ESIR core (certified, background service, no UI, owns all ESIR data), ESIR app = UI + ESIR Plus (separate, updated any time, re-approved only for fiscal changes). They talk over OS local channels (named pipe, Unix socket, Binder) with `esir-api` messages; one print queue in the ESIR core | [0020](0020-five-parts.md) |
