# L-PFR admin channel, ESIR pairing, update, licence: other vendors

- Questions: Do other certified L-PFRs have their own admin channel (web, tray, app, portal)? Is there ESIR pairing/login or is /api/v3 open on the LAN? How are update and licence activation done? How are status and errors shown?
- Checked: 2026-12-17T21:20Z

## Rules
- No rule in the guide or TaxCore pages prescribes an admin channel, pairing, ESIR authentication, or update/licence mechanism between ESIR and L-PFR; the guide only requires status/error display (see lpfr-status-display.md) — tehnicko-uputstvo-esir-lpfr-v1.17.txt (grep: no ESIR-to-L-PFR auth term; "аутентификацију" :524,:537 is for ESIR suppliers' certificates, :783 PFR-to-PFR).
- Updates: only versions approved by PURS; PURS may change the guide for approved functions — v1.17 :340-342.

## Practice of other systems (not a rule)
- LogiLL LPFR (read in full): local web control panel on 127.0.0.1:7555 with login (default password, change it), tray app with colour status (green/yellow PIN/red/grey), event log exportable as CSV, GSC codes shown in panel. NO pairing: ESIR is just given http://<ip>:7555/api; no ESIR allowlist, no ESIR token; access limited by firewall (private/domain networks). PIN sent by POS (/api/v3/pin) or typed on the L-PFR machine. Update automatic via scheduled task, signature checked, installed after 10 min without signing. Licence: self-registers at the vendor portal, token fetched automatically, checked every 5 min, 14 days offline. Cards of another PIB rejected; other address/environment needs admin "Dozvoli" in the panel — https://logill.com/lpfr/uputstvo/instalacija
- FoxCreek / FoxHound LPFR (guide of a vendor using it): desktop admin panel with command set; ESIR reaches an HTTP server set by IP (localhost / IP / *) and port; no pairing or ESIR password; PIN before every start; update via an "AŽURIRAJ SOFTVER" button (component+version); licence via F1 > Register, one licence per business entity and one card; status via Windows notifications — https://lpfr.rclsyst.rs/instalacija
- BokaLPFR (snippet only, PDF not readable): LAN use needs a firewall rule only for port 8443 and "privatne ESIR adrese navedene u allowlisti", i.e. an address allowlist (not a code) — https://www.bokalpfr.rs/docs/BokaLPFR-Windows-Uputstvo-za-instalaciju.pdf
- Also found, not readable here: SmartLPFR (https://lpfr.smart-pos.rs/pdf/SmartLPFR_Uputstvo_za_instalaciju.pdf: ESIR set by URL of the LPFR service), StoreBuddy (https://dvsoftware.rs/downloads/storebuddy-lpfr/StoreBuddyLPFR_1.0.20_UserManual.pdf), InfoData (https://infosu.co.rs/infodata/download/Lpfr/LPFR_Lat_Dokum.pdf). Older guide: LAN L-PFR only wired with static IP.
- Teron, Galeb, Int Raster, Sparkom, Comtrade/HCP, Datalab, ePlatforma, Softmark: no public L-PFR manual found. Teron OFS P5 documents only a cloud API with device serial-number header (https://api.ofs.ba/), nothing on admin.
- Pattern: every one has a local admin UI of its own (web panel, desktop app, tray) and vendor-side licence/update; none found with a one-time ESIR pairing code. ESIR access = open on LAN by address/port, restricted by firewall or an address allowlist (Boka).

## Open
- Whether anyone ties ESIR to L-PFR with a secret: not found in public documents (3 of ~8 manuals unreadable, hardware vendors have no public manual). Our /mgmt/v1 pairing (ADR-0015) is therefore not confirmed as standard; it is stricter than what was found, and /api/v3 itself stays protocol-open.
- Not a PURS-QUESTIONS item.
