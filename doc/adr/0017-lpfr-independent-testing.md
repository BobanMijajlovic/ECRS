# ADR-0017: The L-PFR is fully testable on its own

- Status: Accepted 2026-12-24. Amended 2026-12-29 (`pfr-sim` in place of `prism`)
- Date: 2026-11-29

## Context

The L-PFR is a separate product with its own approval (ADR-0015). It must be tested
without our ESIR, without real hardware in everyday development, and against the real
Tax Administration services before every release and approval.

What PURS and TaxCore provide:
- A sandbox with the same APIs and protocols as production (TaxCore, *Development
  Environment*).
- Test smart cards, plus test certificates as PKCS#11 files, including expiry and revocation
  cases. They are requested on the Developer Portal.
- An automated test tool for L-PFRs, the SDC-Analyzer, that checks compliance with the
  protocols (v1.17 §7.1, p. 16; results required in the application, p. 35).

## Decision

- **The L-PFR core does no direct IO.** All outside dependencies are traits with a real and
  a test implementation:

  | Trait | Real | Test |
  |---|---|---|
  | `SecureElement` | smart card through PC/SC or USB (APDU) | SE simulator with a test key |
  | `SufApi` | TaxCore.API (`/api/v3/sdc/*`) | SUF mock with scripted responses, commands, delays and outages |
  | `Clock` | system time + NTP | fake clock (drift, days offline) |
  | `Storage` | `fiscal.db`, the error log files | temporary SQLite and a temporary log folder, plus a file system that injects faults |

- **The card simulator (`se-sim`): the whole L-PFR runs without a real card** until PURS
  gives us test cards, and afterwards for everyday development and CI.
  - **Two levels behind the same `SecureElement` trait:**

    | Level | What is simulated | When |
    |---|---|---|
    | 1. Operations | `SecureElement` itself: verify PIN, sign invoice, read the certificate, amount status, start/end audit, forward directive | Now. The rest of the L-PFR doesn't wait for the APDU docs |
    | 2. APDU | `CardTransport` (bytes in, bytes out). Our real APDU code runs on top of it, the same as on a reader | Once the Secure Element Applet API pages are saved |

    - The real path is `SecureElement` → our APDU code → `CardTransport` → PC/SC, USB or BLE.
    - Level 2 tests our APDU encoding without hardware. Level 1 can be dropped once level
      2 works.
  - **The simulator keeps the card's state, and it survives restarts the same way a real
    card's does** (a file in the test build's data folder):
    - **Identity:** the JID, the company's tax ID (PIB), name and address, and the TaxCore
      URL in the certificate's OID. The URL points to `suf-sim`.
    - **Keys and certificates:** from `suf-sim`'s test PKI (`/sim/certs`):
      - the invoice-signing key
      - the client certificate for `sdc/token`
      - `suf-sim`'s public key, for the internal data and to check the proof of audit
    - **PIN:** the PIN value, the tries left, and whether it has been verified since the
      card was "inserted".
    - **Counters:** the total counter and the counter per transaction type.
    - **Amounts:** the unconfirmed amount (`sum`) and the card's `limit`.
  - **It behaves like the card the docs describe:**

    | Situation | Simulator | L-PFR reports |
    |---|---|---|
    | Card removed (control command), or BLE disconnected | Every call fails | `1300` |
    | No PIN since insert or restart | Signing refused | `1500` |
    | Wrong PIN | Tries left − 1 | `2100` |
    | No tries left | Locked for good, kept in the state file | `2110` |
    | Unconfirmed amount ≥ 75% of the limit | Signing works | `1400` / `auditRequired` |
    | Unconfirmed amount reaches the limit | Signing refused until End Audit | `2210` |
    | End Audit with a valid proof from `suf-sim` | Unconfirmed amount back to 0 | normal |
    | End Audit with a bad proof | Refused | error on the L-PFR's screen |
    | Expired or revoked certificate (profile) | Token refused by `suf-sim` | `2809`, or audit status 6 |
    | Communication error or slow card (fault mode) | Error, or a delay per call | `2220`, or slow signing |

  - **Profiles:** ready-made cards as YAML: `normal`, `near-limit`, `locked-pin`,
    `expired-cert`, `revoked-cert`, `slow-ble`. `lpfr-tester` scenarios pick one.
  - **Control in test builds only:** a debug port on `127.0.0.1` serves `/dev/card/*`
    (insert, remove, set the amount, set faults, reset). It is compiled only with
    `--features se-sim`, so it never exists in a release build. The test build's own
    screen has the same buttons.
  - **Formats we don't know yet are tagged `assumption`:**
    - the signature algorithm and layout
    - the internal data
    - the ARP (260 bytes)
    - the proof-of-audit format

    `suf-sim` and the simulator use the same guess, so they agree with each other but can
    both be wrong. They are the first things checked once the APDU docs are saved, and
    again with a real test card.
  - **Moving to the real card:** the same `lpfr-tester` scenarios run with a reader and a
    PURS test card in the `Sandbox` environment. Only the `SecureElement` implementation
    changes. The simulator can't be used against the real sandbox, because the sandbox only
    accepts signatures from cards PURS issued.
- **`suf-sim`: a stateful simulator of the tax server** (Rust, its own binary), used instead
  of the SUF mock wherever state matters:
  - **The same endpoints as TaxCore.API:**
    - `sdc/token` (mTLS), `sdc/status`, `sdc/commands`, `sdc/commands/{id}`, `sdc/audit`,
      `sdc/audit-proof`
    - the public `configuration`, `tax-rates` and `encryption-certificate`
  - **Its own test PKI:** root CA → issuing CA → taxpayer certificates. The SE simulator
    holds them, and the certificate's TaxCore URL OID points to `suf-sim`.
  - **It really decrypts audit packages** with its own encryption key and checks the
    signature.
    - It answers status 4 by default.
    - Tests can force 1 or any error status per package.
  - **Proof of audit:** issued after a configurable delay as a type 5 command, verified by
    the SE simulator.
  - **Commands are queued by tests,** e.g. tax rates with a future `validFrom`, new URLs or
    configuration.
  - **Fault modes:** offline, HTTP 500, slow responses, token expiry, revoked certificate.
  - **Control API `/sim/*`:** queue commands, set faults, inspect received receipts, reset.
  - **Starts from real data:** tax rates and configuration downloaded from the public
    endpoints. Scenarios are YAML files run by `lpfr-tester`.
  - **Runs in Docker** (`tools/fiscal-sim/docker-compose.yml`):
    - `suf-sim`: `:9443` is the tax-server API (HTTPS, mTLS), and `:9080` is `/sim/*` plus a
      small web UI.
    - `lpfr-dev`: our L-PFR test build with the SE simulator, pointed at `suf-sim`.
    - `prism`: the `/api/v3` mock for ESIR tests.
    - The same compose file runs locally and in CI. A real tablet with the test build points
      at the PC's LAN address.
  - **Its data is in SQLite in a Docker volume** (`suf-sim-data:/data/suf.db`):
    - `pki`, `tokens`, `commands`
    - `audit_packages` (stored decrypted, with the status we answered)
    - `audit_proofs`, `faults`, `events`
    - The test PKI is created on first start, and `/sim/certs` exports taxpayer
      certificates for the SE simulator.
    - `docker compose down -v` resets everything.
    - SQLite rather than Postgres: one container, one file, and a reset is deleting the
      volume.
  - **End-to-end without access:** `lpfr-tester` or our ESIR → our L-PFR with the SE
    simulator → `suf-sim`.
  - **Checked against the sandbox once access exists.** It is only as accurate as the public
    docs, and anything guessed is tagged `assumption`.
- **Test levels:**

  | Level | What | When |
  |---|---|---|
  | Unit | tax (4 decimals, half-up), validation, counters, audit-package format, command order, retention | every commit |
  | Core with simulators | full flows without hardware or network | every commit |
  | `lpfr-tester` | our CLI that plays the ESIR: scenario files against a running L-PFR, responses checked against the OpenAPI spec | every commit |
  | Faults | the process is killed in the middle of a receipt (the package must survive), disk full, card removed (`1300`), PIN (`1500`, `2100`), the network drops during audit, clock drift, days offline, USB local audit | nightly |
  | Sandbox | real TaxCore sandbox with test smart cards and PKCS#11 certificates: token, commands, audit, proof of audit, expired and revoked certificates | before each release |
  | SDC-Analyzer | the official PURS compliance tool | before each approval submission |
  | Platforms | a real Android tablet with a USB card reader, Windows, Linux | before each release |
  | Upgrades | from every L-PFR version still in the field: data kept, migrations applied | before each release |

- **Environment flag: `Simulator | Sandbox | Production`.**
  - **The build limits it:**
    - Test builds (`--features se-sim`, `rs.ecrs.lpfr.dev`) allow `Simulator` and `Sandbox`.
    - Release builds allow `Sandbox` and `Production`, because PURS tests the approved
      build on the sandbox.
    - A release build contains neither the simulator nor its root certificate.
  - **The certificate decides:** the TaxCore URL comes from the smart card's certificate
    (OID `1.3.6.1.4.1.49952.X.Y.5`).
    - Only a test build may override it in its config (`environment`, `suf_url`).
    - A release build trusts only the real PURS certificate chain, and refuses to start
      with a simulator certificate.
  - **It is always visible:**
    - a permanent `SIMULATOR` or `SANDBOX` banner on the L-PFR's own screen
    - `environment` in `GET /mgmt/v1/version`, so the ESIR shows "TEST L-PFR: receipts are
      not valid"
    - recorded in the log at every start
  - `/api/v3/status` is not extended, because the official protocol must not change
    (v1.17, 18 П3).
- **Stages of the L-PFR work:**

  | Stage | Card | Tax server | Starts | Done when |
  |---|---|---|---|---|
  | **A (now)** | Simulated (`se-sim`, level 1, then level 2 once the APDU docs are saved) | `suf-sim` | Now | Every `lpfr-tester` scenario and every guide requirement (p. 31–35) passes in `Simulator` |
  | B | Real PURS test card in a reader | PURS sandbox | We get Developer Portal access and test cards | The first-access checklist below is complete, and every `assumption` is resolved |
  | C | Real card | Sandbox, then production | Stage B is done | SDC-Analyzer passes and the approval is submitted |

  - In stage A, only the `Simulator` environment is used. No real card and no real server
    are involved.
  - The stages B and C are our assumption of what follows, and they can change.
- **Until we have sandbox access** (Developer Portal registration is pending):
  - All levels except "Sandbox" and "SDC-Analyzer" run without access.
  - The SUF mock follows the public TaxCore docs exactly (`doc/fiscalization-serbia/ENDPOINTS.md`,
    group B).
  - Real data comes from the public endpoints, which need no authentication
    (`/api/v3/configuration`, `/tax-rates`, `/encryption-certificate` on
    `api.suf.purs.gov.rs`). It is downloaded once and used in the mocks.
  - Our own self-check replaces the SDC-Analyzer for now: every L-PFR requirement in the
    guide (v1.17 p. 31–35) becomes an `lpfr-tester` scenario.
  - Every test where the docs are unclear and the mock has to guess is tagged `assumption`.
    These are the first things checked against the sandbox once access exists.
- **The documentation is the reference until we have access:**
  - Every simulator behavior and every test names the doc page it comes from (TaxCore help
    page or guide section).
  - Where the official docs give exact sample values (invoice samples, audit packages), our
    output must match them byte for byte.
  - Docs still to save offline in `doc/fiscalization-serbia/sources/` (they are public):
    - the secure-element applet commands (APDU, Sign Invoice, PKI)
    - creating and encrypting an audit package
    - the verification URL and QR code formats
- **On first sandbox access, we check ours against the real thing:**
  1. Run every `lpfr-tester` scenario against the real sandbox with a test smart card,
     instead of `suf-sim` and the SE simulator.
  2. Compare the responses with `suf-sim`'s. Fix `suf-sim` and the SE simulator wherever
     they differ.
  3. Resolve every test tagged `assumption` (confirm it or fix it).
  4. Run the SDC-Analyzer and fix what it reports.
  5. From then on, the sandbox run is part of every release (see the test levels).
- **No test needs our ESIR.** `lpfr-tester` speaks the official protocol in its place.
- **The SE simulator exists only in test builds** (`--features se-sim`). CI fails if a
  release binary contains it, so nothing can sign without a smart card.

## Consequences

- Almost all L-PFR behavior is tested on every commit, in seconds, on any machine.
- Problems with the sandbox, the card or the approval show up before submission, not during it.
- `lpfr-tester` scenarios double as documentation of the protocol behavior.
- Costs:
  - building and maintaining the SE simulator, the SUF mock and `lpfr-tester`
  - a physical test setup (tablet, card readers, test cards)
  - a Developer Portal registration to get test cards and the SDC-Analyzer

## Alternatives considered

- **Testing only through our ESIR:** simpler at first, but it hides L-PFR bugs behind ESIR
  behavior, and it can't test what third-party ESIRs might send.
- **Testing only against the sandbox and real cards:** realistic, but slow, it needs
  hardware, and power loss, full disks and days offline can't be reproduced on demand.

## Amendment 2026-12-27: decided on 2026-12-23 and 2026-12-24, written now

- **Platforms in the first application are not the platforms we build** (decision 15): the
  ESIR is submitted for Windows 10/11 and Android, the L-PFR for Windows and Android. Linux
  and macOS are still built and tested (the "Platforms" row above) but are submitted later, as
  a new version.
- **Test set for the PURS review:** a 15″ Windows till at 1024×768, an 80 mm thermal printer,
  a USB smart-card reader, our test card and an additional certificate for a second device.
- **Training samples** (decision 8): there is no way to start Obuka again, not even in a test
  build (ADR-0038). The samples П7, П8 and П14 are made on a fresh sandbox installation with
  the test PIB, in its first three days. So in the order of sandbox tests, training comes first.
- **Registration code of the SDC Analyzer:** from the signed product file (ADR-0020), not
  built in.

## Amendment 2026-12-29: `pfr-sim` in place of `prism`

- In `tools/fiscal-sim/docker-compose.yml` the `/api/v3` mock for ESIR tests is **`pfr-sim`**
  (ADR-0041), not `prism`.
- `pfr-sim` has no card and no audit; it doesn't replace `se-sim` or `suf-sim`, and no
  L-PFR scenario runs against it.
