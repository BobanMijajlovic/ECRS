# Test card to production on the same installation

- Questions: May a till used on the sandbox with a test card move to production with a real card (journal, settings, articles), or must it be reinstalled/reported? Is mixing test and production data forbidden?
- Checked: 2026-12-16T09:18Z

## Rules
- Sandbox has the same APIs and protocols as production; it is only for development, integration tests and technical review; production only for accredited solutions — taxcore-en/Development-Environment.txt:1,21-22
- Environment and URLs come from the card's/digital certificate, not hard-coded — taxcore-en/Development-Environment.txt:33, Configuration.txt:9
- Developing-a-POS step 6 "Switch to production environment" is a configuration switch (certificate/URLs) — taxcore-en/Developing-a-POS.txt:30-31
- Test and training receipts: Obuka (ОП/ОР) and Predračun carry the text "ово није фискални рачун" and are not sent as turnover — guide v1.17 (txt:1131, 1218-1233)
- No rule found that forbids keeping settings/articles, requires reinstall, or requires reporting a switch from test to production. No rule on mixing test and production data on one device.
- Own L-PFR design: environment follows the card's certificate, visible banner; release build refuses a simulator certificate — LPFR.md §11 (l.352-360)

## Practice of other systems (not a rule)
- none searched

## Open
- Not in documents: whether the production journal/receipt counters may continue from a test journal, and whether PURS requires the Start Audit/new PFR on the new card. A real card has own counters, so receipts of the test card (sandbox) must not be in the production journal: our design decision, to be confirmed with PURS (technical team budiefiskalizovan@purs.gov.rs). Not in PURS-QUESTIONS.
