# ADR-0003: Separate UIs: Tauri + React on desktop, Kotlin + Compose Multiplatform on mobile

- Status: Accepted 2026-12-24, amended 2026-12-30 (ADR-0042: the React UI first, also on Android; the Kotlin UI later)
- Date: 2026-11-29

## Context

Most users will be on tablets, and some on phones. The mobile UI must be fast. Android POS
devices are often cheap terminals where a WebView UI can lag, and Android hardware
(Bluetooth, vendor printer SDKs, camera) is reached through Java/Kotlin APIs. iOS tablets
are not a target now, but the mobile UI should not need a rewrite if they become one.
The desktop needs a wide, keyboard-driven layout with peripherals. Because all logic is in
the Rust core (ADR-0002), the UI layer is thin.

## Decision

- **The UIs are separate apps.** They talk to the ESIR core, a background service, over the
  operating system's local channel with `esir-api` messages (ADR-0020). They are not
  certified and are updated at any time.
- **Desktop (Windows, Linux):** Tauri 2 + React + TypeScript. The Tauri app's Rust part
  holds the connection to the ESIR core (`esir-client`).
- **Mobile (phones and tablets):** Kotlin + Compose Multiplatform.
  - Android first. The app binds to the ESIR core's service over Binder (ADR-0020).
  - The UI is written iOS-ready:
    - Shared screens use no Android-only APIs.
    - Platform code in the UI (camera, keyboard scanners) sits behind `expect`/`actual`.
      Bluetooth and USB devices belong to the ESIR core's app (ADR-0020).
  - Layouts adapt to tablet and phone sizes.
- Both UIs render the same view models and errors from `esir-api`, and cover the same list
  of functions. Shared design tokens (colors, spacing, fonts) and translations come from one
  source.
- **Numbers are entered on our own keypad, never the system keyboard.** The register screen
  and its dialogs always show our numeric keypad, so a numeric field (quantity, price,
  discount, payment amount) is a display of a value, not a text input. Tapping it only
  selects it, and the value changes only through the keypad.
  - Desktop: a `<button>`, not an `<input>`. If a real input is ever needed, it gets
    `inputMode="none"`, not `readOnly`, which would also block hardware typing.
  - Android: a clickable `Text`, not a `TextField`.
  - Hardware keyboards and USB keypads still work. One key handler on the screen or dialog
    accepts only digits, the decimal comma, Backspace, Enter (confirm) and Esc (cancel), and
    sends them through the same code as the on-screen keypad.
  - **Exception: a screen without our keypad uses the native field** (user's decision,
    2026-12-06). The Avansi menu (ADR-0029) has no keypad, so **Iznos uplate** in Nova uplata
    is a native text field with the system's decimal keyboard (`inputmode="decimal"` on the
    PC, a numeric `TextField` on Android), and so are the buyer's account number and the
    document number (ADR-0025). The ESIR core checks the value the same way as from the
    keypad. A screen with the keypad never adds a native numeric field.
- **Under review:** ADR-0020 spike 3 compares one Kotlin UI for everything and one web UI for
  everything (updated over the air). Its result decides whether this ADR stays or is
  superseded.

## Consequences

- Native performance on Android.
- The same mobile UI can later run on iOS tablets (ADR-0004).
- Each platform gets the right UX: touch-first on mobile, wide and keyboard-driven on desktop.
- Two UI codebases: every screen is built twice, so the team needs React and Kotlin skills.
- The desktop UI reuses React experience from the repair-shop project.
- To check in Phase 0: Tauri rendering on the target Linux distribution (WebKitGTK).

## Alternatives considered

- **One Tauri + React UI for desktop and Android**: one UI, but a WebView on cheap Android devices.
- **Compose Multiplatform everywhere**: one native UI, but a JVM on desktop and no React reuse.
- **Slint (UI in Rust)**: native and light, but a small ecosystem and a younger Android port.

## Amendment 2026-12-30: the React UI first (ADR-0042)

- The two UIs are not built at the same time. The React UI is built and tested first, and
  until the Kotlin UI exists it also runs on Android through Tauri's Android target.
- The Kotlin + Compose UI is a later port of the finished screens. The end state of this ADR
  stays.
