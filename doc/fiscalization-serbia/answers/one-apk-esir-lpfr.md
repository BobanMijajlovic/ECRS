# ESIR and L-PFR in one Android APK

- Questions: may separately approved ESIR and L-PFR ship in one APK (separate processes)? Do the rules require a separate L-PFR app, or define an "integrated" product with its own approval?
- Questions: does a later move from separate APKs to one APK need new approval; how are versions kept; how do other makers do it?
- Checked: 2026-12-29T08:21Z

Sources: G = sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt (printed page); U = sources/uredba-32-21-registar-vrste-efu-obustava.txt; Z = sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt.

## Rules
- The EFU consists of elements (PFR and ESIR), each approved — Z čl. 6 st. 1, st. 6; U čl. 2 st. 1
- The approval request is filed "за сваки елемент одвојено" — U čl. 8 st. 1 (l.57)
- IB is unique per element, by supplier, type and model — U čl. 8 st. 3
- No rule found requiring a separate app, package or installation for the L-PFR (law, Uredba, Pravilnik, guide v1.17, TaxCore help)
- "Integrated" is only a questionnaire answer, not a separate approval category: ESIR 7.4.2 item 5 П4 "ЕСИР и Л-ПФР интегрисани у један производ (један произвођач)" (several answers allowed, G p.21, l.717-727); L-PFR 7.4.3 item 3 П3 "Интегрисани локални процесор фискалних рачуна (ЕСИР и Л-ПФР спојени у један производ)" (G p.29, l.1264). TaxCore: same manufacturer required — taxcore-en/Supported-SDC-Types.txt:6. The documents don't define what makes a product "integrated" or what changes in the procedure
- ESIR talking to an L-PFR uses HTTP per the technical guide, mandatory — G 7.4.2 item 10 П14 (l.868-873); no exception stated for one package
- Changes "које мењају функционалност или изглед достављених рачуна" must be reported; new technical review with updated hardware/software version and samples — G 7.9, p.37 (l.1745-1749); same rule for receipt look, G p.15 (l.434)
- The supplier keeps the product in line with the specification presented at approval — G 6, p.13; approval can be revoked if the product at the taxpayer lacks the same fiscally relevant functions as the approved model — G 7.10, p.37
- Version is per element (register column "Верзија" for each ЕСИР / ЛПФР entry); ESIR number on the receipt = ESIR IB/ESIR version (web/purs-help-esir-manual-testing.txt:116); SDC Analyzer checks the L-PFR's software version against the application's (web/purs-help-sdc-analyzer.txt:30). APK versionName/versionCode is not mentioned anywhere

## Practice of other systems (not a rule)
- Register (all 23 pages read 2026-12-29, 1105 rows parsed) has only types ЕСИР (903) and ЛПФР (202), no "integrated" type — https://www.purs.gov.rs/eFiskalizacija/registar-odobrenih-elemenata-efu.html
- Teron: separate entries (Teron Andorid Phone/Tablet LPFR 1.2, IB 501, 2.3.2022; Teron ESIR 1.1, IB 549, 8.3.2022), yet Android is sold as Teron LPFR+ESIR "zajedno u okviru jedne aplikacije", started/updated by Teron Start; versions shown per component — https://doc.teron.rs/maloprodaja.html ; L-PFR also installable alone or combined — https://www.teron.rs/teron-lpfr/ . Whether the combined package was declared or re-approved: not published
- Galeb N910PRO: two entries (LPFR IB 244, ESIR IB 245) — register

## Open
- Whether moving approved elements into one package (no change of functions or receipts) needs a report or new approval — not stated
- Whether a change of UI/ESIR in a shared package counts as a change of the L-PFR — not stated (reading of G 7.9: it is tied to the changed product's functions and receipts)
- Whether ESIR and L-PFR in one APK must be declared "integrated" (П4 / П3) — not stated
- Not yet in PURS-QUESTIONS.md; proposed as a new question
