# ADR-0004: Android first on mobile, iOS possible later

- Status: Accepted 2026-12-24
- Date: 2026-11-29

## Context

Mobile means phones and tablets, and most users will be on tablets. POS terminals
(Sunmi, iMin, PAX, Telpo) run Android. The app is distributed outside the app stores
(ADR-0010). iOS is not our target group, but we don't want to block it.

## Decision

- Android phones and tablets are the only supported mobile platform for now.
- The mobile UI is Compose Multiplatform (ADR-0003), so iOS can be added later from the
  same Kotlin UI and the same Rust core, without a rewrite.
- Before iOS is committed to, a spike must prove the Rust → Kotlin/Native bridge on iOS.
  UniFFI does not officially support Kotlin/Native. The candidates are Gobley (a third-party
  UniFFI plugin for Kotlin Multiplatform) or a C header with cinterop.

## Consequences

- One mobile UI and one mobile build pipeline today.
- Limits on iOS, if it is added:
  - Bluetooth printers: BLE only. Bluetooth Classic (SPP) needs Apple's MFi program
    (ADR-0008). Use BLE or network (LAN) printers.
  - Distribution: no sideloading. The App Store, Apple Business Manager (custom apps) or
    an enterprise account (ADR-0010).
  - Vendor POS SDKs (Sunmi, iMin) are Android-only.
