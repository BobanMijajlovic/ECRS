# ADR-0010: Distribution outside Google Play

- Status: Accepted 2026-12-24
- Date: 2026-11-29

## Context

The Android app cannot be published on Google Play. Installation must be simple, and
updates must be delivered remotely.

## Decision

- **Android:**
  - First install: an APK downloaded from our site, with installs from unknown sources allowed once.
  - Updates: the app checks a version manifest on our server, downloads the APK and installs it
    with `PackageInstaller`. The user confirms with one tap.
  - Company-owned devices can get silent updates through Headwind MDM (self-hosted)
    in device-owner mode.
- **Desktop:**
  - Windows: an NSIS / MSI installer, code-signed.
  - Linux: AppImage and/or `.deb`.
  - Updates: the Tauri updater, from our own server.
- **Releases:**
  - Release channels (`stable`, `beta`), and a version that can be pinned per customer.
  - The server records the app version reported by each device.

## Consequences

- There are no over-the-air UI updates: every Android change ships as a new APK.
- **Google developer verification:**
  - It is enforced since 30 Sep 2026 in Brazil, Indonesia, Singapore and Thailand. The
    global rollout starts in January 2027, so it reaches Serbia during 2027.
  - It blocks unverified apps on certified devices.
  - We cannot get verified, so the Android path changes:
    - **Main path:** Headwind MDM (self-hosted) in device-owner mode installs and updates the
      ESIR and the L-PFR. Apps installed by a device policy controller are exempt
      indefinitely. Each tablet is provisioned once: factory reset, then our QR code.
    - **Devices without Google Play** (uncertified POS terminals) appear to be outside the
      rule, but no source confirms it. Check each terminal model.
    - **ADB install** is exempt, but only useful for a technician's first install.
    - We don't rely on the "advanced flow" (unverified installs after extra warnings and a
      24-hour wait). It is too hard for shop owners.
  - The APK from our site plus `PackageInstaller` stays only for uncertified devices.
- iOS, if added (ADR-0004), cannot be sideloaded. It needs the App Store, Apple Business
  Manager (custom apps) or an enterprise account.
- The L-PFR is a separate product with its own installer and update channel (ADR-0015).
- PURS approves the ESIR by version: any change to how the receipt looks needs a new approval.
  Releases with fiscal impact must be tracked, and silent updates must not ship an
  unapproved version.
