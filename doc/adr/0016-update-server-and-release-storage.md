# ADR-0016: Our own update service for the L-PFR

- Status: Accepted 2026-12-24
- Date: 2026-11-29

## Context

The L-PFR ships on Android, Windows and Linux, outside the app stores (ADR-0010). It is a
separate product with its own approval (ADR-0015). It changes rarely, and every version may
reach devices only after PURS approval. Stores must be able to get a version step by step
(pilot first) or stay on an older one.

The ESIR is not covered here. It updates often, through its own mechanism (ADR-0010:
Tauri updater on desktop, in-app updater on Android). Keeping the L-PFR's update path
separate means a frequent ESIR release can never deliver an L-PFR change.

The PURS guide v1.17 sets no rule on where updates are hosted or how they are delivered.
TaxCore commands (`SetTaxRates`, `SetTimeServerUrl`, `SetVerificationUrl`,
`ForwardProofOfAudit`, `SetTaxCoreConfiguration`, `ForwardSecureElementDirective`) carry no
software. The rules are about which version may run:

- A change to functionality or to how the receipt looks must be reported on the vendor
  portal and needs a new technical review and re-approval (§7.9, p. 38; §7.1, p. 16).
- PURS checks that the model in use matches the approved model (§7.10, p. 38).
- PURS revokes the approval if the vendor doesn't adapt to a change in the law or the guide
  within the given deadline (§7.10, p. 38; §2, p. 9).
- Open: whether a fix that changes neither functionality nor the receipt needs
  re-approval. Confirm with PURS.

## Decision

- **Our own L-PFR URLs, on our own website.** `<OUR_WEB>` is our domain, and `<path>` is
  not decided yet.

  | URL | Serves |
  |---|---|
  | `GET https://<OUR_WEB>/<path>/lpfr/version` | The current valid version for this device |
  | `POST https://<OUR_WEB>/<path>/license/activate` | Activation with PIB + the partner's key: returns the license file (ADR-0018) |
  | `POST https://<OUR_WEB>/<path>/license/renew` | The device's current license file, every 12 hours (ADR-0018) |
  | `POST https://<OUR_WEB>/<path>/lpfr/report` | The device's version, update results and errors |
  | `https://lpfr-downloads.<OUR_WEB>/releases/{platform}/{version}/{file}` | Package files (object storage + CDN), only through temporary links |
  | `https://<OUR_WEB>/download/lpfr` | **Public** page for the first install (service + L-PFR Monitor). Without a key from the partner, the install does nothing |
  | `https://<OUR_WEB>/download/lpfr-monitor` | **Public** page for L-PFR Monitor alone |

  - The L-PFR has these URLs built in, and it may run untouched for years. **Once chosen,
    `<OUR_WEB>` and `<path>` never change.** Hosting can move behind them.
  - HTTPS only. Packages are trusted because of their signature, not because of the URL.
  - A customer can point devices at a different host only through MDM or a signed
    configuration, never through a plain setting in the UI.
- **The API runs in our backend** (ADR-0009). **Only the L-PFR calls it,** and the ESIR
  doesn't. That way our L-PFR is also updated when it runs with a third-party ESIR
  (ADR-0015).
- **Only our activated L-PFRs get version checks and update downloads.** The first-install
  packages on the public pages are the only exception, and they do nothing without a key.
  - Every request carries the PIB, the key and the current renewal token (ADR-0018). Without
    a known, uncancelled key, the answer is `401`.
  - A device the back office revoked gets `403`.
  - **Download links are temporary,** about 1 hour, and work for one device only.
    - The download server refuses everything else.
    - The link isn't part of the signed manifest. The file is still checked by the manifest's
      `sha256`.
  - Rate limits per device and per IP, and every check and download is logged with the device
    ID.
  - The installed package can still be copied from a device someone has access to. That copy
    doesn't work without an activation, which is bound to the device's secure hardware.
- **`GET <path>/lpfr/version?product=…&platform=…&installed=…`:**
  - `product` is `ecrs-lpfr` (the service) or `ecrs-lpfr-monitor` (L-PFR Monitor, Windows
    and Linux only).
  - `platform` is `android`, `windows` or `linux`. `installed` is the running version.
  - It returns the current valid version for this device: the newest PURS-approved one, or
    the one the back office pinned.
  - When there is a newer version, the answer is
    `{ updateAvailable: true, manifest, signature, downloadUrl }` (the format is in ADR-0015).
    Otherwise it is `{ updateAvailable: false }`.
  - `changes` and `deadline` in the manifest are shown on the acceptance screen.
  - The L-PFR still checks the signature and "newer" itself.
  - Whatever goes wrong (no answer, `404`, `5xx`, no valid version, a malformed answer), the
    L-PFR sets a readable error and keeps working (codes in ADR-0015).
- **The license has its own renewal,** `POST <path>/license/renew` every 12 hours, on the same host.
  Activation, release, the license check, codes and payments are in ADR-0018.
- **`POST <path>/lpfr/report`:**
  - Takes the version, the backup version, the last result and the last error code.
  - This is the "which version runs where" in the back office.
- **Files in S3-compatible object storage**, never overwritten:
  - path format: `/releases/{platform}/{version}/{file}`
  - it can sit behind a CDN
  - the Linux apt repository is served from the same storage, with a signed `Release` file
- **Postgres:**
  - `lpfr_releases`: platform, version, sha256, signature, `purs_approved`, approval
    number, `protocol_version`
  - `lpfr_rollouts`: per customer or store, a pinned version and the pilot group
  - Release packages also include the Android rollback package (ADR-0015).
  - The license tables (`customers`, `orders`, `payments`, `activation_codes`, `devices`,
    `licenses`, `license_periods`, `license_moves`) are in ADR-0018.
- **Back office, L-PFR releases screen:**
  - marking a release approved
  - assigning it to a pilot group, then to everyone
  - pinning or holding a store on a version
  - seeing which version each device reports, and its last error
- **Back office, licenses screen:** see ADR-0018.
- **Update packages are signed in CI, never on the server.**
  - The key is held in a secrets vault or a hardware key, separate from the ESIR's signing key.
  - The server only stores and serves packages that are already signed.
  - The L-PFR checks the signature with our public key, which is built into it.
  - This update key is not the Android APK signing key (ADR-0015). Android checks the APK
    signature, and our L-PFR checks the update signature. A package must pass both.
- **License files are signed on the server** with a separate license key in a KMS (ADR-0018).
- **Proof of the approved build:**
  - The exact build submitted to PURS is archived with its sha256 next to the approval
    number.
  - Devices report the version and hash they run, so we can show that a store runs the
    approved build.
- **Reaching every store within a PURS deadline:**
  - A release can be **offered** to all stores at once, with the deadline.
  - It installs only after a manager accepts it on the device (ADR-0015).
  - The back office lists the stores that haven't accepted or updated yet, so we can
    contact them.

## Consequences

- One place answers "which L-PFR runs where" and controls rollouts without a new deploy.
- A compromised server cannot push a package the L-PFR would accept.
- An unapproved version can't reach a device, because the API offers only approved
  releases.
- ESIR releases and L-PFR releases can't get mixed up: different hosts, different keys,
  different pipelines.
- Costs:
  - object storage and a CDN
  - a separate signing key in CI
  - a releases screen in the back office

## Alternatives considered

- **One update service for the ESIR and the L-PFR:** less infrastructure, but a frequent
  ESIR release and a rare, approval-bound L-PFR release would share one path and one key.
- **GitHub Releases as storage:** free and simple, but it has no per-store rollout, no
  approval gate, and it is public.
- **MDM (Headwind) deciding updates by itself:** rejected, because every install must be
  accepted by the user. The MDM is still the Android installer (ADR-0010, because Google
  verification exempts device-owner installs). It downloads from the same URLs and installs
  only after acceptance in our app.

## Amendment 2026-12-27 (decided 2026-12-23, audit D-25)

- Every release carries the **signed product file** of that version (ИБ, MRC parts,
  registration code; ADR-0020). The update server delivers it with the release; a release
  without it is not installed.
