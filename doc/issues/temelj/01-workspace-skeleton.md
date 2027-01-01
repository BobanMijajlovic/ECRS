# chore(workspace): Rust workspace and the Android shell

- Status: approved by the user, 2026-12-29; not yet on GitHub (no repository yet)
- Area: Temelj
- Depends on: none

## Goal

An empty project that builds: the Rust workspace of ADR-0002, a Compose app for Android that
carries the core's native library, and the emulator profile every later screen is checked on.

## Acceptance criteria

- A Cargo workspace with the crates of ADR-0002 (as amended 2026-12-29), empty, with the
  libraries of ADR-0040.
- An Android project (Kotlin, Compose) with one empty screen, full screen (status and
  navigation bars hidden), landscape only.
- The Gradle build runs `cargo-ndk` for `arm64-v8a` and packs the library into the APK.
- The emulator profile of ADR-0041 (`ECRS_Kasa_1024x768`): 1024×768, 160 dpi, landscape.
  The app starts on it and reports a 1024×768 dp window.
- One Compose Preview and one screenshot test (Roborazzi) with the same three values.
- CI: `cargo build`, `cargo test`, `cargo clippy`, the Android debug build.
- A README section: what to install and the one command that builds and starts the app.

## Out of scope

- The Windows shell (Tauri) and `armeabi-v7a`.
- The L-PFR APK.

## ADR

0002, 0003, 0014, 0020, 0031, 0040, 0041
