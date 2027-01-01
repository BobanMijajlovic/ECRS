# ADR-0042: The React UI first, also on Android; the Kotlin UI later. Testing the database at full size

- Status: Accepted
- Date: 2026-12-30
- Amends: ADR-0003 (two UIs: the order, and what runs on Android meanwhile), ADR-0041
  (testing the Android app: the first build, layers 2–4), ADR-0020 (spike 3)

## Context

- ADR-0003 asks for two UIs: React in Tauri on the desktop, Kotlin + Compose on Android.
  Building both at once means every screen, and every change to it, is made twice while the
  screens are still changing.
- ADR-0041 took the Android till as the first build, with its own tools per layer (Compose
  Preview, Roborazzi, Maestro).
- The React UI is faster to build and to test (Playwright), and Tauri 2 can run the same
  React UI on Android in a WebView. It is slower there than a native UI.
- The till's database is a SQLite file (ADR-0005), not a server, so there is nothing to
  start in Docker. The open question was how to test it with a full database, and on
  Android.

## Decision

### The order of the UIs

- **One UI is built first: React in Tauri.** Every screen is finished and tested there
  before any Kotlin screen is written.
- **Until the Kotlin UI exists, the same React UI runs on Android** through Tauri's Android
  target. That it is slower is accepted.
- **The Kotlin + Compose UI comes later, as a port** of screens that are already finished
  and tested. ADR-0003's end state stays: two UIs.
- **Measured early on the weakest target Android device:** the React UI's speed, memory and
  start time. If it is good enough, the port may not be needed; that would be a new ADR.
  This is what is left of ADR-0020's spike 3.
- **Three rules that keep the port cheap:**
  - **The UI is thin.** React only shows the state the core sends and sends commands
    (`esir-api`). Kotlin will later send the same commands, so only the view is rewritten.
  - **Devices stay out of React.** The printer, the card reader and the scanner go through
    the ESIR core and its small Kotlin transports (ADR-0008). They are written once and stay
    the same under either UI.
  - **The scenarios are the source of the UI tests.** The Playwright code does not move to
    Compose. The scenarios of `doc/testovi` and the core's tests do.

### Testing the UI

- **Layer 1 of ADR-0041 stays:** all till logic is tested with `cargo test` on the Rust
  core. As much as possible is covered here, because these tests hold for both UIs.
- **The scenarios of `doc/testovi` run in Playwright** on the React UI, with `pfr-sim`.
- **Layers 2–4 of ADR-0041 (Compose Preview, Roborazzi, Maestro) wait for the Kotlin UI.**
  Then the same scenarios are written again in Maestro.
- **Stays from ADR-0041:** the 1024×768 profile, the full-screen app, `pfr-sim`, and what
  only a real device shows.

### Testing the database at full size

- **On the PC, nearly everything.** The same Rust core builds for the PC and for Android,
  and SQLite is compiled into it (`bundled-sqlcipher`, ADR-0040), never the system's. So
  the version and the query planner are the same everywhere, and a query plan
  (`EXPLAIN QUERY PLAN`) seen on the PC holds on the device.
- **A generator fills a database to the ceiling** of [DATABASE.md](../DATABASE.md): 1000
  receipts a day for two years, and a large article list.
  - It is a small Rust program with a fixed seed, so every run gives the same database.
  - It writes through the same core functions as a real sale, not with hand-written
    `INSERT`s.
  - On that file we check query plans, the file's size and the migrations.
- **On a real device, only speed.** The same generated file is copied to the weakest target
  device (`adb push`) and the same measurements run through the core:
  - writing one receipt (the transaction and its `fsync`)
  - a cold search for an article
  - the daily report
  - opening the database
  - a migration on the full database
- **Not the emulator for speed.** It uses the PC's disk, so its numbers are too good.
- **Looking at a database from a device:** the file is pulled from a debug build
  (`adb exec-out run-as <package> cat …/esir.db`) together with its `-wal` file, and opened
  on the PC. Android Studio's Database Inspector does not see a database opened from Rust.

## Consequences

- A screen is designed, built and changed once while it is still changing.
- The till can be shown and tried on Android before any Kotlin UI exists.
- The React UI on Android needs a way to the ESIR core's service (Binder, ADR-0020): a small
  Kotlin plugin of the Tauri app that passes the JSON. It is thrown away with the port.
- Every UI test is written twice in the end: Playwright now, Maestro after the port.
- The generator and the measurements are code to keep working as the schema changes.
- Open: how Playwright reaches the real core (the React UI in a browser with a bridge to the
  core, or the Tauri window itself).

## Alternatives considered

- **Both UIs from the start (ADR-0003 as written):** every unfinished screen is made twice.
- **The Android Kotlin UI first (ADR-0041 as written):** slower to build and to test, and
  the desktop till waits.
- **A plain web app in the browser, without Tauri:** the core would have to run as WASM and
  SQLite on the browser's storage, so it would test neither the desktop nor the Android
  database.
- **React on Android for good, decided now:** not decided before the WebView is measured on
  the weakest device.
