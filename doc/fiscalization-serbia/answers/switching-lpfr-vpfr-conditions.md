# Switching L-PFR <-> V-PFR: conditions, unsent receipts

- Questions: May the taxpayer switch L-PFR/V-PFR any time, or must conditions be met (audit, PURS notice, new security element)? What happens to unsent L-PFR receipts? Both modes in parallel? V-PFR -> L-PFR?
- Checked: 2026-12-17T13:13Z (builds on pfr-mode-lpfr-vs-vpfr.md and vpfr-items-storage-setup.md, 2026-12-16)

## Rules
- Law čl. 6 st. 3 ("и/или"): taxpayer chooses own-PFR (L-PFR) and/or virtual PFR; no sentence on changing the choice, no PURS notice or approval for a switch — sources/zakon-o-fiskalizaciji-preciscen-153-20-96-21-138-22.txt:63-66; Uredba 32/21 čl. 2.
- Law čl. 6 st. 4 (:66): V-PFR user must keep "најмање један" working L-PFR device in EVERY premises (exceptions: online-only retail, own used movable assets). So V-PFR-only is not allowed in a shop; both in parallel is allowed ("и/или"); L-PFR -> V-PFR therefore means "add V-PFR", never "drop L-PFR". Fine čl. 15 st. 1 t. 4 (:129).
- Unsent receipts: Law čl. 8 st. 2 (:80): receipts issued without internet go to PURS "одмах по успостављању интернет везе, а најкасније у року од пет дана од дана издавања појединачног фискалног рачуна" (per receipt). Not sent = fine čl. 16 st. 1 t. 2 (:138; 300.000 din legal entity; corrected 2026-12-17, was čl. 15). Obligation is on the taxpayer, no exception for a mode change.
- Law čl. 8 st. 5 (:~83): data stays in the ESIR's internal memory until transferred; after transfer no duty to keep.
- Sending is done by the L-PFR itself: audit packages are held in the L-PFR (encrypted, non-volatile) and sent to TaxCore (remote audit) or via USB (local audit); the L-PFR must keep working during audit — taxcore-en/Audit-Process.txt:1-12; Submit-Audit-Package.txt; guide v1.17 sec. 14/15 П4 (no time limit on packages, only the 5-day law rule); LPFR.md:176-190 (our design: 75% limit -> 1400, limit -> 2210 card locks). So unsent receipts are sent by keeping the L-PFR (with its card) running and online, or by local audit; V-PFR cannot send them (V-SDC signs and sends only its own invoices).
- No rule that the audit must be empty / Proof of Audit done before enabling V-PFR, or before the reverse. The only audit trigger is the card limit (75% / 100%) — Get-Status.txt:41. No PURS notice for a mode switch (law čl. 9 notifies only premises data and its changes, 24 h; :85-91).
- Security element: V-PFR needs a client certificate: .pfx + PAC, or card + PIN — Developing-a-POS.txt:70-71; Typical-Process-Flow.txt:10. A PFR cannot work without the PURS security element in any form — Uredba čl. 4 st. 1. How the taxpayer gets the .pfx/PAC: not in docs.
- Parallel / alternating on one POS: "POS can work with just one SDC service or with both V-SDC and E-SDC (used alternately, depending on the internet availability)" — taxcore-en/Developing-a-POS.txt:49. ESIR approval: V-PFR is an optional answer in Q5 (P2/P3), L-PFR mandatory (except online-only) — guide v1.17 sec. 7.4.2 Q5, p. 22.
- V-PFR -> L-PFR: no conditions found at all; L-PFR needs only its own card, status OK, PIN (guide 18 П4) and the PURS commands (Get-Initialization-Commands.txt). Nothing to hand over from V-PFR (V-SDC audits automatically — Developing-a-POS.txt:80-95).

## Practice of other systems (not a rule)
- None found documenting a switch procedure.

## Open
- Not in docs: any rule on switching procedure, logging, or "empty L-PFR audit before switch". PURS-QUESTIONS 15 (refund/copy on the other PFR) is related. Suggest adding: "May a taxpayer enable/disable V-PFR at any time without notifying PURS, and is a refund/copy of a receipt from the other PFR accepted?"
- Whether PURS checks "at least one L-PFR per premises" (no register link found).
- Design (ours, not law): do not tie mode switch to unsent receipts. Since V-PFR can only be added next to L-PFR, "switching" = a default-PFR preference; L-PFR stays installed, and its unsent packages keep going out. Block only: removing/uninstalling the L-PFR while packages are unsent (ADR-0020, LPFR.md:283) and "V-PFR only" in a shop.
