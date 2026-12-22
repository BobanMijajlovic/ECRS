# Card (secure element) certificate expiry: validity, where to read it

- Questions: Where does the expiry date of the smart card come from, can ESIR/L-PFR read it? How long does it last, when can a new one be requested? What happens at expiry, is there a warning? Same for V-PFR pfx.
- Checked: 2026-12-17T14:00Z

## Rules
- Validity: "Електронски сертификат на БЕ је временски ограничен, и то са роком трајања од највише четири године. Након истека ... БЕ се више не може користити." — obaveze-obveznika-fiskalizacije-2025-01.txt:700-703 (guide p. 18). "At most" 4 years: the exact period is per card, not fixed.
- New card: "Пријава за издавање новог БЕ може се поднети у року од 30 дана пре истека рока важења" — same file:703-704 (p. 18). Expired cards are returned to PURS — :724-725, :740 (p. 19).
- Expiry date lives in the card's X.509 certificate (the TaxCore docs say the certificate is read as a standard X.509 in DER from the PKI applet via PKCS#11, PIN needed — taxcore-en/Authentication.txt:21-24; or by Export Certificate APDU — taxcore-en/Obtain-a-URL-of-the-TaxCore.API-Service-from-Digital-Certificate.txt:19). That the certificate has a validity period (notAfter) is X.509 itself; no TaxCore/PURS page says "read the expiry date from here" or names the field. Inference, not documented.
- API exposure: none found. `/status` (Get-Status.txt) and `environment-parameters` carry no certificate-expiry field (grep expir/notAfter: nothing). So an ESIR cannot get the date from the L-PFR API; our L-PFR must read the certificate itself (same way it reads PIB, UID and the TaxCore URL OID 1.3.6.1.4.1.49952.X.Y.5 — LPFR.md:111-114).
- On expiry: error `2809` "Secure Element Expired — The digital certificate on the smart card secure element has expired." E-SDC, Permanent — taxcore-en/Status-and-Error-Codes.txt:162-165. Only after expiry.
- Warning before expiry: none in the docs (no code, no status flag). Any "45 days before" warning is ours.
- V-PFR pfx: validity period not documented anywhere found (taxcore-help-lozinka-pfx.txt, -pak-, -preuzimanje-, -dodatni-bezbednosni-elementi.txt: only password 8 chars, download link 7 days, delivery 24-48 h). It is an X.509 too, so it has notAfter; the ESIR can read it from the .pfx it holds (inference).
- Guide v1.17 and law: nothing on certificate validity (grep сертификат: only supplier/dev certs).

## Practice of other systems (not a rule)
- None searched.

## Open
- Not in docs: that the L-PFR reads the expiry date (ADR-0028 line 80 states it as fact; it is our design on top of X.509, not a PURS/TaxCore statement); exact validity of a production card; pfx validity; whether `2809` is preceded by any signal. Suggest PURS question: "Is there a status/API field or warning for approaching SE certificate expiry, and what is the pfx validity?" Not yet in PURS-QUESTIONS.md.
- Also unverified: the Export Certificate APDU spec (Secure Element Applet API) is not in our saved sources; ADR/LPFR say "expiry − 30 days" as first request day, consistent with p. 18 ("within 30 days before").
