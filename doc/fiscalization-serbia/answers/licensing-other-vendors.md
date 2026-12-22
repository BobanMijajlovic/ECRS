# Licensing and sale of L-PFR / ESIR: other vendors

- Questions: Do vendors sell L-PFR alone, ESIR alone, bundle (one or two licences)? What is the licence bound to? Billing period, non-payment? Activation? ESIR tied to own L-PFR or works with third-party? PURS rule on refusing receipts for unpaid licence?
- Checked: 2026-12-17T21:50Z

## Rules
- No PURS rule found on licence payment between vendor and customer. The guide prescribes only approval, versions approved by PURS, and status/error codes — tehnicko-uputstvo-esir-lpfr-v1.17.txt :340-342; no licence/payment term (see also lpfr-admin-channel-other-vendors.md).
- Price and licence terms are the seller's: "cenu određuje prodavac" — https://epreduzetnik.rs/lpfr-i-vpfr/ (practice text, not PURS).
- Security element (card/certificate) is issued by the Tax Administration, not the vendor — https://esir.obelus.rs/vpfr-lpfr-esir.html

## Practice of other systems (not a rule)
- L-PFR alone, per card: BokaLPFR 649 RSD+PDV/month or 7,788 RSD+PDV/year, 12 months paid in advance, priced "po bezbednosnom elementu" (card, not PIB), activation done by vendor without keys, "Radi sa bilo kojim ESIR-om" (third-party ESIR OK), special terms for ESIR/POS integrators, "istek pretplate nikada ne briše podatke niti blokira iščitavanje" (data kept, readout not blocked; whether it stops signing not stated) — https://www.bokalpfr.rs/
- L-PFR alone, per premises: Master LPFR 5 EUR/month or 50 EUR/year +PDV, one licence per business premises, up to 4 tills, activation via lpfr.online; expiry behaviour not stated — https://www.mastersoftware.rs/sr/resenja/master-lpfr/
- L-PFR alone, hardware vendor (Int Raster): yearly 11.7k-28.8k RSD by model; licence = validity of the security-element certificate; on expiry till stops issuing receipts; renewal only by authorised servicer (remote possible), 1-3 working days; ESIR devices have separate subscription "ePos 1,440 RSD/month" — https://www.pcoffice.rs/blog/lpfr-licenca-obnova
- ESIR + L-PFR bundle, ONE price: IntelliPOS (web ESIR) 14,388 RSD+PDV/year (18,000 with advance receipts), paid yearly in advance, up to 700 Promet Prodaja receipts/month then 1 RSD per receipt; own L-PFR IntelliPFR included "bez dodatne naknade" in both tiers; same ESIR UI in V-PFR and L-PFR mode; activation up to 24 h after documents/contract; no production trial, demo account instead; binding and non-payment not published — https://www.intellipos.rs/ , https://esir.obelus.rs/vpfr-lpfr-esir.html
- LogiLL (see lpfr-admin-channel-other-vendors.md): licence self-registered at vendor portal, token checked every 5 min, 14 days offline tolerance. FoxCreek: one licence per business entity and one card (https://lpfr.rclsyst.rs/instalacija).
- Pattern: L-PFR sold alone by card or premises, yearly (or monthly at higher unit price), ESIR-in-package vendors fold L-PFR in at no extra price (one licence); standalone L-PFRs advertise working with any ESIR. Non-payment consequences are almost never published; where stated (Int Raster) the stop follows certificate expiry, BokaLPFR stresses data/readout stay available.
- Not found: public price lists for LogiLL, SmartLPFR, StoreBuddy, InfoData, Teron, Galeb, Sparkom, Comtrade/HCP, Datalab, ePlatforma, Softmark, Esirhub, Fiskal.rs; grace-period terms of anyone; ESIR sold alone as a separate licence (only Int Raster "ePos" subscription for hardware ESIR).

## Open
- Whether a vendor L-PFR may stop issuing receipts on unpaid licence while keeping status/audit: not settled by documents; PURS-QUESTIONS 5 (also 6, 7).
