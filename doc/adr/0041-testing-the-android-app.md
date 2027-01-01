# ADR-0041: Testing the Android app: five layers, the emulator first

- Status: Accepted, amended 2026-12-30 (ADR-0042: the first build is the React UI; layers 2–4 wait for the Kotlin UI)
- Date: 2026-12-29
- Refines: ADR-0003 (two UIs), ADR-0020 (five parts), ADR-0031 (screen sizes)

## Context

- The first build is the Android till, and the work is mostly on how the screens look.
- There is no target device yet, no card, no tax server and no L-PFR. Printing and external
  devices are left for later.
- The screens are drawn at one size: Mali, 15″ 1024×768 (ADR-0031).
- A screen only shows the state the core sends (`session.snapshot`, then events), so any
  screen can be shown with a made-up state, without the core.

## Decision

- **Five layers, from the fastest to the slowest:**

  | # | What is tested | With | Runs on |
  |---|---|---|---|
  | 1 | All till logic: cart, totals, the receipt flow | `cargo test` on the Rust core | the PC, no Android |
  | 2 | The look of one screen | Compose Preview with a given state | Android Studio, no emulator |
  | 3 | That the look doesn't break | Screenshot tests (Roborazzi) | the PC, no emulator |
  | 4 | The whole app, the scenarios of `doc/testovi` | the emulator + `pfr-sim` + Maestro | the emulator |
  | 5 | What the emulator can't show | a real device | a tablet or POS terminal |

- **One profile everywhere** (the emulator `ECRS_Kasa_1024x768`, Compose Preview, screenshot
  tests):
  - 1024×768 pixels, landscape, 15″
  - 160 dpi, so Android sees 1024×768 dp and one pixel on the board is one dp
- **The app is full screen:** Android's status and navigation bars are hidden. With them, a
  screen drawn to fit 768 without scrolling would not fit.
- **`pfr-sim`, our fake PFR, replaces the Prism mock** (ADR-0011, ADR-0017):
  - a small Rust program with the same `/api/v3`: tax rates from `/status`, a confirmed
    receipt with calculated tax, journal text and a verification URL from `/invoices`
  - it keeps state (counters, `RequestId`) and can play errors on demand
  - it runs on the PC: the emulator reaches it on `10.0.2.2:7711`; a real device over USB
    through `adb reverse`, as `127.0.0.1:7711`
  - no card, no audit packages, no tax server; its receipts say they are not fiscal
- **The core runs inside the APK on the emulator,** in the `:esir` process, as in production
  (ADR-0020, amendment 2026-12-29).
- **Only the emulator for now.** A real device is added later, for:
  - whether Android stops the core with the screen off, and whether it returns after a
    restart
  - speed and memory on the weakest device
  - whether the buttons are big enough under a finger
  - the density the device reports (the app sets it, ADR-0031)

## Consequences

- Most of the work on looks needs neither the emulator nor the core.
- A screenshot from a test can be compared with the board directly.
- The tests of layers 2–4 are written per screen, when the user asks for them.
- What only a device shows stays unknown until one is bought; nothing in the screens depends
  on it.

## Alternatives considered

- **Prism:** returns the same example every time, with no tax calculation and no state.
- **Waiting for our L-PFR:** it needs the card and tax-server simulators first.
- **Instrumented Compose tests for the scenarios:** tied to the code of each screen; Maestro
  drives the app as a user does, in steps that follow the written scenarios.
- **A real device from the first day:** nothing in the first build needs it.

## Amendment 2026-12-30: the first build is the React UI (ADR-0042)

- The first build is the React UI in Tauri, not the Android Kotlin till. Its scenarios run in
  Playwright.
- Layers 2–4 (Compose Preview, Roborazzi, Maestro) wait for the Kotlin UI.
- Layer 1, the 1024×768 profile, the full-screen app, `pfr-sim` and the list of what only a
  real device shows stay as written.
